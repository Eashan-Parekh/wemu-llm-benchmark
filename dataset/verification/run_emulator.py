"""Stage 2: run the fixed vectors through WeMu and record what it returns.

Usage:  python -B run_emulator.py <workdir>
Needs <workdir>/src (scratch copy of the repository's src/) and <workdir>/vectors.json.
Writes <workdir>/emulator_results.json after every case. Expected values are not touched.
If that file already exists, vectors recorded in it are skipped, provided the binaries and
environment are unchanged. Use a new workdir to run everything again.
This is WeMu emulation only, not execution on a physical processor.
"""
import hashlib
import json
import os
import platform
import sys
import time
from importlib.metadata import version

work = os.path.abspath(sys.argv[1])
src = os.path.join(work, "src")
sys.path.insert(0, src)
os.chdir(src)

from unicorn.x86_const import (UC_X86_REG_RCX, UC_X86_REG_RDI,  # noqa: E402
                               UC_X86_REG_RDX, UC_X86_REG_R8, UC_X86_REG_RSI)
from tests import flexo_tests as ft  # noqa: E402

data = json.load(open(os.path.join(work, "vectors.json")))
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
ELF = {"FLEXO-AND": "gates/flexo/gates/gate_and.elf", "FLEXO-XOR": "gates/flexo/gates/gate_xor.elf",
       "FLEXO-MUX": "gates/flexo/gates/gate_mux.elf", "FLEXO-SHA1-ROUND": "gates/flexo/sha1/sha1_round.elf",
       "FLEXO-AES-ROUND": "gates/flexo/aes/aes_round-16.elf", "FLEXO-SIMON32": "gates/flexo/simon/simon32-14.elf",
       "FLEXO-ALU": "gates/flexo/alu/ALU-2.elf"}
results = {"environment": {"python": platform.python_version(), "unicorn": version("unicorn"),
                           "machine": platform.machine(), "system": platform.system()},
           "binary_sha256": {k: sha(v) for k, v in ELF.items()},
           "gate_address_probe": [], "vectors": {}}
path = os.path.join(work, "emulator_results.json")
if os.path.exists(path):
    old = json.load(open(path))
    assert all(old[k] == results[k] for k in ("environment", "binary_sha256")), "binaries or environment changed"
    results = old


def save():
    with open(os.path.join(work, "emulator_results.json"), "w") as fh:
        json.dump(results, fh, indent=1)


# --- Probe: call every gate entry point inside ONE file (gate_and.elf). ---
# (function, start, end, rand call, number of inputs): addresses as in src/tests/flexo_tests.py
GATES = [("and", 0x11e0, 0x13fb, 0x11f9, 2), ("or", 0x1400, 0x161b, 0x1419, 2),
         ("not", 0x1620, 0x17d5, 0x1632, 1), ("nand", 0x17e0, 0x19fb, 0x17f9, 2),
         ("xor", 0x1a00, 0x1c1b, 0x1a19, 2), ("mux", 0x1c20, 0x1ec2, 0x1c42, 3),
         ("xor3", 0x1ed0, 0x2172, 0x1ef2, 3), ("xor4", 0x2180, 0x24b3, 0x21ab, 4)]
ARGS = [UC_X86_REG_RDI, UC_X86_REG_RSI, UC_X86_REG_RDX, UC_X86_REG_RCX, UC_X86_REG_R8]
for fn, start, end, rand, n in [] if results["gate_address_probe"] else GATES:
    table = []
    for i in range(2 ** n):
        bits = [(i >> (n - 1 - k)) & 1 for k in range(n)]
        regs = dict(zip(ARGS, bits + [ft.OUT_ADDR_BOOL]))
        out = ft._emulate_boolean_gate(f"probe-{fn}", ELF["FLEXO-AND"], start, end, rand, regs)
        table.append({"inputs": bits, "out": out})
    results["gate_address_probe"].append({"file": ELF["FLEXO-AND"], "function": fn,
                                          "start": hex(start), "table": table})
    print("probe", fn, "".join(str(r["out"]) for r in table), flush=True)
    save()

# --- Fixed vectors, through the repository's own wrapper functions. ---
B = lambda t: list(bytes.fromhex(t))
words = lambda ws: [int(x, 16) for x in ws]


def run(v):
    art, i = v["artifact_id"], v["inputs"]
    if art == "FLEXO-AND":
        return {"out": ft.emulate_flexo_and(i["in1"], i["in2"])}, None
    if art == "FLEXO-XOR":
        return {"out": ft.emulate_flexo_xor(i["in1"], i["in2"])}, None
    if art == "FLEXO-MUX":
        return {"out": ft.emulate_flexo_mux(i["in1"], i["in2"], i["sel"])}, None
    if art == "FLEXO-SHA1-ROUND":
        out, err = ft.emulate_flexo_sha1_round(words(i["state"]), int(i["w"], 16))
        return {"state": [f"0x{x:08x}" for x in out]}, [f"0x{x:08x}" for x in err]
    if art == "FLEXO-AES-ROUND":
        out, err = ft.emulate_flexo_aes_round(B(i["input"]), B(i["round_key"]))
        return {"output": bytes(out).hex()}, bytes(err).hex()
    if art == "FLEXO-SIMON32":
        out, err = ft.emulate_flexo_simon32(B(i["input"]), B(i["key"]))
        return {"output": bytes(out).hex()}, bytes(err).hex()
    out, err = ft.emulate_flexo_alu(i["x"], i["y"], i["control"])
    o = out & 0x3F
    return {"out6": o, "result": o & 0xF, "zr": (o >> 4) & 1, "ng": (o >> 5) & 1}, {"raw_out": out, "error_byte": err}


for v in data["vectors"]:
    if v["vector_id"] in results["vectors"]:
        continue
    t0 = time.time()
    try:
        observed, err = run(v)
        rec = {"observed": observed, "error_output": err, "match": observed == v["expected"]}
    except Exception as exc:  # recorded, never hidden
        rec = {"observed": None, "error_output": None, "match": None, "exception": repr(exc)}
    rec["seconds"] = round(time.time() - t0, 2)
    results["vectors"][v["vector_id"]] = rec
    print(v["vector_id"], rec["match"], rec["seconds"], rec.get("exception", ""), flush=True)
    save()
print("DONE", flush=True)
