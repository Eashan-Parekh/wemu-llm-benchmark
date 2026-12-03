"""Stage 1: fix test inputs and compute expected outputs WITHOUT using the emulator.

Usage:  python -B make_vectors.py <workdir>
<workdir> must contain src/, a scratch copy of the repository's src/ directory.
The reference wrappers compile shared libraries next to their C files, so they
are only ever run on the copy. Writes <workdir>/vectors.json.
"""
import json
import os
import random
import sys

work = os.path.abspath(sys.argv[1])
src = os.path.join(work, "src")
sys.path.insert(0, src)
os.chdir(src)

import unit_tests as ut  # noqa: E402

SEED = 20261127
rng = random.Random(SEED)
vectors = []


def add(vid, art, inputs, expected, source, checks, note=""):
    vectors.append(dict(vector_id=vid, artifact_id=art, inputs=inputs, expected=expected,
                        expected_source=source, checks=checks, note=note))


def check(name, kind, value, expected):
    return dict(name=name, kind=kind, agrees=(value == expected), value=value)


# ---------------------------------------------------------------- gates
def verifier_of(test_name):
    """Take the verifier lambda straight out of the repository's test function."""
    captured = {}
    original = ut.run_gate_test

    def capture(_name, _emulate, verifier, num_inputs, debug=False):
        captured.update(v=verifier, n=num_inputs)
        return True

    ut.run_gate_test = capture
    try:
        getattr(ut, test_name)()
    finally:
        ut.run_gate_test = original
    return captured["v"], captured["n"]


# Textbook definitions, written here independently of the repository.
TEXTBOOK = {
    "and": lambda a, b: 1 if (a, b) == (1, 1) else 0,
    "xor": lambda a, b: (a + b) % 2,
    "mux": lambda a, b, s: [a, b][s],
}
for gate in ("and", "xor", "mux"):
    verifier, n = verifier_of(f"test_flexo_{gate}")
    names = ["in1", "in2", "sel"][:n]
    for i in range(2 ** n):
        bits = [(i >> (n - 1 - k)) & 1 for k in range(n)]
        exp = {"out": int(verifier(*bits))}
        add(f"{gate.upper()}-{''.join(map(str, bits))}", f"FLEXO-{gate.upper()}",
            dict(zip(names, bits)), exp,
            f"verifier lambda in src/unit_tests.py::test_flexo_{gate}",
            [check("textbook definition (assistant-written)", "definition",
                   {"out": TEXTBOOK[gate](*bits)}, exp)])


# ---------------------------------------------------------------- SHA-1 round
def sha1_spec(state, w):
    """FIPS 180 round for 0 <= t <= 19, written from the specification."""
    a, b, c, d, e = state
    rol = lambda x, n: ((x << n) | (x >> (32 - n))) & 0xFFFFFFFF
    t = (rol(a, 5) + ((b & c) ^ (~b & d)) + e + 0x5A827999 + w) & 0xFFFFFFFF
    return [t, a, rol(b, 30), c, d]


def words(text):
    return [int(x, 16) for x in text.split()]


hx = lambda ws: [f"0x{x:08x}" for x in ws]
FIPS_SHA = "NIST SHA-1 example, message 'abc', csrc.nist.gov/csrc/media/projects/cryptographic-standards-and-guidelines/documents/examples/sha1.pdf"
H0 = "67452301 EFCDAB89 98BADCFE 10325476 C3D2E1F0"
published = [
    ("FIPS-T0", H0, 0x61626380, "0116FC33 67452301 7BF36AE2 98BADCFE 10325476"),
    ("FIPS-T1", "0116FC33 67452301 7BF36AE2 98BADCFE 10325476", 0x00000000,
     "8990536D 0116FC33 59D148C0 7BF36AE2 98BADCFE"),
    ("FIPS-T15", "196BEE77 9128F695 1181ED99 18C623F9 7EF6A7A2", None, None),
]
# t=15: input is the published state after t=14, output the published state after t=15.
published[2] = ("FIPS-T15", "196BEE77 9128F695 1181ED99 18C623F9 7EF6A7A2", 0x00000018,
                "20BDD62F 196BEE77 644A3DA5 1181ED99 18C623F9")
sha_cases = [(n, words(s), w, words(o)) for n, s, w, o in published]
sha_cases += [("ZERO", [0] * 5, 0, None), ("ONES", [0xFFFFFFFF] * 5, 0xFFFFFFFF, None)]
for k in (1, 2):
    sha_cases.append((f"RAND{k}", [rng.getrandbits(32) for _ in range(5)], rng.getrandbits(32), None))
for name, state, w, pub in sha_cases:
    exp = {"state": hx(ut.ref_sha1_round(state, w, round_num=0))}
    checks = [check("FIPS 180 round formula (assistant-written)", "reimplementation",
                    {"state": hx(sha1_spec(state, w))}, exp)]
    if pub:
        checks.insert(0, check(FIPS_SHA, "published", {"state": hx(pub)}, exp))
    add(f"SHA1R-{name}", "FLEXO-SHA1-ROUND", {"state": hx(state), "w": f"0x{w:08x}"}, exp,
        "src/tests/ref/sha1_round/sha1_round.c via ref_sha1_round(round_num=0)", checks,
        "" if pub else f"input chosen by assistant (seed {SEED} for RAND cases)")


# ---------------------------------------------------------------- AES round
def gmul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        a = ((a << 1) ^ (0x1B if a & 0x80 else 0)) & 0xFF
        b >>= 1
    return r


def sbox(x):
    inv = next((y for y in range(256) if gmul(x, y) == 1), 0)
    r = 0x63
    for s in range(5):
        r ^= ((inv << s) | (inv >> (8 - s))) & 0xFF
    return r


SBOX = [sbox(x) for x in range(256)]


def aes_spec(state, rk):
    """One full AES round (FIPS 197), column-major byte order, written from the specification."""
    s = [SBOX[x] for x in state]
    s = [s[(r + 4 * ((c + r) % 4))] for c in range(4) for r in range(4)]
    out = []
    for c in range(4):
        col = s[4 * c:4 * c + 4]
        for r in range(4):
            out.append(gmul(col[r], 2) ^ gmul(col[(r + 1) % 4], 3) ^ col[(r + 2) % 4]
                       ^ col[(r + 3) % 4] ^ rk[4 * c + r])
    return out


FIPS_AES = "FIPS 197 (2001) Appendix B round 1 and Appendix A.1 words w4-w7, nvlpubs.nist.gov/nistpubs/fips/nist.fips.197.pdf"
B = lambda t: list(bytes.fromhex(t))
h = lambda bs: bytes(bs).hex()
aes_cases = [("FIPS-R1", B("193de3bea0f4e22b9ac68d2ae9f84808"), B("a0fafe1788542cb123a339392a6c7605"),
              B("a49c7ff2689f352b6b5bea43026a5049")),
             ("ZERO", [0] * 16, [0] * 16, None)]
for k in (1, 2):
    aes_cases.append((f"RAND{k}", list(rng.randbytes(16)), list(rng.randbytes(16)), None))
for name, block, key, pub in aes_cases:
    exp = {"output": h(ut.ref_aes_round(block, key))}
    checks = [check("FIPS 197 round (assistant-written)", "reimplementation",
                    {"output": h(aes_spec(block, key))}, exp)]
    if pub:
        checks.insert(0, check(FIPS_AES, "published", {"output": h(pub)}, exp))
    add(f"AESR-{name}", "FLEXO-AES-ROUND", {"input": h(block), "round_key": h(key)}, exp,
        "src/tests/ref/aes_round/aes_round.c via ref_aes_round", checks,
        "" if pub else f"input chosen by assistant (seed {SEED} for RAND cases)")

# ---------------------------------------------------------------- Simon32
simon_cases = [("RECALLED-STD", B("65656877"), B("1918111009080100"), "c69be9bb"),
               ("ZERO", [0] * 4, [0] * 8, None)]
for k in (1, 2):
    simon_cases.append((f"RAND{k}", list(rng.randbytes(4)), list(rng.randbytes(8)), None))
for name, block, key, recalled in simon_cases:
    exp = {"output": h(ut.ref_simon32(block, key))}
    checks = []
    if recalled:
        checks.append(check("Simon32/64 vector RECALLED from assistant memory; NOT verified against any retrieved source",
                            "unverified_recall", {"output": recalled}, exp))
    add(f"SIMON-{name}", "FLEXO-SIMON32", {"input": h(block), "key": h(key)}, exp,
        "src/tests/ref/simon32/simon32.c via ref_simon32", checks,
        "input recalled from the Simon32/64 standard vector (unverified)" if recalled
        else f"input chosen by assistant (seed {SEED} for RAND cases)")


# ---------------------------------------------------------------- ALU
def alu_verilog(x, y, ctl):
    """Line-by-line transliteration of src/gates/flexo/alu/source/ALU.v (not simulated)."""
    zx, nx, zy, ny, f, no = [(ctl >> i) & 1 for i in range(6)]
    xv = 0 if zx else x
    xv = (~xv & 0xF) if nx else xv
    yv = 0 if zy else y
    yv = (~yv & 0xF) if ny else yv
    r = ((xv + yv) & 0xF) if f else (xv & yv)
    r = (~r & 0xF) if no else r
    return r | (int(r == 0) << 4) | (((r >> 3) & 1) << 5)


disagreements = sum((ut.ref_alu(x, y, c) & 0x3F) != alu_verilog(x, y, c)
                    for x in range(16) for y in range(16) for c in range(64))

# Control words from the nand2tetris Hack ALU convention (zx nx zy ny f no), recalled by the assistant.
HACK = [("0", "101010"), ("1", "111111"), ("-1", "111010"), ("x", "001100"), ("y", "110000"),
        ("!x", "001101"), ("!y", "110001"), ("-x", "001111"), ("-y", "110011"), ("x+1", "011111"),
        ("y+1", "110111"), ("x-1", "001110"), ("y-1", "110010"), ("x+y", "000010"),
        ("x-y", "010011"), ("y-x", "000111"), ("x&y", "000000"), ("x|y", "010101")]
ctl_of = {name: sum(int(b) << i for i, b in enumerate(bits)) for name, bits in HACK}
alu_cases = [(ctl_of[name], name, 5, 3) for name, _ in HACK]
alu_cases += [(ctl_of[name], name, x, y) for name, x, y in (("x+y", 15, 1), ("x+y", 7, 1), ("x&y", 15, 15))]
# Every remaining control word, at the same fixed x=5, y=3. These have no conventional operation name.
alu_cases += [(c, None, 5, 3) for c in range(64) if c not in ctl_of.values()]
for c, name, x, y in alu_cases:
    raw = ut.ref_alu(x, y, c) & 0x3F
    exp = {"out6": raw, "result": raw & 0xF, "zr": (raw >> 4) & 1, "ng": (raw >> 5) & 1}
    v = alu_verilog(x, y, c)
    checks = [check("ALU.v transliteration (assistant-written)", "reimplementation",
                    {"out6": v, "result": v & 0xF, "zr": (v >> 4) & 1, "ng": (v >> 5) & 1}, exp)]
    if name:
        arith = eval(name.replace("!", "~"), {"__builtins__": {}}, {"x": x, "y": y}) & 0xF
        checks.append(dict(name=f"4-bit arithmetic meaning '{name}' (Hack naming is inferred)", kind="inferred_meaning",
                           agrees=(arith == exp["result"]), value={"result": arith}))
    add(f"ALU-c{c:02d}-x{x:02d}-y{y:02d}", "FLEXO-ALU", {"x": x, "y": y, "control": c}, exp,
        "src/tests/ref/alu/alu.c via ref_alu, masked to 6 bits", checks)

with open(os.path.join(work, "vectors.json"), "w") as fh:
    json.dump({"seed": SEED, "alu_c_vs_verilog_transliteration": {"combinations": 16384, "disagreements": disagreements},
               "vectors": vectors}, fh, indent=1)

bad = [(v["vector_id"], c["name"]) for v in vectors for c in v["checks"] if not c["agrees"]]
print("vectors:", len(vectors), "| ALU C-vs-Verilog disagreements:", disagreements, "| failed checks:", bad)
