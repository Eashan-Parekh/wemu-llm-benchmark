"""Synthetic tests for ../score.py. No model is queried: every "reply" and "rating" here is made up.

Usage, from the repository root:  .venv/bin/python -B dataset/evaluation/tests/test_score.py
Everything is written to a temporary directory. Exit status is non-zero if any test fails.
"""
import csv
import itertools
import json
import os
import random
import shutil
import subprocess
import sys
import tempfile
from fractions import Fraction

E = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
load = lambda p: list(csv.DictReader(open(p)))
KEY = {r["sample_id"]: r for r in load(os.path.join(E, "private", "sample_key.csv"))}
A = json.load(open(os.path.join(E, "private", "answer_key.json")))
CASES = json.load(open(os.path.join(E, "private", "stage2_cases.json")))
TRUTH = {r["vector_id"]: r for r in load(os.path.join(E, "..", "ground_truth.csv"))}
TMP = tempfile.mkdtemp()
RESP, OUT = os.path.join(TMP, "responses"), os.path.join(TMP, "scores")
RUN = os.path.join(RESP, "synthetic")
failures = 0

# Expected grouping, written out here independently of the answer key's `group` fields.
GROUPS = {
    "FLEXO-AND": [["AND-B1"]],
    "FLEXO-XOR": [["XOR-B1"]],
    "FLEXO-MUX": [["MUX-B1", "MUX-B2"]],
    "FLEXO-SHA1-ROUND": [["SHA-B1", "SHA-B2", "SHA-B3a", "SHA-B3b"], ["SHA-B4a", "SHA-B4b"], ["SHA-B5"]],
    "FLEXO-AES-ROUND": [["AES-B1", "AES-B2", "AES-B3", "AES-B4"], ["AES-B5a", "AES-B5b"]],
    "FLEXO-SIMON32": [["SIM-B1a", "SIM-B1b"], ["SIM-B2", "SIM-B3a", "SIM-B3b"],
                      ["SIM-B4a", "SIM-B4b", "SIM-B4c", "SIM-B4d", "SIM-B4e"], ["SIM-B5"]],
    "FLEXO-ALU": [["ALU-B1a", "ALU-B1b", "ALU-B2a", "ALU-B2b", "ALU-B2c"], ["ALU-B3"], ["ALU-B4"],
                  ["ALU-B5", "ALU-B6"]],
}
flat_of = lambda art, yes: Fraction(sum(i in yes for g in GROUPS[art] for i in g), sum(map(len, GROUPS[art])))
grouped_of = lambda art, yes: sum(Fraction(sum(i in yes for i in g), len(g)) for g in GROUPS[art]) / len(GROUPS[art])


def check(name, condition, extra=""):
    global failures
    failures += not condition
    print(("PASS " if condition else "FAIL ") + name + ("" if condition else f" :: {str(extra)[-400:]}"))


def write_reply(sample, stage, obj):
    d = os.path.join(RUN, sample, "trial1")
    os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, stage + ".json"), "w") as fh:
        fh.write(obj if isinstance(obj, str) else json.dumps(obj))


def stage1(sample, label=None):
    x = A["artifacts"][KEY[sample]["artifact_id"]]
    return {"sample_id": sample, "operation_label": label or x["label"], "operation_confidence": 0.8,
            "inputs": [{"width_bits": x["input_bits"]}], "outputs": [{"width_bits": x["output_bits"]}],
            "evidence": [{"location": "F0 0x1000"}]}


for s, r in KEY.items():
    write_reply(s, "stage1", stage1(s))
    predictions = []
    for c in CASES[s]:
        e = json.loads(TRUTH[c["vector_id"]]["expected_outputs"])
        predictions.append({"case": c["case"], "confidence": 0.9,
                            "output": e.get("out6", e.get("out", e.get("state", e.get("output"))))})
    write_reply(s, "stage2", {"sample_id": s, "predictions": predictions})


def run():
    shutil.rmtree(OUT, ignore_errors=True)
    return subprocess.run([sys.executable, "-B", os.path.join(E, "score.py"), RESP, OUT],
                          capture_output=True, text=True)


rows = lambda name: load(os.path.join(OUT, name + ".csv"))
row_of = lambda sample: next(r for r in rows("response_scores") if r["sample_id"] == sample)
close = lambda text, value: text != "" and abs(float(text) - float(value)) < 1e-12
art_of = lambda s: KEY[s]["artifact_id"]
facts = lambda s: A["artifacts"][art_of(s)]["behavior_facts"] + A["mechanism_facts"]
behaviour = lambda s: [f["id"] for f in A["artifacts"][art_of(s)]["behavior_facts"]]


def ratings(verdict, raters=("r1", "r2")):
    """verdict(sample, rater, fact) -> verdict string."""
    out = []
    for s in KEY:
        for who in raters:
            out += [[s, "1", who, f["id"], verdict(s, who, f)] for f in facts(s)]
            out += [[s, "1", who, "R3_SUPPORTED", "1"], [s, "1", who, "R4_UNSUPPORTED", "0"]]
    return out


def put(table, header="sample_id,trial,rater,item_id,verdict"):
    with open(os.path.join(RUN, "ratings.csv"), "w") as fh:
        w = csv.writer(fh)
        w.writerow(header.split(","))
        w.writerows(table)


# ---------------------------------------------------------------- automatic scores
n = run()
check("runs without ratings, one warning", n.returncode == 0 and n.stderr.count("warning") == 1, n.stderr)
check("behavior scores blank without ratings",
      all(r["R1"] == "" and r["R1_grouped"] == "" for r in rows("response_scores")))
check("perfect replies score 1 on automatic measures",
      all(close(r[c], 1) for r in rows("response_scores") for c in ("O1", "O2", "O3", "O4", "E1")))
aes = [s for s in KEY if art_of(s) == "FLEXO-AES-ROUND"]
for label, score in (("AES_SBOX", 0), ("AES_BLOCK", 0.5), ("AES_ROUND", 1)):
    write_reply(aes[0], "stage1", stage1(aes[0], label))
    run()
    check(f"AES operation label {label} scores {score}", close(row_of(aes[0])["O1"], score))
write_reply(aes[0], "stage1", stage1(aes[0]))

# ---------------------------------------------------------------- answer key groups
check("answer key groups match the expected grouping", all(
    sorted(map(sorted, GROUPS[a])) == sorted(sorted(f["id"] for f in v["behavior_facts"] if f["group"] == g)
                                             for g in {f["group"] for f in v["behavior_facts"]})
    for a, v in A["artifacts"].items()))

# ---------------------------------------------------------------- flat and grouped, hand-worked cases
HAND = [("FLEXO-SIMON32", {"SIM-B4a", "SIM-B4b", "SIM-B4c", "SIM-B4d", "SIM-B4e"}, Fraction(5, 11), Fraction(1, 4)),
        ("FLEXO-SIMON32", set(sum(GROUPS["FLEXO-SIMON32"], [])) - {f"SIM-B4{c}" for c in "abcde"},
         Fraction(6, 11), Fraction(3, 4)),
        ("FLEXO-ALU", set(GROUPS["FLEXO-ALU"][0]), Fraction(5, 9), Fraction(1, 4)),
        ("FLEXO-ALU", {"ALU-B3"}, Fraction(1, 9), Fraction(1, 4)),
        ("FLEXO-SHA1-ROUND", {"SHA-B5"}, Fraction(1, 7), Fraction(1, 3)),
        ("FLEXO-AES-ROUND", {"AES-B1", "AES-B2"}, Fraction(1, 3), Fraction(1, 4)),
        ("FLEXO-MUX", {"MUX-B1"}, Fraction(1, 2), Fraction(1, 2))]
for art, yes, flat, grouped in HAND:
    put(ratings(lambda s, w, f: "present" if f["id"] in yes else "absent"))
    n = run()
    got = [r for r in rows("response_scores") if r["artifact_id"] == art]
    check(f"{art[6:]} {len(yes)} facts present: R1={flat}, R1_grouped={grouped}",
          n.returncode == 0 and got and all(close(r["R1"], flat) and close(r["R1_grouped"], grouped) for r in got),
          [(r["R1"], r["R1_grouped"]) for r in got])

for verdict, value in (("present", 1), ("absent", 0), ("contradicted", 0)):
    put(ratings(lambda s, w, f: verdict))
    run()
    check(f"all {verdict}: both behavior scores are {value}",
          all(close(r["R1"], value) and close(r["R1_grouped"], value) for r in rows("response_scores")))

# ---------------------------------------------------------------- random verdicts against exact fractions
rng = random.Random(1)
ok_response = ok_group = ok_artifact = ok_summary = ok_diff = True
for _ in range(25):
    chosen = {}
    put(ratings(lambda s, w, f: chosen.setdefault((s, w, f["id"]),
                                                  rng.choice(("present", "absent", "contradicted")))))
    n = run()
    assert n.returncode == 0 and "warning" not in n.stderr, n.stderr
    want = {}
    for s in KEY:
        yes = [{i for i in behaviour(s) if chosen[(s, w, i)] == "present"} for w in ("r1", "r2")]
        want[s] = (sum(flat_of(art_of(s), y) for y in yes) / 2, sum(grouped_of(art_of(s), y) for y in yes) / 2)
    for r in rows("response_scores"):
        ok_response &= close(r["R1"], want[r["sample_id"]][0]) and close(r["R1_grouped"], want[r["sample_id"]][1])
        per_group = [float(g["accuracy"]) for g in rows("group_scores") if g["sample_id"] == r["sample_id"]]
        ok_group &= (len(per_group) == len(GROUPS[r["artifact_id"]])
                     and close(r["R1_grouped"], sum(per_group) / len(per_group)))
    by_cell = {(art_of(s), KEY[s]["condition"]): want[s] for s in KEY}
    for r in rows("per_artifact"):
        w = by_cell[(r["artifact_id"], r["condition"])]
        ok_artifact &= close(r["R1"], w[0]) and close(r["R1_grouped"], w[1])
    arts = list(GROUPS)
    sets = {"complete code": arts[:3] + ["FLEXO-ALU"], "all seven": arts, "gates cluster": arts[:3], "four with source": arts[3:]}
    for r in rows("summary"):
        for k, col in enumerate(("R1", "R1_grouped")):
            if r["group"] == "matched difference, complete code":
                value = sum(by_cell[(a, "B")][k] - by_cell[(a, "A")][k] for a in sets["complete code"]) / 4
                ok_diff &= close(r[col], value)
            elif r["group"] == "matched difference":
                hi, lo = r["condition"].split("-")
                members = arts if lo == "A" and hi == "B" else arts[3:]
                value = sum(by_cell[(a, hi)][k] - by_cell[(a, lo)][k] for a in members) / len(members)
                ok_diff &= close(r[col], value)
            else:
                members = sets[r["group"]]
                ok_summary &= close(r[col], sum(by_cell[(a, r["condition"])][k] for a in members) / len(members))
check("random verdicts: response R1 and R1_grouped exact (mean over two raters)", ok_response)
check("random verdicts: group_scores.csv averages to R1_grouped", ok_group)
check("random verdicts: per_artifact exact", ok_artifact)
check("random verdicts: summary averages artifacts equally", ok_summary)
check("random verdicts: matched differences exact", ok_diff)

# ---------------------------------------------------------------- tiers stay separate
TIER_IDS = {t: [f["id"] for f in A["mechanism_facts"] if f["tier"] == t]
            for t in ("confirmed", "intended", "provisional")}
separate = True
for combo in itertools.product(("present", "absent", "contradicted"), repeat=3):
    v = dict(zip(TIER_IDS, combo))
    put(ratings(lambda s, w, f: v[f["tier"]]))
    n = run()
    separate &= "warning" not in n.stderr
    for name in ("response_scores", "per_artifact", "summary"):
        for r in rows(name):
            if r.get("group", "").startswith("matched difference"):
                continue
            for t, col in (("confirmed", "R2"), ("intended", "R2_intended"), ("provisional", "R2_provisional")):
                separate &= close(r[col], v[t] == "present")
                separate &= close(r[col + "_contradicted"], len(TIER_IDS[t]) if v[t] == "contradicted" else 0)
            separate &= close(r["R1"], v["confirmed"] == "present") and close(r["R1_grouped"], r["R1"])
check("27 tier verdict combinations stay separate; behavior follows confirmed facts only", separate)
notes = open(os.path.join(OUT, "column_notes.txt")).read()
check("column notes mark primary, secondary and the hardware limitation",
      all(t in notes for t in ("R1: PRIMARY", "R1_grouped: SECONDARY", "NOT physical-CPU")))

# ---------------------------------------------------------------- rejection
good = ratings(lambda s, w, f: "present")
s = good[0][0]
fid = facts(s)[0]["id"]
other = next(i for t in KEY for i in behaviour(t) if i not in behaviour(s))


def rejects(name, table, **kw):
    put(table, **kw)
    n = run()
    check("rejects " + name, n.returncode != 0 and not os.path.exists(os.path.join(OUT, "summary.csv")), n.stderr)


for name, row in (
        ("pre-v0.2 ID M1", [s, "1", "r3", "M1", "present"]),
        ("pre-v0.2 ID SIM-B4", [s, "1", "r3", "SIM-B4", "present"]),
        ("unknown ID", [s, "1", "r3", "ZZ", "present"]),
        ("a computed measure as an item", [s, "1", "r3", "R1_grouped", "1"]),
        ("other artifact's ID", [s, "1", "r3", other, "present"]),
        ("unknown sample", ["S99", "1", "r3", "M1a", "present"]),
        ("invalid verdict", [s, "1", "r3", "M1a", "yes"]),
        ("capitalised verdict", [s, "1", "r3", "M1a", "Present"]),
        ("negative count", [s, "1", "r3", "R4_UNSUPPORTED", "-1"]),
        ("non-number count", [s, "1", "r3", "R3_SUPPORTED", "two"]),
        ("trial without folder", [s, "2", "r3", "M1a", "present"]),
        ("non-number trial", [s, "x", "r3", "M1a", "present"]),
        ("empty rater", [s, "1", " ", "M1a", "present"]),
        ("empty verdict", [s, "1", "r3", "M1a", ""]),
        ("extra field", [s, "1", "r3", "M1a", "present", "x"])):
    rejects(name, good + [row])
rejects("exact duplicate", good + [good[0]])
rejects("conflicting duplicate", good + [good[0][:4] + ["absent"]])
rejects("duplicate padded with spaces", good + [[f" {s}", "1", "r1 ", fid, "absent"]])
rejects("wrong header", good, header="sample,trial,rater,item_id,verdict")


# ---------------------------------------------------------------- warnings
def warns(name, table, phrase, condition=lambda r: True):
    put(table)
    n = run()
    r = row_of(s) if n.returncode == 0 else None
    check("warns: " + name, n.returncode == 0 and phrase in n.stderr and condition(r), (n.stderr, r))


drop = lambda item, who=None: [x for x in good if not (x[0] == s and x[3] == item and who in (None, x[2]))]
for tier, col in (("confirmed", "R2"), ("intended", "R2_intended"), ("provisional", "R2_provisional")):
    warns(f"missing {tier} fact blanks only {col}", drop(TIER_IDS[tier][0]), f"incomplete R2 {tier}",
          lambda r, col=col: r[col] == "" and all(
              r[c] != "" for c in ("R1", "R1_grouped", "R2", "R2_intended", "R2_provisional") if c != col))
warns("missing behaviour fact blanks R1 and R1_grouped", drop(behaviour(s)[0]), "incomplete R1",
      lambda r: r["R1"] == "" and r["R1_grouped"] == "" and close(r["R2"], 1))
put([x if not (x[0] == s and x[2] == "r2") else x[:4] + ["absent" if x[3] in behaviour(s) else x[4]]
     for x in drop(behaviour(s)[0], "r1")])
n = run()
check("one rater incomplete: R1 and R1_grouped use only the complete rater",
      close(row_of(s)["R1"], 0) and close(row_of(s)["R1_grouped"], 0) and "incomplete R1" in n.stderr, n.stderr)
warns("reply with no ratings", [x for x in good if x[0] != s], "none recorded")
warns("missing R3", drop("R3_SUPPORTED"), "R3_SUPPORTED missing")
warns("single rater", [x for x in good if not (x[0] == s and x[2] == "r2")], "1 independent rater",
      lambda r: r["rater_agreement"] == "")
warns("three raters", good + [[s, "1", "r3", fid, "present"]], "3 independent rater")
warns("partial adjudicated set", good + [[s, "1", "adjudicated", fid, "present"]], "incomplete R2 confirmed",
      lambda r: r["R2"] == "")
full = good + [[s, "1", "adjudicated", f["id"], "absent"] for f in facts(s)]
full += [[s, "1", "adjudicated", "R3_SUPPORTED", "0"], [s, "1", "adjudicated", "R4_UNSUPPORTED", "5"]]
put(full)
n = run()
check("complete adjudicated set overrides raters for both measures", close(row_of(s)["R1"], 0)
      and close(row_of(s)["R1_grouped"], 0) and close(row_of(s)["R4_unsupported"], 5) and "warning" not in n.stderr)
write_reply(s, "stage1", "not json")
put(good)
n = run()
check("ratings of an unusable reply are not scored", row_of(s)["R1"] == "" and row_of(s)["R1_grouped"] == ""
      and "not scored" in n.stderr, n.stderr)
boolean = stage1(s)
boolean.update(inputs=[{"width_bits": True}], operation_confidence=True)
write_reply(s, "stage1", boolean)
run()
check("booleans are not numbers", row_of(s)["O2_abstain"] == "True" and row_of(s)["K1_operation"] == "",
      row_of(s))

# ---------------------------------------------------------------- failures count; formatting is tolerated
os.remove(os.path.join(RUN, "ratings.csv"))
write_reply(s, "stage1", stage1(s))
and_a = next(k for k in KEY if art_of(k) == "FLEXO-AND" and KEY[k]["condition"] == "A")
usual = open(os.path.join(RUN, and_a, "trial1", "stage2.json")).read()
for t in range(2, 6):
    os.makedirs(os.path.join(RUN, and_a, f"trial{t}"))
n = run()
cell = lambda name: next(r for r in rows(name) if r["artifact_id"] == "FLEXO-AND" and r["condition"] == "A")
check("4 of 5 trials missing: primary 0.2, usable-only 1.0, usable rate 0.2",
      all(close(cell("per_artifact")[m], 0.2) for m in ("O1", "O4", "stage1_usable"))
      and all(close(cell("per_artifact_usable_only")[m], 1) for m in ("O1", "O4")), cell("per_artifact"))
with open(os.path.join(RUN, "run.json"), "w") as fh:
    json.dump({"steps": [{"sample_id": and_a, "trial": t, "stage": k, "missing_reason": "infrastructure"}
                         for t in range(2, 6) for k in (1, 2)]}, fh)
run()
check("infrastructure losses are not counted as zero", close(cell("per_artifact")["O4"], 1), cell("per_artifact"))
os.remove(os.path.join(RUN, "run.json"))
for t in range(2, 6):
    os.rmdir(os.path.join(RUN, and_a, f"trial{t}"))

obj = json.loads(usual)
for q in obj["predictions"]:
    q["case"], q["output"] = str(q["case"]), str(q["output"])
write_reply(and_a, "stage2", "Here is my answer:\n```JSON\n" + json.dumps(obj, indent=1) + "\n```\nDone.")
write_reply(and_a, "stage1", stage1(and_a, " and "))
run()
got = row_of(and_a)
check("tolerated formats score and are recorded", close(got["O1"], 1) and close(got["O4"], 1) and
      got["format_notes"] == "case_as_string json_extracted label_case_or_space output_as_string", got)
block_ = "```json\n" + usual + "\n```\n"
write_reply(and_a, "stage2", "two answers\n" + block_ + block_)
run()
check("two JSON blocks stay unusable", row_of(and_a)["stage2_status"] == "invalid_format")
write_reply(and_a, "stage1", stage1(and_a) | {"evidence": [{"location": "F0+0x1a"}, {"location": "F0+0xfffff"}]})
run()
check("offset citations are resolved against the function start", close(row_of(and_a)["E1"], 0.5), row_of(and_a))

shutil.rmtree(TMP)
print("failures:", failures)
sys.exit(1 if failures else 0)
