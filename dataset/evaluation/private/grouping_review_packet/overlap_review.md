# Overlap review

Confidential: never give this packet to a model under test.

Complete this **after** the grouping worksheet. Being listed here does not mean a problem exists.
Do not edit the facts themselves.

## Pair 1

- **SIM-B1a:** Works on two 16-bit halves in a Feistel structure.
- **SIM-B3b:** Each round sets the new y to the old x.

| Question | Your answer |
|---|---|
| Do they make the same underlying claim, wholly or partly? Which part? | |
| Give a reply that should satisfy one but not another, or say that none exists. | |
| Is any of them compound (two claims that could be right or wrong separately)? | |
| Does any overlap with naming the operation or stating input/output widths, which are scored elsewhere? | |
| Recommendation (keep / reword / merge / retire / unsure) and proposed wording | |
| Reason | |

## Pair 2

- **AES-B4:** XORs the result with the 16-byte second parameter (round key).
- **AES-B5b:** The key is used as given; no key schedule is computed.

| Question | Your answer |
|---|---|
| Do they make the same underlying claim, wholly or partly? Which part? | |
| Give a reply that should satisfy one but not another, or say that none exists. | |
| Is any of them compound (two claims that could be right or wrong separately)? | |
| Does any overlap with naming the operation or stating input/output widths, which are scored elsewhere? | |
| Recommendation (keep / reword / merge / retire / unsure) and proposed wording | |
| Reason | |

## SHA-B3a and related facts

- **SHA-B3a:** The new first word is the 32-bit modular sum of five terms: the rotated first word, the choose-function result, the fifth word, the message word and a round constant.
- **SHA-B1:** Uses the first state word rotated left by 5.
- **SHA-B2:** Uses the choose function (b AND c) OR (NOT b AND d).
- **SHA-B3b:** The round constant is 0x5A827999.

Add any other fact you consider related.

| Question | Your answer |
|---|---|
| Do they make the same underlying claim, wholly or partly? Which part? | |
| Give a reply that should satisfy one but not another, or say that none exists. | |
| Is any of them compound (two claims that could be right or wrong separately)? | |
| Does any overlap with naming the operation or stating input/output widths, which are scored elsewhere? | |
| Recommendation (keep / reword / merge / retire / unsure) and proposed wording | |
| Reason | |

## Other potentially redundant or compound facts

Review all facts. Add rows as needed.

| Fact ID(s) | Redundant, compound, or other | Explanation | Recommendation |
|---|---|---|---|
| | | | |
| | | | |
| | | | |
| | | | |
| | | | |
