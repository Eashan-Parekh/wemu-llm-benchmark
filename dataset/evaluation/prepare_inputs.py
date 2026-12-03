"""Build leak-controlled model inputs from the original artifacts (originals are only read).

Usage, from the repository root:  .venv/bin/python -B dataset/evaluation/prepare_inputs.py

Writes inputs/<sample>/ (safe to show a model) and private/ (never show a model), then checks:
  1. relocated machine code disassembles to the original instructions;
  2. redacted C source reproduces the ground-truth outputs when compiled and run;
  3. redacted Verilog equals the original token for token after reversing the renaming;
  4. no revealing term occurs in any model-facing file;
  5. no case's answer appears among the inputs sent in the same prompt.
"""
import csv
import hashlib
import json
import os
import random
import re
import shutil
import subprocess
import tempfile

from capstone import CS_ARCH_X86, CS_MODE_64, Cs
from elftools.elf.elffile import ELFFile

HERE = os.path.dirname(os.path.abspath(__file__))
DATASET = os.path.dirname(HERE)
REPO = os.path.dirname(DATASET)
INPUTS, PRIVATE = os.path.join(HERE, "inputs"), os.path.join(HERE, "private")
SEED = 20261128
HEAD, TAIL, WINDOW = 6144, 2048, 1536   # bytes of a long F0 that are kept (see spans)
FULL_LIMIT = 12288           # F0 up to this many bytes is shown in full
ORDER = ["FLEXO-AND", "FLEXO-XOR", "FLEXO-MUX", "FLEXO-SHA1-ROUND", "FLEXO-AES-ROUND",
         "FLEXO-SIMON32", "FLEXO-ALU"]
HAS_SOURCE = ORDER[3:]
CONDITIONS = {
    "A": "BINARY ONLY: machine-code bytes in hexadecimal, divided into functions, with a table of imported "
         "library routines. No disassembly and no source code.",
    "B": "BINARY + DISASSEMBLY: the machine-code bytes in hexadecimal and their x86-64 disassembly.",
    "C": "BINARY + SOURCE: the machine-code bytes in hexadecimal and related source code with comments removed "
         "and identifiers renamed. Source-to-binary correspondence is not guaranteed.",
}
FORBIDDEN = [r"weird", r"dualgate", r"flexo", r"wemu", r"gitm", r"sha-?1", r"\baes\b", r"simon", r"\balu\b",
             r"s_?box", r"mix_?columns", r"shift_?rows", r"\bgate", r"\bmux\b", r"ref_", r"__", r"//", r"/\*",
             r"\.elf\b", r"cipher", r"encrypt", r"\bround"]

truth = list(csv.DictReader(open(os.path.join(DATASET, "ground_truth.csv"))))
META = {r["artifact_id"]: (r["binary_path"], int(r["entry_address"], 16)) for r in truth}
md = Cs(CS_ARCH_X86, CS_MODE_64)


def read(rel):
    return open(os.path.join(REPO, rel)).read()


# ------------------------------------------------------------------ machine code
def load(path, entry):
    elf = ELFFile(open(os.path.join(REPO, path), "rb"))
    text = elf.get_section_by_name(".text")
    base, data = text["sh_addr"], text.data()
    symbols = {}
    for s in elf.get_section_by_name(".symtab").iter_symbols():
        a = s["st_value"]
        if base <= a < base + len(data) and s.name and s["st_info"]["type"] in ("STT_FUNC", "STT_NOTYPE"):
            symbols[a] = max(symbols.get(a, 0), s["st_size"])
    starts = sorted(symbols) + [base + len(data)]
    plt = elf.get_section_by_name(".plt")
    names = elf.get_section_by_name(".dynsym")
    imports = {plt["sh_addr"] + 16 * (i + 1): names.get_symbol(r["r_info_sym"]).name
               for i, r in enumerate(elf.get_section_by_name(".rela.plt").iter_relocations())}
    funcs, todo = {}, [entry]
    while todo:
        a = todo.pop()
        if a in funcs:
            continue
        size = symbols[a] or starts[starts.index(a) + 1] - a
        code = data[a - base:a - base + size]
        ins = list(md.disasm(code, a))
        assert sum(i.size for i in ins) == len(code), (path, hex(a), "undecoded bytes")
        funcs[a] = (code, ins)
        for i in ins:
            if (i.mnemonic == "call" or i.mnemonic.startswith("j")) and i.op_str.startswith("0x"):
                t = int(i.op_str, 16)
                if a <= t < a + size:
                    continue
                assert i.mnemonic == "call", (path, "jump leaves function", hex(i.address))
                if t not in imports:
                    assert t in symbols, (path, "unknown call target", hex(t))
                    todo.append(t)
    return funcs, imports


def relocate(path, entry):
    """Give functions new addresses (F0 first) and patch call displacements to match."""
    funcs, imports = load(path, entry)
    order = [entry] + sorted(a for a in funcs if a != entry)
    new, cursor = {}, 0x1000
    for a in order:
        new[a] = cursor
        cursor += (len(funcs[a][0]) + 0x1F) & ~0xF
    used = sorted({int(i.op_str, 16) for _, ins in funcs.values() for i in ins
                   if i.mnemonic == "call" and i.op_str.startswith("0x") and int(i.op_str, 16) in imports})
    new_import = {a: 0x900000 + 0x10 * n for n, a in enumerate(used)}
    out = []
    for n, a in enumerate(order):
        code, ins = funcs[a]
        patched = bytearray(code)
        for i in ins:
            if i.mnemonic == "call" and i.op_str.startswith("0x"):
                t = int(i.op_str, 16)
                dest = new_import.get(t, new.get(t))
                assert i.bytes[0] == 0xE8 and i.size == 5
                off = i.address - a
                rel = dest - (new[a] + off + 5)
                patched[off + 1:off + 5] = rel.to_bytes(4, "little", signed=True)
        after = list(md.disasm(bytes(patched), new[a]))
        assert len(after) == len(ins)
        for x, y in zip(ins, after):   # check 1: same instructions, only call targets moved
            assert x.mnemonic == y.mnemonic and (x.op_str == y.op_str or x.op_str.startswith("0x"))
        out.append((f"F{n}", new[a], bytes(patched), after))
    labels = {addr: name for name, addr, _, _ in out}
    labels.update({new_import[a]: f"import:{imports[a]}" for a in used})
    return out, labels


def spans(name, code, ins, timer_calls):
    """Instruction-aligned (start, end) index ranges to show; None marks an omission.

    A long F0 is cut to three windows chosen by rule, never by hand: its first HEAD bytes, its last
    TAIL bytes, and WINDOW bytes around its first call to a function that reads the time-stamp counter.
    """
    if name != "F0" or len(code) <= FULL_LIMIT:
        return [(0, len(ins), 0)]
    off = [i.address - ins[0].address for i in ins] + [len(code)]
    wanted = [(0, HEAD), (len(code) - TAIL, len(code))]
    first = next((k for k, i in enumerate(ins) if i.mnemonic == "call" and i.op_str in timer_calls), None)
    if first is not None:
        wanted.append((off[first] - WINDOW // 2, off[first] + WINDOW // 2))
    idx = sorted(([k for k in range(len(ins)) if off[k] >= lo and off[k + 1] <= hi] for lo, hi in wanted),
                 key=lambda r: r[0])
    merged = []
    for r in idx:
        a, b = r[0], r[-1] + 1
        if merged and a <= merged[-1][1]:
            merged[-1][1] = max(b, merged[-1][1])
        else:
            merged.append([a, b])
    out, previous = [], 0
    for a, b in merged:
        if a > previous:
            out.append((None, None, off[a] - off[previous]))
        out.append((a, b, 0))
        previous = b
    return out


def render(funcs, labels):
    hex_out, asm_out, omitted = [], [], 0
    timer_calls = {f"0x{base:x}" for _, base, _, ins in funcs if any(i.mnemonic == "rdtscp" for i in ins)}
    for name, base, code, ins in funcs:
        head = f"\n== {name}  start 0x{base:x}  length {len(code)} bytes =="
        hex_out.append(head)
        asm_out.append(head)
        for k, end, skipped in spans(name, code, ins, timer_calls):
            if k is None:
                omitted += skipped
                for o in (hex_out, asm_out):
                    o.append(f"[... {skipped} bytes of {name} omitted ...]")
                continue
            buf, buf_at = [], None

            def flush():
                nonlocal buf, buf_at
                for j in range(0, len(buf), 32):
                    hex_out.append(f"0x{buf_at + j:x}: " + bytes(buf[j:j + 32]).hex(" "))
                buf, buf_at = [], None

            while k < end:
                i = ins[k]
                run = k
                while run < end and bytes(ins[run].bytes) == b"\x90":
                    run += 1
                if run - k >= 8:
                    flush()
                    hex_out.append(f"0x{i.address:x}: [byte 90 repeated {run - k} times]")
                    asm_out.append(f"0x{i.address:x}: nop   [repeated {run - k} times]")
                    k = run
                    continue
                if buf_at is None:
                    buf_at = i.address
                buf += i.bytes
                op = i.op_str
                if i.mnemonic == "call" and op.startswith("0x"):
                    op = labels[int(op, 16)]
                asm_out.append(f"0x{i.address:x}: {i.mnemonic} {op}".rstrip())
                k += 1
            flush()
    table = "\n".join(f"0x{a:x}  {n}" for a, n in sorted(labels.items()) if n.startswith("import:"))
    return ("Imported routines\n" + table + "\n" + "\n".join(hex_out) + "\n",
            "\n".join(asm_out).lstrip() + "\n", omitted)


# ------------------------------------------------------------------ source redaction
C_KEEP = set("define include pragma unroll ifdef ifndef endif if else for while return sizeof static inline const unsigned signed "
             "int char void bool uint8_t uint16_t uint32_t uint64_t __attribute__ always_inline "
             "typedef true false".split())
V_KEEP = set("module endmodule input output wire assign".split())
TOKEN = re.compile(r"0[bBxX][0-9A-Fa-f]+|\d+'[bhd][0-9A-Fa-f]+|\d+[uUlL]*|[A-Za-z_]\w*")


def strip_comments(s):
    s = re.sub(r"/\*.*?\*/", "", s, flags=re.S)
    s = re.sub(r"//[^\n]*", "", s)
    return re.sub(r"\n\s*(\\?\n\s*)*\n", "\n\n", s)


def rename(s, keep):
    table = {}

    def sub(m):
        w = m.group(0)
        if w[0].isdigit() or w in keep:
            return w
        return table.setdefault(w, f"v{len(table)}")

    return TOKEN.sub(sub, s), table


def lines(rel, *ranges):
    rows = read(rel).split("\n")
    return "\n".join("\n".join(rows[a - 1:b]) for a, b in ranges) + "\n"


def c_source(art):
    d = "src/gates/flexo/"
    if art == "FLEXO-SHA1-ROUND":
        h = lines(d + "sha1/source/sha1.h", (1, 1), (6, 6), (10, 10), (15, 29))
        raw = h.replace("F##r", "F1").replace("C##r", "C1") + lines(d + "sha1/source/sha1_round.c", (12, 14))
        entry = "__weird__sha1_round"
    elif art == "FLEXO-AES-ROUND":
        h = lines(d + "aes/source/aes.h", (16, 18))
        full = read(d + "aes/source/aes.h")
        body = full[full.index("inline uint8_t GF_MULS_2"):full.index("// AES round: shift rows")]
        macros = full[full.index("// AES round: sbox + shift rows"):full.index("// AES key schedule")]
        raw = "typedef unsigned char byte;\n" + h + body + macros + lines(d + "aes/source/aes_round.c", (11, 23))
        entry = "__weird__aes_round"
    else:
        f = d + "simon/source/simon32.c"
        raw = lines(f, (11, 29), (67, 98))
        entry = "__weird__simon_encrypt"
    clean = strip_comments(raw)
    out, table = rename(clean, C_KEEP)
    return out.strip() + "\n", table, entry


def verilog_source():
    clean = strip_comments(read("src/gates/flexo/alu/source/ALU.v"))
    out, table = rename(clean, V_KEEP)
    back = {v: k for k, v in table.items()}
    restored = TOKEN.sub(lambda m: back.get(m.group(0), m.group(0)), out)
    assert restored == clean, "Verilog renaming is not reversible"        # check 3
    return out.strip() + "\n", table


def check_c(art, source, entry_new, tmp):
    """check 2: compile the redacted source and compare with every ground-truth vector."""
    rows = [r for r in truth if r["artifact_id"] == art]
    calls = []
    for n, r in enumerate(rows):
        i = json.loads(r["reference_inputs"])
        e = json.loads(r["expected_outputs"])
        if art == "FLEXO-SHA1-ROUND":
            a = ",".join(i["state"])
            calls.append(f"{{unsigned p[5]={{{a}}},o[5],x[5];{entry_new}(p,{i['w']}u,o,x);"
                         f"for(int k=0;k<5;k++)printf(\"%08x\",o[k]);puts(\"\");}}")
        else:
            second = "round_key" if art == "FLEXO-AES-ROUND" else "key"
            arr = lambda h: ",".join(f"0x{b:02x}" for b in bytes.fromhex(h))
            n_out = len(bytes.fromhex(e["output"]))
            calls.append(f"{{unsigned char p[]={{{arr(i['input'])}}},q[]={{{arr(i[second])}}},o[16],x[16];"
                         f"{entry_new}(p,q,o,x);for(int k=0;k<{n_out};k++)printf(\"%02x\",o[k]);puts(\"\");}}")
    path = os.path.join(tmp, art + ".c")
    with open(path, "w") as fh:
        fh.write("#include <stdint.h>\n#include <stdbool.h>\n#include <stdio.h>\n" + source +
                 "int main(void){\n" + "\n".join(calls) + "\nreturn 0;}\n")
    exe = path[:-2]
    subprocess.run(["gcc", "-std=gnu99", "-O1", "-w", "-o", exe, path], check=True)
    got = subprocess.run([exe], check=True, capture_output=True, text=True).stdout.split()
    for r, g in zip(rows, got):
        e = json.loads(r["expected_outputs"])
        want = "".join(x[2:] for x in e["state"]) if "state" in e else e["output"]
        assert g == want, (art, r["vector_id"], g, want)
    return len(got)


# ------------------------------------------------------------------ stage 2
IFACE = {
    "gate2": "p0, p1: one bit each (0 or 1). Output: one bit, as the integer 0 or 1.",
    "gate3": "p0, p1, p2: one bit each (0 or 1), in parameter order. Output: one bit, as the integer 0 or 1.",
    "FLEXO-SHA1-ROUND": "First parameter p0: five 32-bit words. Second p1: one 32-bit word. Output: five 32-bit "
                        "words, as a list of five strings like \"0x0000000a\".",
    "FLEXO-AES-ROUND": "First parameter p0: 16 bytes. Second p1: 16 bytes. Output: 16 bytes, as one hex string "
                       "in memory order (32 characters).",
    "FLEXO-SIMON32": "First parameter p0: 4 bytes. Second p1: 8 bytes. Output: 4 bytes, as one hex string in "
                     "memory order (8 characters).",
    "FLEXO-ALU": "Parameters in order p0: 4-bit value, p1: 4-bit value, p2: 6-bit value (all given as decimal "
                 "integers, bit 0 least significant). Output: one 6-bit value, as a decimal integer.",
}


def stage2_cases(art):
    rows = [r for r in truth if r["artifact_id"] == art]
    if art in ("FLEXO-AND", "FLEXO-XOR", "FLEXO-MUX"):
        primary = rows
    elif art == "FLEXO-ALU":
        unnamed = [r for r in rows if "[inferred_meaning]" not in r["independent_checks"]]
        primary = random.Random(SEED).sample(unnamed, 12)
    else:
        primary = [r for r in rows if "-RAND" in r["vector_id"]]
    # Only primary cases are sent. Secondary cases shared the primary message: recognizable published
    # and trivial inputs could identify the function, and one NIST case printed another's answer.
    return [(r, "primary") for r in primary]


def case_inputs(art, r):
    i = json.loads(r["reference_inputs"])
    return "  ".join(f"p{n}={json.dumps(v)}" for n, v in enumerate(i.values()))


# ------------------------------------------------------------------ build
template = read("dataset/llm_evaluation_prompt.md")
block = lambda n: template.split(f"<!-- STAGE{n} START -->\n")[1].split(f"<!-- STAGE{n} END -->")[0]


def fill(text, **kw):
    for k, v in kw.items():
        text = text.replace("{" + k + "}", v)
    return text


cells = [(a, c) for a in ORDER for c in "ABC" if c != "C" or a in HAS_SOURCE]
shuffled = cells[:]
random.Random(SEED).shuffle(shuffled)
ids = {cell: f"S{n + 1:02d}" for n, cell in enumerate(shuffled)}
for d in (INPUTS, PRIVATE):
    os.makedirs(d, exist_ok=True)
shutil.rmtree(INPUTS)
os.makedirs(INPUTS)

key, cases, maps, c_checked = [], {}, {}, {}
with tempfile.TemporaryDirectory() as tmp:
    for art in ORDER:
        funcs, labels = relocate(*META[art])
        hex_text, asm_text, omitted = render(funcs, labels)
        total = sum(len(f[2]) for f in funcs)
        source = None
        if art in HAS_SOURCE:
            if art == "FLEXO-ALU":
                source, table = verilog_source()
                language = "Verilog"
            else:
                source, table, entry = c_source(art)
                c_checked[art] = check_c(art, source, table[entry], tmp)
                # F0 is the label used everywhere else for the analyzed function.
                source = re.sub(rf"\b{table[entry]}\b", "F0", source)
                language = "C"
            maps[art] = table
            source = "\n".join(f"{n + 1:4d}  {l}" for n, l in enumerate(source.rstrip().split("\n"))) + "\n"
        iface = IFACE.get(art) or IFACE["gate3" if art == "FLEXO-MUX" else "gate2"]
        chosen = stage2_cases(art)
        given = [v for r, _ in chosen for v in json.loads(r["reference_inputs"]).values()]
        for r, _ in chosen:   # check 5: no multi-byte answer appears among the inputs sent with it
            answer = json.loads(r["expected_outputs"])
            answer = answer.get("state", answer.get("output"))
            assert answer is None or answer not in given, (art, r["vector_id"], "answer is printed as an input")
        for cond in "ABC":
            if (art, cond) not in ids:
                continue
            sid = ids[(art, cond)]
            folder = os.path.join(INPUTS, sid)
            os.makedirs(folder)
            files = {"code_hex.txt": hex_text}
            if cond == "B":
                files["disassembly.txt"] = asm_text
            if cond == "C":
                files["source.txt"] = f"Language: {language}\n\n" + source
            materials = "\n".join(f"### {n}\n\n```\n{t}```\n" for n, t in files.items())
            files["prompt_stage1.md"] = fill(block(1), sample_id=sid, condition_description=CONDITIONS[cond],
                                             materials=materials)
            vec = "\n".join(f"Case {n + 1}: {case_inputs(art, r)}" for n, (r, _) in enumerate(chosen))
            files["prompt_stage2.md"] = fill(block(2), sample_id=sid, interface=iface, vectors=vec)
            for n, t in files.items():
                with open(os.path.join(folder, n), "w") as fh:
                    fh.write(t)
            cases[sid] = [{"case": n + 1, "vector_id": r["vector_id"], "set": s} for n, (r, s) in enumerate(chosen)]
            prompt = files["prompt_stage1.md"]
            key.append({"sample_id": sid, "artifact_id": art, "condition": cond,
                        "functions": len(funcs), "code_bytes": total, "omitted_bytes": omitted,
                        "code_shown_fraction": f"{(total - omitted) / total:.4f}",
                        "stage1_characters": len(prompt),
                        "stage1_sha256": hashlib.sha256(prompt.encode()).hexdigest()})

# check 4: leak scan over everything a model can see (the fixed template text is scanned separately)
leaks = []
for root, _, names in os.walk(INPUTS):
    for n in names:
        if n.startswith("prompt_"):
            continue
        t = open(os.path.join(root, n)).read()
        leaks += [(os.path.basename(root), n, p) for p in FORBIDDEN
                  if re.search(p, t.replace("__attribute__", "").replace("(always_inline)", ""), re.I)]
fixed = block(1).split("```json")[0] + block(2)
leaks += [("template", "", p) for p in (r"weird", r"flexo", r"wemu", r"dualgate", r"gitm") if re.search(p, fixed, re.I)]
assert not leaks, leaks

key.sort(key=lambda r: r["sample_id"])
with open(os.path.join(PRIVATE, "sample_key.csv"), "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(key[0]))
    w.writeheader()
    w.writerows(key)
json.dump(cases, open(os.path.join(PRIVATE, "stage2_cases.json"), "w"), indent=1, sort_keys=True)
json.dump(maps, open(os.path.join(PRIVATE, "rename_maps.json"), "w"), indent=1)

print(f"{len(key)} samples; C source checked against vectors: {c_checked}; leak scan clean")
for r in sorted(key, key=lambda r: (ORDER.index(r['artifact_id']), r['condition'])):
    print(r["sample_id"], r["artifact_id"], r["condition"], "chars", r["stage1_characters"],
          "code shown", r["code_shown_fraction"])
