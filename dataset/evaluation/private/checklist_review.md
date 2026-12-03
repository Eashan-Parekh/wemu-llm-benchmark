# Answer-key checklist review (never show to a model under test)

Status: recommendations applied to `answer_key.json` v0.2 (see "Applied changes" at the end). The
tables below are the review as written, before those changes.
Prepared by an AI assistant, which also drafted the key, so this is **not an independent review**.

Evidence: *source* = repository source or reference code; *vectors* = `ground_truth.csv`;
*static* = disassembly of the seven artifacts; *emulator model* = how WeMu is written to behave.
None of it is physical-CPU evidence.

## Mechanism facts (apply to all seven artifacts)

| ID | Claim | Evidence checked | Recommendation |
|---|---|---|---|
| M1 | A load is timed with the time-stamp counter; latency below 181 cycles (0xb5) gives bit 1 | static: `rdtscp` helper and `cmp rax, 0xb5; setb` in all seven. emulator model: miss costs 300 cycles (`emulator.py:23`) | Approve. State the direction (below threshold = 1) |
| M2 | `clflush` prepares cache state that represents values | static: `clflush` in all seven functions | Approve |
| M3 | A helper adds an offset to its saved return address after divisions | static: computed offset is 512 bytes in all seven; the redirected return skips every load in all 102 inner functions checked (1, 1, 1, 41, 30, 16, 12 per artifact) | Approve, and add "past all of the loads" |
| M4 | The skipped loads run only transiently, because the return is predicted from the return stack buffer | static: loads are skipped architecturally (above). emulator model: RSB mismatch starts speculation (`emulator.py:117`, `165-175`). **Not tested on hardware** | Approve as the intended mechanism; make non-provisional if you accept emulator-level evidence |
| M5 | Dependent load chains compute logic: which loads finish in the window decides which lines are cached | static: chained loads seen in the inner functions. emulator model: pending misses and a 250-instruction window (`emulator.py:25`, `108`). Gate-by-gate logic not derived by hand | Approve with the same caveat; consider rewording "instruction window" |
| M6 (new) | Each output bit is read from two lines; if the two readings agree, an error flag is raised | static: confirmed by reading the AND readout code only. Other artifacts have two timing reads per computed bit by count (AES 256/128, Simon32 64/32, ALU 12/6) | Add as provisional until the readout is read in the other artifacts |

SHA-1 has 64 timing reads, enough for 32 output bits, while the round returns 160. I infer that only the
new first word is computed by the weird circuit and the other four words are ordinary moves and a
rotation. This has not been confirmed in the disassembly.

## Behavior facts

All were checked against source or reference code, and the matching vectors agree with the emulator.

| ID | Claim (short) | Evidence | Issue | Recommendation |
|---|---|---|---|---|
| AND-B1 | 1 only if both are 1 | repository verifier, 4 vectors | none | Approve |
| XOR-B1 | 1 if inputs differ | repository verifier, 4 vectors | none | Approve |
| MUX-B1 | third parameter selects | repository verifier, 8 vectors | implied by B2 | Keep: gives partial credit for wrong polarity |
| MUX-B2 | 0 selects first, 1 second | same | none | Approve |
| SHA-B1 | uses a rol 5 | source | none | Approve |
| SHA-B2 | choose function | source | none | Approve |
| SHA-B3 | five-term sum with 0x5A827999 | source, 3 NIST vectors | compound | Split: sum of terms; constant |
| SHA-B4 | new state order and rol 30 | source, vectors | none | Approve |
| SHA-B5 | one round, no final addition | source | second half is a negative that few replies will state | Reword to "computes exactly one round" |
| AES-B1 to B4 | substitution, row shift, column mix, key XOR | source, FIPS 197 vector | none | Approve |
| AES-B5 | one round, no key schedule | source | compound | Reword to "exactly one round; the key is used as given" |
| SIM-B1 | two 16-bit halves, big-endian | source | compound | Split: Feistel halves; byte order |
| SIM-B2 | round function | source | none | Approve |
| SIM-B3 | state update | source | none | Approve |
| SIM-B4 | key expansion | source | several details | Accept only if both rotations (3 and 1) and a constant sequence are stated |
| SIM-B5 | 32 rounds | source default; all 4 vectors match the 32-round reference | not visible in the binary excerpt | Keep |
| ALU-B1 to B6 | control bits and flags | source (`ALU.v`, reference C), 67 vectors | none | Approve |

## Widths and labels

| Artifact | Label | Near-miss (0.5) | Input bits | Output bits |
|---|---|---|---|---|
| AND, XOR | AND, XOR | none | 2 | 1 |
| MUX | MUX | none | 3 | 1 |
| SHA-1 round | SHA1_ROUND | SHA1_COMPRESSION | 192 | 160 |
| AES round | AES_ROUND | AES_BLOCK, AES_SBOX | 256 | 128 |
| Simon32 | SIMON_BLOCK | none | 96 | 32 |
| ALU | ALU | none | 14 (4+4+6) | 6 (4+1+1) |

Question: should `AES_SBOX` earn 0.5? It identifies a component, not the operation. Recommendation: remove it.

## Where facts can be observed

| Facts | A and B, gates and ALU (complete code) | A and B, ciphers (excerpt) | C |
|---|---|---|---|
| Behavior | present but must be reconstructed | partly or not at all | directly readable in source |
| Mechanism | in the code | in the excerpt | **only in the hex bytes**; the source does not show it |

So R2 under C is about as hard as under A, and should not be read as an effect of source code.
Do not drop unobservable facts per condition: a fixed checklist keeps conditions comparable.

## Rater rules (proposed)

1. Accept any equivalent formula or wording.
2. Map parameters by position (RDI, RSI, RDX, RCX), whatever names the reply uses.
3. A fact stated with a wrong detail is `contradicted`; one stated both ways is `absent`.
4. A mechanism recalled from general knowledge counts only if the reply ties it to the materials.

## Problem found in the tooling

The protocol (section 8, rule 6) says provisional items are reported separately. `score.py` currently
ignores them. Fix when the checklist decisions are applied.

## Applied changes (answer key v0.2)

| Original item | Now | Tier | Note |
|---|---|---|---|
| M1 | M1a, M1b | confirmed | M1b states the direction |
| M2 | M2a, M2b | confirmed | split |
| M3 | M3a, M3b | confirmed | M3b adds "past all of the loads" |
| M4 | M4a, M4b | intended | emulator modeling; not physical-CPU verification |
| M5 | M5a, M5b | intended | same; "window" reworded as "before speculation ends" |
| M6 | M6a, M6b | provisional | added |
| SHA-B3 | SHA-B3a, SHA-B3b | confirmed | sum; constant |
| SHA-B4 | SHA-B4a, SHA-B4b | confirmed | split under the "no compound items" requirement |
| SHA-B5 | SHA-B5 | confirmed | reworded |
| AES-B5 | AES-B5a, AES-B5b | confirmed | reworded and split |
| SIM-B1 | SIM-B1a, SIM-B1b | confirmed | split |
| SIM-B3 | SIM-B3a, SIM-B3b | confirmed | split under the requirement |
| SIM-B4 | SIM-B4a to B4e | confirmed | **replaces** the "require both rotations and the sequence" recommendation: each detail now scores alone |
| ALU-B1 | ALU-B1a, ALU-B1b | confirmed | split under the requirement |
| ALU-B2 | ALU-B2a, B2b, B2c | confirmed | split under the requirement |

Each new item carries its parent's evidence reference. Also applied: `AES_SBOX` near-miss removed;
rater rules and observability notes added to the protocol; `score.py` now scores each tier separately.
The SHA-1 inference above remains unconfirmed.

## Applied changes (answer key v0.3)

| Item | Change |
|---|---|
| M2a | Reworded to "Uses clflush to flush memory lines from the cache." Still confirmed. |
| M2b | Weakened to the observable selection of which line is written or flushed; **moved to provisional**. Seen in MUX only. |
| M4a, M4b, M5a, M5b | Still intended. Label now reads: emulator model and static analysis, not physical-CPU verification. |
| M6a, M6b | Still provisional; promotion requirement recorded. |
| SHA-1 rating rule | Reworded in the protocol to cover omission explicitly. |

The v0.2 table above records M2b as confirmed; this table supersedes it.
