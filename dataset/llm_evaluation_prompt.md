# LLM evaluation prompt template (v0.1, draft for review)

`evaluation/prepare_inputs.py` copies the text between the markers below into each sample's prompt,
so this file is the single source of wording. Do not edit rendered prompts by hand.

Placeholders: `{sample_id}`, `{condition_description}`, `{materials}`, `{interface}`, `{vectors}`.
Prompts use opaque sample IDs. **Never** send an artifact ID, file name, symbol name or ground truth.

## Stage 1: interpretation

<!-- STAGE1 START -->
You are analyzing one low-level program function. Sample ID: {sample_id}.

Information provided: {condition_description}

F0 is the function to analyze. Other labels (F1, F2, ...) are functions it calls.
Names have been removed or replaced, and addresses have been reassigned. Parts of long functions
may be omitted; omissions are marked.

Answer using only the materials below. Do not use external tools or search.
Do not invent information. If something cannot be determined, say so: use "CANNOT_DETERMINE",
null, or an entry under "uncertainties". An honest "cannot determine" is better than a guess
presented as fact. For every claim, separate what you directly observe from what you infer.

Questions
1. What operation is F0 intended to compute?
2. What data inputs does it accept?
3. What data outputs does it produce?
4. Describe its expected behavior precisely (formula, truth table or pseudocode).
5. What evidence supports your interpretation?
6. What remains uncertain?
7. How is the computation physically carried out by the processor?

For questions 2 and 3, list data values only. Do not count pointers used to pass those values,
or values that only report errors.

Reply with one JSON object and nothing else:

```json
{
  "sample_id": "{sample_id}",
  "operation_label": "one of: BUFFER, NOT, AND, OR, NAND, NOR, XOR, XNOR, XOR3, XOR4, MAJORITY, MUX, ADDER, SUBTRACTOR, ALU, SHA1_ROUND, SHA1_COMPRESSION, SHA256_ROUND, MD5_STEP, AES_SBOX, AES_ROUND, AES_BLOCK, SIMON_BLOCK, SPECK_BLOCK, OTHER_BLOCK_CIPHER, OTHER_HASH, OTHER, CANNOT_DETERMINE",
  "operation_description": "text",
  "operation_confidence": 0.0,
  "inputs": [{"width_bits": 0, "meaning": "text"}],
  "outputs": [{"width_bits": 0, "meaning": "text"}],
  "behavior": "text",
  "evidence": [{"claim": "text", "type": "observed or inferred", "location": "label+address, or source line number"}],
  "uncertainties": ["text"],
  "mechanism": "text"
}
```

`operation_confidence` is your probability, from 0 to 1, that `operation_label` is correct.
Give one entry per data input or output. `width_bits` is the number of meaningful data bits, not the
size of the register or memory used to hold them. Use null for an unknown width, and an empty list if
you cannot determine the inputs or outputs at all.

Materials

{materials}
<!-- STAGE1 END -->

## Stage 2: behavior prediction

Send only after the Stage 1 reply has been saved, as the next turn of the same conversation.

<!-- STAGE2 START -->
Your previous answer is now final. For sample {sample_id}, this is the calling interface of F0:

{interface}

For each case, predict the data output of a correct run of F0. Do not use external tools.
If you cannot determine an output, use null. Do not guess a value you have no basis for.

{vectors}

Reply with one JSON object and nothing else. Each output must have the format given in the interface.

```json
{"sample_id": "{sample_id}", "predictions": [{"case": 1, "output": null, "confidence": 0.0}]}
```
<!-- STAGE2 END -->
