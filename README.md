# LLM understanding of microarchitectural weird machines

A student research project: a benchmark of how well large language models can interpret
microarchitectural weird-machine binaries, and how that changes with what they are shown (bytes only,
bytes plus disassembly, or bytes plus redacted source).

**Status (2026-12-02): the benchmark is drafted; no model has been evaluated and there are no results.**
It still needs independent human review. Much of the material was drafted with an AI assistant.

Built on the public [WeMu](https://github.com/driesvanspauwen/wemu) repository (MIT license, see
`LICENSE`), at commit `7f432d4`. Its authors are not involved in this benchmark.

Stage 2 of the protocol sends primary cases only, and model failures count as zero in the main score
tables (protocol v0.5).

## Read this first

- **Confidential. Keep this repository private.** It contains the answer key. Never give any of it to a model under test;
  only the rendered prompts (`prompt_stage1.md`, `prompt_stage2.md`) are meant to be sent. Do not post
  it publicly.
- **If you will do the independent grouping review, do that before opening anything else.** The protocol,
  answer key, scorer, scorer tests and checklist review reveal the earlier choices that the reviewer is
  not meant to see. Start at `dataset/evaluation/private/grouping_review_packet/reviewer_instructions.md`
  and follow its limits on what to read. If someone else will review, send them only that folder and the
  repository files its `evidence_index.md` cites.

## Research questions

How accurately can large language models understand and reason about microarchitectural weird-machine
artifacts, and how does performance change with the representation provided?

| Condition | Model receives |
|---|---|
| A | Machine-code bytes in hexadecimal, split into functions, with imported routine names |
| B | A plus disassembly |
| C | A plus source with comments removed and identifiers renamed |

Replies are assessed on operation, input and output widths, output prediction, evidence citations,
stated confidence, behavior facts and mechanism facts. There is no single combined score. Definitions are
in the protocol.

## Dataset in brief

- 25 ELF records (17 Flexo, 8 GITM), of which 18 are unique binaries. These are not 25 confirmed
  independent weird machines.
- The evaluation uses 7 Flexo artifacts: AND, XOR, MUX, SHA-1 round, AES round, Simon32 and an ALU.
  The three gates are separate functions in byte-identical files, so the 7 artifacts are 5 distinct
  binaries.
- 18 samples (artifact by condition). The gates have no source, so they have no condition C.

## Structure

| Path | Contents |
|---|---|
| `dataset/evaluation_protocol.md` | Protocol v0.5 (draft for review) |
| `dataset/llm_evaluation_prompt.md` | Prompt wording |
| `dataset/ground_truth.csv` | 98 test vectors with provenance and confidence |
| `dataset/verification/` | How the vectors were made and checked; gate binary investigation |
| `dataset/evaluation/inputs/` | Rendered prompts and materials for samples S01 to S18 |
| `dataset/evaluation/private/` | Answer key, sample key, prediction cases, renaming maps, checklist review |
| `dataset/evaluation/private/grouping_review_packet/` | Independent review packet, not yet filled in |
| `dataset/evaluation/prepare_inputs.py` | Builds the inputs |
| `dataset/evaluation/score.py` | Scoring code |
| `dataset/evaluation/run_eval.py`, `runs/README.md` | Reply collection runner and its guide; no runs yet |
| `dataset/evaluation/tests/` | Synthetic tests for the scorer and runner |
| `dataset/artifacts/`, `representations/`, catalogs | Binaries, disassembly, source and metadata |
| `src/`, `requirements.txt`, `LICENSE`, `WEMU_UPSTREAM_README.md` | The public WeMu repository code |

`src/` and `LICENSE` come from <https://github.com/driesvanspauwen/wemu> at commit `7f432d4`; its README
is renamed here. Binaries and disassembly appear both under `src/` (paths cited as evidence) and under
`dataset/` (the organized dataset).

## Running the checks

Run from this folder. Python 3.8 or later is enough for the two test suites (tested with 3.13). The
runner tests open a temporary server on this machine and query no model.

```bash
python3 -B dataset/evaluation/tests/test_score.py
```

```bash
python3 -B dataset/evaluation/tests/test_run_eval.py
```

Python 3.15 prints some `ResourceWarning` messages during the runner tests; they are not failures.

Rebuilding inputs also needs `capstone`, `pyelftools` and a C compiler (`gcc`). It **overwrites**
`inputs/` and generated files in `private/`, so use a copy:

```bash
python3 -B dataset/evaluation/prepare_inputs.py
```

To repeat the emulator verification, follow `dataset/verification/README.md` (needs Unicorn; replace
`.venv/bin/python` with your interpreter).

## Completed work

1. Collected and cataloged the artifacts and their representations.
2. Built 98 ground-truth vectors (20 high confidence, 78 medium). All 98 matched the emulator with
   recorded error flags zero. Published checks cover NIST SHA-1 steps and one FIPS 197 AES round.
3. Showed that the identical AND, XOR and MUX files hold one program whose gates are selected by entry
   address.
4. Drafted the prompts, leakage controls and protocol (v0.1 to v0.5), and built the 18 inputs; v0.5 followed an AI-assisted readiness audit.
5. Wrote the answer key with confirmed, intended and provisional fact tiers, and a scorer with a primary
   flat behavior score and a secondary group-weighted one.
6. Prepared the independent grouping review packet.
7. Built a runner that collects replies without overwriting them, with local Ollama and manual modes.

## Limitations

- **No physical-CPU verification.** Behavior was checked only in the WeMu emulator (Unicorn 2.1.4,
  although `requirements.txt` pins 2.1.2).
- **No independent human review.** The answer key, groupings, protocol and review packet were drafted
  with an AI assistant, and the earlier reviews of them were AI reviews.
- **Mechanism claims are tiered.** Speculative-execution facts are intended mechanisms supported by the
  emulator model and static analysis. Others remain provisional. The Flexo paper was not consulted for
  them.
- **Limited coverage.** The ALU has 67 of 16,384 input combinations; the cipher artifacts have 4 to 7
  vectors each. Simon32 has no retrieved published vector.
- **Heavy truncation** of the cipher binaries in conditions A and B (1.9% to 19.9% of code shown).
- **Source-to-binary correspondence is unproven**, and the cipher and ALU references are not independent
  of the artifact source.
- It is unconfirmed how much of the SHA-1 round the weird circuit computes.
- All evaluation artifacts come from one framework (Flexo). Results will be descriptive.
- Public code and papers may be in model training data.
- The runner has never been used with a real model.

The protocol (section 11) has the full list.

## Outstanding decisions

| Decision | Notes |
|---|---|
| Independent review of the checklists and groupings | Required before the first trial; sign-off form in `private/review_signoff.md` |
| Primary outcomes and comparison | Proposed in protocol section 9.1 |
| Dropping secondary Stage 2 cases | No published SHA-1 or AES vector is now used to score models |
| Mechanism fact M2b as provisional | Moved during AI revision; needs confirmation |
| SHA-1 rating rule wording | Slightly broader than first requested; needs confirmation |
| Checking M2b and M6 in all artifacts | Needed before either could be promoted |
| Standing of the group-weighted score | Secondary now; consider whether to call it exploratory |
| Reporting the gate cluster | The three gates are not independent observations |
| Models, trial count (5 proposed), temperature | Check each model can take the largest prompt |
| Two raters | Give them reply files only, not run metadata |
| Truncation rule, or a separate tool-assisted track | |
| Rating rules where a fact quotes a number | Say whether raters require it |
| Temperature and seed for automated runs | Neither is fixed yet |
| Stage 2 after a truncated Stage 1 | The runner still sends it |
| Refusals in automated runs | The runner stores them as collected; they need marking before scoring |
| Pilot run | One small and one large sample; exclude from results |
| Protocol update for the runner | The protocol does not yet mention `run_eval.py` or `runs/` |

## Not included in this repository

Virtual environment, Git history, backup copies of earlier revisions, an older duplicate dataset folder
and ZIP, caches and system files, the Dockerfile and ignore files. `dataset/README.md` is included as it
is, although the file names in its contents list are blank. The protocol mentions a `backups/` folder
that is left out; ask if you need that history.
