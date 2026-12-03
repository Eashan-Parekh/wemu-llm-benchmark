# Evaluation runs

`../run_eval.py` collects model replies into this folder. It does not score or edit them.
The rules it follows are in `../../evaluation_protocol.md`; that file wins if the two disagree.

**Never show this folder to a model under test.** Raters should receive reply files only, because
`run.json` and the metadata name the model.

All commands are run from the repository root.

## Layout

```
runs/
  raw_responses/<run_id>/<sample>/trial<N>/stage<K>.txt            reply text, as received
  raw_responses/<run_id>/<sample>/trial<N>/stage<K>.provider.json  full API response (API runs)
  metadata/<run_id>/run.json                                       run settings, order, prompt hashes
  metadata/<run_id>/<sample>_trial<N>_stage<K>.json                one record per reply
  logs/<run_id>.jsonl                                              append-only event log
  pilot_exports/<run_id>/                                          scorer layout for pilot runs
```

Study runs are exported to `../responses/<run_id>/`, the layout `score.py` reads. Pilot runs cannot be
exported there.

## Metadata fields (schema version 1)

| Field | Meaning |
|---|---|
| `run_id`, `purpose` | opaque run name; `pilot` or `study` |
| `provider` | model provider, e.g. `ollama` |
| `model`, `model_version` | identifier and exact version (Ollama: model digest) |
| `condition` | `A`, `B` or `C`, taken from the sample key, never added to the prompt |
| `sample_id`, `trial`, `stage` | `S01`–`S18`, trial from 1, stage 1 or 2 |
| `status` | `collected`, `truncated`, `context_overflow`, `refusal` or `missing` |
| `timestamp` | UTC time the reply was stored; API runs also have `request_started_at` |
| `collection_method` | `api` or `manual` |
| `conversation_id` | one per sample and trial; manual runs: the operator's reference |
| `prompt_file`, `prompt_sha256` | what was sent |
| `previous_response_sha256` | Stage 2: the Stage 1 reply it continues |
| `response_file`, `response_sha256`, `response_bytes` | the stored reply (null if none) |
| `provider_response_file`, `provider_response_sha256` | API runs |
| API only | `request_sha256`, `finish_reason`, `prompt_tokens`, `output_tokens`, `attempts` |
| manual or missing | `flags`, `note`, `missing_reason` |

`run.json` also records the interface, settings (temperature, output limit, context limit, reasoning),
the model's chat template and parameters (Ollama), trials, shuffle seed, run order, both prompt hashes
per sample and the runner's own hash. The runner sends no system prompt and no tools.

Only `collected` replies are exported. The scorer counts the others as model failures, except steps marked
missing with reason `infrastructure`.

## Immutability

Files are created atomically, made read-only, and never replaced by the runner. Their hashes are kept
in the metadata and the log, and `verify` compares them. This catches accidents. It does **not** stop
someone with write access, who could also rewrite the log. For stronger evidence, copy the log (or the
whole folder) somewhere you cannot edit after each session.

There is no command to delete or redo a reply. Re-asking because an answer is poor is not allowed.

## Pilot: one sample

Use a pilot to check formatting and plumbing. Its replies are excluded from results.

### Local model through Ollama (free, nothing leaves the machine)

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py init --purpose pilot --provider ollama --model llama3.2:3b --samples S15 --trials 1 --context-limit 16384 --max-output-tokens 4096 --run-id pilot1
```

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py run --run pilot1
```

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py verify --run pilot1
```

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py export --run pilot1
```

```bash
.venv/bin/python -B dataset/evaluation/score.py dataset/evaluation/runs/pilot_exports dataset/evaluation/runs/pilot_scores
```

`S15` is the smallest prompt (4,985 characters). Without `ratings.csv` only automatic measures are
filled in. A pilot should also try a large sample (`S04`, 179,068 characters) before any study run.

### Any other model, by hand

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py init --purpose pilot --provider PROVIDER --model MODEL --model-version "EXACT VERSION" --interface "WHERE YOU TYPE" --samples S15 --trials 1 --confirm-isolation --run-id pilot2
```

Then repeat for each stage:

1. `run_eval.py next --run pilot2` shows which file to send and a command to copy it.
2. Stage 1: open a new conversation. Stage 2: stay in the same one.
3. Save the reply, unedited, to a file (use the interface's "copy" button, then `pbpaste > reply.txt`).
4. Record it:

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py submit --run pilot2 --sample S15 --trial 1 --stage 1 --conversation-ref "chat link or label" --response-file reply.txt
```

Use `--outcome refusal` or `--outcome truncated` where it applies. If there is no reply at all:

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py mark-missing --run pilot2 --sample S15 --trial 1 --stage 1 --reason input_too_long --note "what happened"
```

## Full experiment

Settle the open decisions in protocol section 12 first. Make one run per model:

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py init --purpose study --provider ollama --model MODEL --trials 5 --context-limit CONTEXT --max-output-tokens OUTPUT
```

This fixes a random order of 90 trials (18 samples × 5) and prints the run ID. Then:

```bash
.venv/bin/python -B dataset/evaluation/run_eval.py run --run RUN_ID
```

`run` can be stopped and started again; finished steps are not repeated. `--limit N` does N trials.
Then `verify`, `export`, and:

```bash
.venv/bin/python -B dataset/evaluation/score.py
```

Put `ratings.csv` in `../responses/<run_id>/` before the final scoring. `score.py` overwrites
`../scores/`.

A manual study uses the same `init` (with the manual options) and 180 `submit` steps per model.

## When something goes wrong

| Situation | What to do |
|---|---|
| Server not responding | The runner retries three times, records nothing, and stops. Fix it and `run` again |
| Request rejected (for example input too long) | The runner stops. If the model really cannot take the prompt, `mark-missing`; do not shorten it. A wrong setting needs a new run |
| "prompt changed" | Restore the original input file. Never rebuild inputs mid-study |
| "model changed" | The installed model differs from the recorded version. Start a new run |
| "unrecorded file left by an interrupted run" | Move that file to `logs/` by hand, note why, then continue |

## Tests

```bash
.venv/bin/python -B dataset/evaluation/tests/test_run_eval.py
```
