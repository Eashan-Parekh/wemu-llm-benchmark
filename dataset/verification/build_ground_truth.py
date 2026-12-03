"""Stage 3: merge vectors.json and emulator_results.json (in this folder) into ../ground_truth.csv
and the human-readable vector_review.md.

Usage:  python -B build_ground_truth.py
"""
import csv
import json
import os

here = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(here, "vectors.json")))
emu = json.load(open(os.path.join(here, "emulator_results.json")))
J = lambda x: json.dumps(x, separators=(",", ":"))

COMMON = ("Emulator results are WeMu/Unicorn only, with the infinite cache model and rand() forced to a fixed value; "
          "no physical-CPU verification.")
GATE_NOTE = (" gate_and.elf, gate_xor.elf and gate_mux.elf are byte-identical; behavior belongs to the function "
             "at the entry address, not to the file name (see verification/gate_binary_investigation.md).")


def gate(op, sym, addr, desc, inp, line, cov):
    return dict(operation=op, binary_path=f"src/gates/flexo/gates/gate_{op.lower()}.elf", function_symbol=sym,
                entry_address=addr, behavior_description=desc, input_description=inp,
                output_description="One byte at the output pointer, 0 or 1.",
                evidence_file="src/unit_tests.py; src/tests/flexo_tests.py",
                evidence_location=f"unit_tests.py:{line}; flexo_tests.py:{ {'AND': 93, 'XOR': 156, 'MUX': 207}[op]}",
                emulator_test=f"test_flexo_{op.lower()}", test_coverage=cov,
                limitations=COMMON + GATE_NOTE + " No source file for this function is in the repository.")


META = {
    "FLEXO-AND": gate("AND", "_Z12__weird__andbbRb", "0x11e0", "out = in1 AND in2.",
                      "in1 (RDI), in2 (RSI), single bits; RDX = output pointer.", 81, "All 4 inputs (exhaustive)."),
    "FLEXO-XOR": gate("XOR", "_Z12__weird__xorbbRb", "0x1a00", "out = in1 XOR in2.",
                      "in1 (RDI), in2 (RSI), single bits; RDX = output pointer.", 97, "All 4 inputs (exhaustive)."),
    "FLEXO-MUX": gate("MUX", "_Z12__weird__muxbbbRb", "0x1c20", "out = in1 if sel = 0, else in2.",
                      "in1 (RDI), in2 (RSI), sel (RDX), single bits; RCX = output pointer.", 109,
                      "All 8 inputs (exhaustive)."),
    "FLEXO-SHA1-ROUND": dict(
        operation="SHA-1 round", binary_path="src/gates/flexo/sha1/sha1_round.elf",
        function_symbol="__weird__sha1_round", entry_address="0x1550",
        behavior_description="One SHA-1 round of the first stage (t=0..19): temp = ROL(a,5) + ((b&c)|(~b&d)) + e + w + 0x5A827999; "
                             "new state = [temp, a, ROL(b,30), c, d], all mod 2^32. No final addition of the initial hash.",
        input_description="state: five 32-bit words a..e (RDI, little-endian in memory); w: 32-bit message word (RSI).",
        output_description="Five 32-bit words (RDX); RCX receives error-flag words.",
        evidence_file="src/tests/ref/sha1_round/sha1_round.c; src/gates/flexo/sha1/source/sha1_round.c; sha1.h",
        evidence_location="ref sha1_round.c:9-40; sha1_round.c:12-14 (round type 1); sha1.h:15-29; unit_tests.py:125",
        emulator_test="test_flexo_sha1_round (random, unseeded)", test_coverage="7 fixed vectors; not exhaustive.",
        limitations=COMMON + " Only the first-stage function and constant. Source-to-binary correspondence is not proven."),
    "FLEXO-AES-ROUND": dict(
        operation="AES round", binary_path="src/gates/flexo/aes/aes_round-16.elf",
        function_symbol="__weird__aes_round", entry_address="0x1c30",
        behavior_description="One full AES encryption round: SubBytes, ShiftRows, MixColumns, AddRoundKey with the supplied round key. "
                             "No key schedule.",
        input_description="input: 16-byte state, column-major (RDI); round_key: 16 bytes (RSI). Hex strings in memory order.",
        output_description="16-byte state (RDX); RCX receives error-flag bytes.",
        evidence_file="src/tests/ref/aes_round/aes_round.c; src/gates/flexo/aes/source/aes_round.c; aes.h",
        evidence_location="ref aes_round.c:28-45; aes_round.c:17-23; aes.h MixColumns_RoundKey; unit_tests.py:149",
        emulator_test="test_flexo_aes_round (random, unseeded)", test_coverage="4 fixed vectors; not exhaustive.",
        limitations=COMMON + " Final AES round (no MixColumns) not covered. Source-to-binary correspondence is not proven."),
    "FLEXO-SIMON32": dict(
        operation="Simon32", binary_path="src/gates/flexo/simon/simon32-14.elf",
        function_symbol="__weird__simon_encrypt", entry_address="0x1440",
        behavior_description="Simon block encryption, 32-bit block, 64-bit key; the source defaults to 32 rounds with an on-the-fly key schedule.",
        input_description="input: 4 bytes, big-endian 16-bit words x then y (RDI); key: 8 bytes, big-endian, first word used last of the four (RSI).",
        output_description="4 bytes, big-endian x then y (RDX); RCX receives error-flag bytes.",
        evidence_file="src/tests/ref/simon32/simon32.c; src/gates/flexo/simon/source/simon32.c",
        evidence_location="ref simon32.c:16-39; source simon32.c:67-98; unit_tests.py:175",
        emulator_test="test_flexo_simon32 (random, unseeded)", test_coverage="4 fixed vectors; not exhaustive.",
        limitations=COMMON + " No retrieved published vector: expected values rest on the repository reference, which matches the "
                    "artifact's own source. Meaning of '-14' in the file name is unknown. Source-to-binary correspondence is not proven."),
    "FLEXO-ALU": dict(
        operation="ALU", binary_path="src/gates/flexo/alu/ALU-2.elf",
        function_symbol="_Z12__weird__aluPhS_S_S_S_", entry_address="0x12d0",
        behavior_description="4-bit ALU. Control bits 0..5 = zx,nx,zy,ny,f,no: optionally zero then invert x and y; "
                             "f=1 adds (mod 16), f=0 ANDs; no inverts the result. zr = result is 0; ng = result bit 3.",
        input_description="x, y: 4-bit values (RDI, RSI pointers); control: 6-bit value (RDX pointer).",
        output_description="out6 (RCX): bits 0-3 result, bit 4 zr, bit 5 ng. R8 receives an error byte.",
        evidence_file="src/tests/ref/alu/alu.c; src/gates/flexo/alu/source/ALU.v; ALU.cpp",
        evidence_location="ref alu.c:5-32; ALU.v:26-81; ALU.cpp:28-59; unit_tests.py:201",
        emulator_test="test_flexo_alu (one random, unseeded)",
        test_coverage="67 of 16,384 input combinations: all 64 control words with x=5,y=3, plus 3 extra cases.",
        limitations=COMMON + " Far from exhaustive on the binary. __weird__alu in ALU.cpp is a stub; that the binary was generated "
                    "from ALU.v is an inference. Operation names such as 'x-y' follow the Hack ALU convention (inferred)."),
}

rows = []
for v in data["vectors"]:
    m = META[v["artifact_id"]]
    r = emu["vectors"].get(v["vector_id"], {})
    kinds = {c["kind"] for c in v["checks"] if c["agrees"]}
    failed = [c for c in v["checks"] if not c["agrees"]]
    match = r.get("match")
    if v["artifact_id"] in ("FLEXO-AND", "FLEXO-XOR", "FLEXO-MUX"):
        evidence = "repository_test_verifier"
        confidence = "high"
    elif "published" in kinds:
        evidence = "reference_code+published_vector"
        confidence = "high"
    else:
        evidence = "reference_code"
        confidence = "medium"
    if match is not True or failed:
        confidence = "low"
    limits = m["limitations"] + (" " + v["note"][0].upper() + v["note"][1:] + "." if v["note"] else "")
    rows.append({
        "vector_id": v["vector_id"], "artifact_id": v["artifact_id"],
        **{k: m[k] for k in ("operation", "binary_path", "function_symbol", "entry_address",
                             "behavior_description", "input_description", "output_description")},
        "reference_inputs": J(v["inputs"]), "expected_outputs": J(v["expected"]),
        "expected_source": v["expected_source"],
        "independent_checks": "; ".join(f"[{c['kind']}] {c['name']}: {'agrees' if c['agrees'] else 'DISAGREES'}"
                                        for c in v["checks"]),
        "emulator_observed": "" if r.get("observed") is None else J(r["observed"]),
        "emulator_error_output": "" if r.get("error_output") is None else J(r["error_output"]),
        "emulator_match": {True: "yes", False: "no"}.get(match, "not_established"),
        "evidence_type": evidence,
        **{k: m[k] for k in ("evidence_file", "evidence_location", "emulator_test", "test_coverage")},
        "confidence": confidence, "limitations": limits,
    })

out = os.path.join(here, "..", "ground_truth.csv")
with open(out, "w", newline="") as fh:
    w = csv.DictWriter(fh, fieldnames=list(rows[0]))
    w.writeheader()
    w.writerows(rows)
print(len(rows), "rows written to", os.path.normpath(out))


# ---------------------------------------------------------------- review sheet
def basis(r):
    labels = {"published": "published", "definition": "textbook", "reimplementation": "second implementation",
              "inferred_meaning": "inferred meaning", "unverified_recall": "recalled (not evidence)"}
    return ", ".join(v for k, v in labels.items() if f"[{k}]" in r["independent_checks"]) or "none"


cell = lambda s: s.replace("|", "\\|")
doc = ["# Vector review sheet", "",
       "Generated by `build_ground_truth.py`; `../ground_truth.csv` is authoritative. "
       "Emulator results are WeMu only, not physical-CPU results.", ""]
for art in dict.fromkeys(r["artifact_id"] for r in rows):
    group = [r for r in rows if r["artifact_id"] == art]
    doc += [f"## {art}", "", group[0]["behavior_description"], "",
            "| Vector | Inputs | Expected | Emulator match | Extra checks | Confidence |", "|---|---|---|---|---|---|"]
    for r in group:
        i, e = json.loads(r["reference_inputs"]), json.loads(r["expected_outputs"])
        if art == "FLEXO-ALU":
            c = i["control"]
            bits = " ".join(n for k, n in enumerate(["zx", "nx", "zy", "ny", "f", "no"]) if c >> k & 1) or "none"
            ins = f"x={i['x']} y={i['y']} control={c} ({bits})"
            if "meaning '" in r["independent_checks"]:
                ins += f"; inferred `{r['independent_checks'].split(chr(109) + 'eaning ' + chr(39))[1].split(chr(39))[0]}`"
            exp = f"result={e['result']} zr={e['zr']} ng={e['ng']}"
        else:
            show = lambda d: "<br>".join(f"{k}=`{' '.join(v) if isinstance(v, list) else v}`" for k, v in d.items())
            ins, exp = show(i), show(e)
        doc.append(f"| {r['vector_id']} | {cell(ins)} | {exp} | {r['emulator_match']} | {basis(r)} | {r['confidence']} |")
    doc.append("")
with open(os.path.join(here, "vector_review.md"), "w") as fh:
    fh.write("\n".join(doc))
print("review sheet written")
