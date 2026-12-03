# Reviewer instructions: grouping behavior facts

Confidential: never give this packet to a model under test.

## Research objective

The project asks how accurately large language models understand microarchitectural weird-machine artifacts, and
how that changes with the representation provided (machine-code bytes; bytes with disassembly; bytes with source).
Models describe what a function does. Human raters then mark a checklist of facts about its behavior.

We are asking you to organize those **behavior facts** into groups. The groups will be used in a secondary,
exploratory analysis of model replies. How that analysis combines groups is deliberately not described here, so
that it cannot influence your choices. The study has not been run: no model replies exist.

## What a behavior fact is

A behavior fact is one claim about **what a function computes**: its operation, how inputs are used, or what its
outputs contain. It is not about how the processor physically performs the computation. For each model reply, a
rater marks each fact `present`, `absent` or `contradicted`. A good fact is therefore checkable on its own.

The facts were drafted and split by an AI assistant and have **not** had independent human review. Please question
them. The letters and numbers in fact IDs reflect editing history; **do not treat shared ID prefixes as groups**.
Rows in the CSV files are shuffled within each artifact.

## Your task

1. Declare any prior exposure in `decision_record.md`.
2. Read `artifact_context.md`.
3. Read `behavior_facts_for_review.csv`, using `evidence_index.md` to check claims.
4. In `grouping_worksheet.csv`, give **every fact** a group name and a rationale. Group facts **by functional
   meaning**: facts belong together when they describe the same aspect of what the function does.
5. Before grouping, write the rule you are using in `decision_record.md`, and apply it to all artifacts. If you
   must depart from it, say where and why.
6. **Explain why each group is coherent** in `decision_record.md`: what single aspect of behavior unites its facts,
   and why facts outside it do not belong.
7. **Only after finishing the worksheet**, complete `overlap_review.md`. If it makes you want to revise a group,
   record the original choice, the new one and the reason.

## Rules

- Groups are formed within one artifact; each fact goes in exactly one group.
- **Do not optimize group sizes, the number of groups, balance between groups, or any scoring distribution.**
  A group may hold one fact or all of an artifact's facts if the meaning calls for it.
- Do not try to make artifacts look alike for its own sake.
- Do not change fact wording or IDs. Propose changes in `overlap_review.md` or `decision_record.md`.
- "I cannot decide" is a valid answer; record it as an unresolved question.

## What not to look at

To keep your judgment independent, do not open anything outside this packet except the repository source,
disassembly and `dataset/ground_truth.csv` files that `evidence_index.md` cites. In particular, do not open other
files under `dataset/evaluation/`, `dataset/evaluation_protocol.md`, `dataset/backups/`, or earlier discussion of
this work. Earlier drafts are withheld on purpose. If you have already seen any of them, say so in the declaration.
