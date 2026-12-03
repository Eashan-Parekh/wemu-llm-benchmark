"""Score saved model replies as defined in ../evaluation_protocol.md.

Usage:  python -B score.py [responses_dir] [output_dir]
Defaults: ./responses and ./scores. Blank cells mean "not applicable or not scored", never zero.

Checklist facts have a tier. R1 and R2 count only "confirmed" facts; "intended" and "provisional"
facts get their own columns (suffix _intended, _provisional) and are never added to them.
Column meanings, including the limitation on intended facts, are written to column_notes.txt.

Behavior is reported two ways from the same verdicts:
  R1          PRIMARY.   Flat: fraction of all behavior facts marked present.
  R1_grouped  SECONDARY. Fraction present within each behavior group, then the unweighted mean of groups.
group_scores.csv lists the accuracy of every group.
"""
import csv
import glob
import json
import os
import re
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
RESP = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "responses")
OUT = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, "scores")
GATES = ("FLEXO-AND", "FLEXO-XOR", "FLEXO-MUX")
SOURCE = ("FLEXO-SHA1-ROUND", "FLEXO-AES-ROUND", "FLEXO-SIMON32", "FLEXO-ALU")
COMPLETE = GATES + ("FLEXO-ALU",)   # code shown in full in A and B
TIERS = ("confirmed", "intended", "provisional")
VERDICTS = ("present", "absent", "contradicted")
COUNTS = ("R3_SUPPORTED", "R4_UNSUPPORTED")
INTENDED_LABEL = ("Intended mechanism: supported by the emulator model and static analysis, NOT physical-CPU verification.")

load_csv = lambda p: list(csv.DictReader(open(p)))
key = {r["sample_id"]: r for r in load_csv(os.path.join(HERE, "private", "sample_key.csv"))}
answers = json.load(open(os.path.join(HERE, "private", "answer_key.json")))
cases = json.load(open(os.path.join(HERE, "private", "stage2_cases.json")))
truth = {r["vector_id"]: r for r in load_csv(os.path.join(HERE, "..", "ground_truth.csv"))}


def as_object(text):
    try:
        obj = json.loads(text)
        return obj if isinstance(obj, dict) else None
    except ValueError:
        return None


def reply(path, notes):
    """Return (status, object). Accepts the whole reply as JSON, optionally code-fenced, or else exactly
    one fenced block holding a JSON object. The second case is recorded in notes."""
    if not os.path.exists(path):
        return "missing", None
    text = open(path).read().strip()
    obj = as_object(re.sub(r"^```(?:json)?\s*|\s*```$", "", text, flags=re.I))
    if obj is None:
        blocks = re.findall(r"^```(?:json)?[ \t]*\n(.*?)\n[ \t]*```[ \t]*$", text, re.I | re.M | re.S)
        obj = as_object(blocks[0]) if len(blocks) == 1 else None
        if obj is not None:
            notes.add("json_extracted")
    return ("invalid_format", None) if obj is None else ("ok", obj)


def whole_number(x, notes, what):
    """An int, or a string of decimal digits (recorded in notes)."""
    if type(x) is str and re.fullmatch(r"\s*[0-9]+\s*", x):
        notes.add(what)
        return int(x)
    return x


def bits(entries, expected):
    """(score, abstained) for total data width."""
    if not isinstance(entries, list) or not entries:
        return 0, True
    widths = [e.get("width_bits") if isinstance(e, dict) else None for e in entries]
    if any(type(w) is not int or w <= 0 for w in widths):
        return 0, True
    return int(sum(widths) == expected), False


def probability(x):
    return float(x) if type(x) in (int, float) and 0 <= x <= 1 else None


def shown_locations(sample):
    folder = os.path.join(HERE, "inputs", sample)
    spans, labels, starts = [], set(), {}
    for line in open(os.path.join(folder, "code_hex.txt")):
        m = re.match(r"== (F\d+)\s+start 0x([0-9a-f]+)", line)
        if m:
            labels.add(m.group(1))
            starts[m.group(1)] = int(m.group(2), 16)
        m = re.match(r"0x([0-9a-f]+): (.*)", line.strip())
        if m:
            rep = re.match(r"\[byte 90 repeated (\d+) times\]", m.group(2))
            n = int(rep.group(1)) if rep else len(m.group(2).split())
            spans.append((int(m.group(1), 16), int(m.group(1), 16) + n))
    src = os.path.join(folder, "source.txt")
    n_lines = sum(bool(re.match(r"\s*\d+  ", l)) for l in open(src)) if os.path.exists(src) else 0
    return labels, spans, n_lines, starts


def citation_validity(sample, evidence):
    if not isinstance(evidence, list) or not evidence:
        return None
    labels, spans, n_lines, starts = shown_locations(sample)
    good = 0
    for e in evidence:
        loc = str(e.get("location", "")) if isinstance(e, dict) else ""
        # "F0+0x1a" is an offset into F0, not the address 0x1a.
        loc = re.sub(r"\b(F\d+)\s*\+\s*0x([0-9a-fA-F]+)",
                     lambda m: f"{m[1]} {hex(starts[m[1]] + int(m[2], 16))}" if m[1] in starts else m[0], loc)
        addrs = [int(a, 16) for a in re.findall(r"0x([0-9a-fA-F]+)", loc)]
        cited = re.findall(r"\bF\d+\b", loc)
        nums = [int(n) for a, b in re.findall(r"lines?\s*(\d+)(?:\s*-\s*(\d+))?", loc, re.I) for n in (a, b) if n]
        if nums:
            good += all(1 <= n <= n_lines for n in nums)
        elif addrs or cited:
            good += (all(any(lo <= a < hi for lo, hi in spans) for a in addrs)
                     and all(c in labels for c in cited))
    return good / len(evidence)


def norm(art, value):
    """Canonical integer for an output in the interface format, or None if malformed."""
    try:
        if art in GATES or art == "FLEXO-ALU":
            limit = 2 if art in GATES else 64
            return value if type(value) is int and 0 <= value < limit else None
        if art == "FLEXO-SHA1-ROUND":
            assert len(value) == 5 and all(re.fullmatch(r"0x[0-9a-fA-F]{8}", w) for w in value)
            return int("".join(w[2:] for w in value), 16)
        n = answers["artifacts"][art]["output_bits"] // 4
        assert re.fullmatch(rf"[0-9a-fA-F]{{{n}}}", value)
        return int(value, 16)
    except (AssertionError, TypeError):
        return None


def expected(art, vid):
    e = json.loads(truth[vid]["expected_outputs"])
    if art == "FLEXO-ALU":
        return e["out6"]
    return norm(art, e.get("out", e.get("state", e.get("output"))))


mean = lambda xs: (sum(xs) / len(xs)) if (xs := [x for x in xs if x not in (None, "")]) else ""

FACTS = [f for a in answers["artifacts"].values() for f in a["behavior_facts"]] + answers["mechanism_facts"]
assert all(f["tier"] in TIERS for f in FACTS), "answer key has an unknown tier"
assert len({f["id"] for f in FACTS}) == len(FACTS), "answer key has a duplicate fact ID"
for a in answers["artifacts"].values():
    assert all(f.get("group") and f["tier"] == "confirmed" for f in a["behavior_facts"]), \
        "every behavior fact needs a group and must be confirmed"


def behaviour_groups(artifact):
    groups = defaultdict(list)
    for f in answers["artifacts"][artifact]["behavior_facts"]:
        groups[f["group"]].append(f["id"])
    return groups


def column(base, tier):
    return base if tier == "confirmed" else f"{base}_{tier}"


# R1/R2 columns exist only for tiers that have facts of that kind.
RATED = [(base, tier) for base, facts in
         (("R1", [f for a in answers["artifacts"].values() for f in a["behavior_facts"]]),
          ("R2", answers["mechanism_facts"]))
         for tier in TIERS if any(f["tier"] == tier for f in facts)]


def load_ratings(path):
    """Read ratings.csv, rejecting anything that would otherwise be silently ignored."""
    ratings = defaultdict(lambda: defaultdict(dict))
    run_dir = os.path.dirname(path)
    for n, r in enumerate(load_csv(path), start=2):
        where = f"{path}, line {n}"
        fields = ("sample_id", "trial", "rater", "item_id", "verdict")
        if any(not (r.get(f) or "").strip() for f in fields) or None in r:
            sys.exit(f"{where}: every row needs exactly these non-empty fields: {', '.join(fields)}")
        sample, trial, rater, item, verdict = (r[f].strip() for f in fields)
        if sample not in key:
            sys.exit(f"{where}: unknown sample_id {sample!r}")
        if not re.fullmatch(r"[1-9][0-9]*", trial):
            sys.exit(f"{where}: trial must be a positive whole number, got {trial!r}")
        if not os.path.isdir(os.path.join(run_dir, sample, f"trial{trial}")):
            sys.exit(f"{where}: there is no response folder for {sample} trial {trial}")
        art = key[sample]["artifact_id"]
        valid = {f["id"] for f in answers["artifacts"][art]["behavior_facts"] + answers["mechanism_facts"]}
        if item in COUNTS:
            if not re.fullmatch(r"[0-9]+", verdict):
                sys.exit(f"{where}: {item} needs a whole-number count, got {verdict!r}")
        elif item not in valid:
            sys.exit(f"{where}: {item!r} is not a checklist ID for {sample} in answer key "
                     f"version {answers['version']}")
        elif verdict not in VERDICTS:
            sys.exit(f"{where}: verdict must be one of {VERDICTS}, got {verdict!r}")
        seen = ratings[(sample, int(trial))][rater]
        if item in seen:
            sys.exit(f"{where}: duplicate rating for {item}")
        seen[item] = verdict
    return ratings


def warn(message):
    print("warning: " + message, file=sys.stderr)

RATED_SCORES = [column(b, t) for b, t in RATED] + ["R1_grouped"]


def infrastructure_steps(run):
    """(sample, trial, stage) lost to equipment or service faults, as recorded in the exported run.json."""
    path = os.path.join(run, "run.json")
    steps = json.load(open(path)).get("steps", []) if os.path.exists(path) else []
    return {(s["sample_id"], s["trial"], s["stage"]) for s in steps
            if s.get("missing_reason") == "infrastructure"}


def all_attempted(row, rated_run, lost):
    """The same trial with every model failure counted as 0. Infrastructure losses stay blank."""
    out = dict(row)
    key_ = (row["sample_id"], row["trial"])
    if row["stage1_status"] != "ok" and (*key_, 1) not in lost:
        out.update(O1=0, O2=0, O3=0)
        if rated_run:
            out.update({c: 0 for c in RATED_SCORES})
    if row["stage2_status"] != "ok" and (*key_, 2) not in lost:
        primary = [c for c in cases[row["sample_id"]] if c["set"] == "primary"]
        out.update(O4=0, O4b=0, O4_coverage=0, O4_all_correct=0)
        if any(truth[c["vector_id"]]["confidence"] == "high" for c in primary):
            out["O4_high_only"] = 0
    return out


responses, attempted, predictions, group_rows = [], [], [], []
for run in sorted(glob.glob(os.path.join(RESP, "*"))):
    if not os.path.isdir(run):
        continue
    rpath = os.path.join(run, "ratings.csv")
    rated_run = os.path.exists(rpath)
    ratings = load_ratings(rpath) if rated_run else {}
    lost = infrastructure_steps(run)
    present = {os.path.basename(os.path.dirname(d)) for d in glob.glob(os.path.join(run, "S*", "trial*"))}
    if set(key) - present:
        warn(f"{os.path.basename(run)}: no trial at all for {', '.join(sorted(set(key) - present))}")
    if not rated_run:
        warn(f"{os.path.basename(run)}: no ratings.csv; all human-rated measures are blank")
    for trial_dir in sorted(glob.glob(os.path.join(run, "S*", "trial*"))):
        sample = os.path.basename(os.path.dirname(trial_dir))
        trial = int(os.path.basename(trial_dir)[5:])
        art, cond = key[sample]["artifact_id"], key[sample]["condition"]
        a = answers["artifacts"][art]
        row = dict(run=os.path.basename(run), sample_id=sample, artifact_id=art, condition=cond, trial=trial)
        notes = set()
        s1, o = reply(os.path.join(trial_dir, "stage1.json"), notes)
        s2, p = reply(os.path.join(trial_dir, "stage2.json"), notes)
        if s1 == "ok" and o.get("sample_id") != sample:
            s1, o = "wrong_sample_id", None
        if s2 == "ok" and (p.get("sample_id") != sample or not isinstance(p.get("predictions"), list)):
            s2, p = "invalid_format", None
        row.update(stage1_status=s1, stage2_status=s2)
        for stage, status in ((1, s1), (2, s2)):
            row[f"stage{stage}_usable"] = "" if (sample, trial, stage) in lost else int(status == "ok")
        for col in ("O1", "O1_abstain", "O2", "O2_abstain", "O3", "O3_abstain", "E1", "K1_operation",
                    *[column(b, t) + x for b, t in RATED for x in ("", "_contradicted")],
                    "R1_grouped", "R3_supported", "R4_unsupported",
                    *[column("rater_agreement", t) for t in TIERS]):
            row[col] = ""
        if o is not None:
            label = o.get("operation_label")
            if isinstance(label, str) and label != label.strip().upper():
                label = label.strip().upper()
                notes.add("label_case_or_space")
            abstain = label in (None, "", "CANNOT_DETERMINE")
            row["O1"] = 1 if label == a["label"] else 0.5 if label in a["near_miss"] else 0
            row["O1_abstain"] = int(abstain)
            row["O2"], row["O2_abstain"] = bits(o.get("inputs"), a["input_bits"])
            row["O3"], row["O3_abstain"] = bits(o.get("outputs"), a["output_bits"])
            ev = citation_validity(sample, o.get("evidence"))
            row["E1"] = "" if ev is None else ev
            c = probability(o.get("operation_confidence"))
            if c is not None and not abstain:
                row["K1_operation"] = (c - int(label == a["label"])) ** 2

        # Human ratings: adjudicated verdicts if present, otherwise the mean over raters.
        by_rater = ratings.get((sample, trial), {})
        who = f"{row['run']} {sample} trial {trial}"
        if o is None and by_rater:
            warn(f"{who}: Stage 1 reply is {s1}; its ratings are not scored")
            by_rater = {}
        elif o is not None and rated_run:
            independent = [k for k in by_rater if k != "adjudicated"]
            if not by_rater:
                warn(f"{who}: incomplete ratings, none recorded")
            elif len(independent) != 2:
                warn(f"{who}: incomplete or unexpected rater set, {len(independent)} independent rater(s) "
                     "instead of 2; rater agreement is blank")
        used = [by_rater["adjudicated"]] if "adjudicated" in by_rater else list(by_rater.values())
        tier_ids = {}
        for base, facts in (("R1", a["behavior_facts"]), ("R2", answers["mechanism_facts"])):
            for tier in TIERS:
                ids = [f["id"] for f in facts if f["tier"] == tier]
                if not ids:
                    continue
                tier_ids.setdefault(tier, []).extend(ids)
                complete = [u for u in used if all(i in u for i in ids)]
                if by_rater and len(complete) < len(used):
                    warn(f"{who}: incomplete {base} {tier} ratings from {len(used) - len(complete)} "
                         "rater(s); those are not scored")
                if complete:
                    row[column(base, tier)] = mean([sum(u[i] == "present" for i in ids) / len(ids) for u in complete])
                    row[column(base, tier) + "_contradicted"] = mean(
                        [sum(u[i] == "contradicted" for i in ids) for u in complete])
        # Secondary behavior measure: same verdicts and same completeness rule as R1.
        behaviour_ids = [f["id"] for f in a["behavior_facts"]]
        complete = [u for u in used if all(i in u for i in behaviour_ids)]
        if complete:
            accuracy = {name: mean([sum(u[i] == "present" for i in ids) / len(ids) for u in complete])
                        for name, ids in behaviour_groups(art).items()}
            row["R1_grouped"] = mean(list(accuracy.values()))
            group_rows += [dict(run=row["run"], sample_id=sample, artifact_id=art, condition=cond, trial=trial,
                                group=name, facts=len(behaviour_groups(art)[name]), accuracy=value)
                           for name, value in accuracy.items()]
        for col, item in (("R3_supported", "R3_SUPPORTED"), ("R4_unsupported", "R4_UNSUPPORTED")):
            row[col] = mean([float(u[item]) for u in used if item in u])
            if by_rater and any(item not in u for u in used):
                warn(f"{who}: incomplete ratings, {item} missing")
        raters = [v for k, v in by_rater.items() if k != "adjudicated"]
        if len(raters) == 2:
            for tier, ids in tier_ids.items():
                shared = [i for i in ids if i in raters[0] and i in raters[1]]
                row[column("rater_agreement", tier)] = mean([int(raters[0][i] == raters[1][i]) for i in shared])

        # Stage 2. A missing or unusable reply is not scored; a null prediction is an abstention.
        got = {}
        if p is not None:
            got = {whole_number(q.get("case"), notes, "case_as_string"): q
                   for q in p["predictions"] if isinstance(q, dict)}
        mine = []
        for c in cases[sample]:
            if p is None:
                break
            q = got.get(c["case"], {})
            raw = q.get("output")
            want = expected(art, c["vector_id"])
            if art in GATES or art == "FLEXO-ALU":
                raw = whole_number(raw, notes, "output_as_string")
            value = None if raw is None else norm(art, raw)
            assert truth[c["vector_id"]]["emulator_match"] == "yes"
            status = "abstained" if raw is None else "malformed" if value is None else "answered"
            width = a["output_bits"]
            conf = probability(q.get("confidence"))
            mine.append(dict(run=row["run"], sample_id=sample, artifact_id=art, condition=cond, trial=trial,
                             case=c["case"], vector_id=c["vector_id"], set=c["set"],
                             truth_confidence=truth[c["vector_id"]]["confidence"], status=status,
                             exact=int(value == want),
                             bit_accuracy="" if value is None else 1 - bin(value ^ want).count("1") / width,
                             brier="" if conf is None or value is None else (conf - int(value == want)) ** 2))
        predictions += mine
        prim = [m for m in mine if m["set"] == "primary"]
        sub = lambda f: [m for m in prim if f(m)]
        row.update(
            O4=mean([m["exact"] for m in prim]),
            O4_high_only=mean([m["exact"] for m in sub(lambda m: m["truth_confidence"] == "high")]),
            O4_selective=mean([m["exact"] for m in sub(lambda m: m["status"] == "answered")]),
            O4_coverage=mean([int(m["status"] == "answered") for m in prim]),
            O4_all_correct=int(all(m["exact"] for m in prim)) if prim else "",
            O4b=mean([m["bit_accuracy"] for m in prim]),
            O4_secondary=mean([m["exact"] for m in mine if m["set"] == "secondary"]),
            K1_prediction=mean([m["brier"] for m in prim]))
        row["format_notes"] = " ".join(sorted(notes))
        responses.append(row)
        attempted.append(all_attempted(row, rated_run, lost))

if not responses:
    sys.exit(f"No responses found under {RESP}")

MEASURES = [k for k in responses[0] if k not in
            ("run", "sample_id", "artifact_id", "condition", "trial", "stage1_status", "stage2_status",
             "format_notes")]
all_arts = list(answers["artifacts"])


def block(summary, cells, run, group, cond, arts):
    have = [a for a in arts if (run, cond, a) in cells]
    if not have:
        return
    rows = [cells[(run, cond, a)] for a in have]
    summary.append(dict(run=run, group=group, condition=cond, artifacts=len(have), expected_artifacts=len(arts),
                        **{m: mean([r[m] for r in rows]) for m in MEASURES}))


def aggregate(rows):
    """1) average trials within a sample, 2) average artifacts with equal weight."""
    per_sample = defaultdict(list)
    for r in rows:
        per_sample[(r["run"], r["condition"], r["artifact_id"])].append(r)
    cells = {k: {m: mean([r[m] for r in v]) for m in MEASURES} for k, v in per_sample.items()}
    summary = []
    for run in sorted({r["run"] for r in responses}):
        for cond in "AB":
            block(summary, cells, run, "all seven", cond, all_arts)
            block(summary, cells, run, "gates cluster", cond, GATES)
            block(summary, cells, run, "complete code", cond, COMPLETE)
        for cond in "ABC":
            block(summary, cells, run, "four with source", cond, SOURCE)
        for hi, lo, arts in (("B", "A", all_arts), ("C", "A", SOURCE), ("C", "B", SOURCE)):
            matched = [a for a in arts if (run, hi, a) in cells and (run, lo, a) in cells]
            if matched:
                diff = {m: mean([cells[(run, hi, a)][m] - cells[(run, lo, a)][m] for a in matched
                                 if cells[(run, hi, a)][m] != "" and cells[(run, lo, a)][m] != ""]) for m in MEASURES}
                summary.append(dict(run=run, group="matched difference", condition=f"{hi}-{lo}",
                                    artifacts=len(matched), expected_artifacts=len(arts), **diff))
        matched = [a for a in COMPLETE if (run, "A", a) in cells and (run, "B", a) in cells]
        if matched:      # primary comparison (protocol 9.1)
            diff = {m: mean([cells[(run, "B", a)][m] - cells[(run, "A", a)][m] for a in matched
                             if cells[(run, "B", a)][m] != "" and cells[(run, "A", a)][m] != ""]) for m in MEASURES}
            summary.append(dict(run=run, group="matched difference, complete code", condition="B-A",
                                artifacts=len(matched), expected_artifacts=len(COMPLETE), **diff))
    per_artifact = [dict(run=k[0], condition=k[1], artifact_id=k[2], trials=len(per_sample[k]), **v)
                    for k, v in sorted(cells.items())]
    return summary, per_artifact


summary, per_artifact = aggregate(attempted)            # PRIMARY
usable_summary, usable_per_artifact = aggregate(responses)
for r in usable_per_artifact:
    for stage in (1, 2):
        if r[f"stage{stage}_usable"] == 0:
            warn(f"{r['run']} {r['artifact_id']} {r['condition']}: no usable Stage {stage} reply")

os.makedirs(OUT, exist_ok=True)
for name, rows in (("response_scores", responses), ("prediction_scores", predictions),
                   ("per_artifact", per_artifact), ("summary", summary), ("group_scores", group_rows),
                   ("per_artifact_usable_only", usable_per_artifact), ("summary_usable_only", usable_summary)):
    if rows:
        with open(os.path.join(OUT, name + ".csv"), "w", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
with open(os.path.join(OUT, "column_notes.txt"), "w") as fh:
    fh.write(f"Answer key version {answers['version']}.\n"
             "summary, per_artifact: PRIMARY, every attempted trial; model failures count as 0.\n"
             "*_usable_only, response_scores: usable replies only; read with stage1_usable, stage2_usable.\n"
             "R1, R2: confirmed facts only (repository-level support, not hardware verification).\n"
             "R1: PRIMARY behavior measure, flat fraction of facts present.\n"
             "R1_grouped: SECONDARY analysis, mean of per-group accuracies; each fact in a group with more "
             "facts counts for less. Report beside R1, never instead of it.\n"
             f"R2_intended*, rater_agreement_intended: {INTENDED_LABEL}\n"
             "R2_provisional*, rater_agreement_provisional: PROVISIONAL, evidence incomplete.\n"
             "Never add or average scores across these tiers.\n")
print("R2_intended is an " + INTENDED_LABEL[0].lower() + INTENDED_LABEL[1:])
bad = sum(r["stage1_status"] != "ok" or r["stage2_status"] != "ok" for r in responses)
print(f"scored {len(responses)} trials ({bad} with a missing or unusable reply); results in {OUT}")
