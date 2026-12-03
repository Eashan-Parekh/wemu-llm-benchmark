You are analyzing one low-level program function. Sample ID: S06.

Information provided: BINARY ONLY: machine-code bytes in hexadecimal, divided into functions, with a table of imported library routines. No disassembly and no source code.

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
  "sample_id": "S06",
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

### code_hex.txt

```
Imported routines
0x900000  import:rand

== F0  start 0x1000  length 540 bytes ==
0x1000: 55 48 89 e5 53 48 83 ec 68 48 89 55 b8 40 88 f0 88 45 c6 40 88 f8 88 45 c7 e8 e2 ef 8f 00 89 45
0x1020: cc 31 c0 89 45 c8 8b 4d c8 48 63 c1 89 4c 85 d0 83 c1 01 31 c0 83 f9 0a 89 4d c8 89 45 b4 0f 85
0x1040: e2 ff ff ff 8b 55 b4 89 55 ac 8b 45 cc 89 45 b0 b9 0a 00 00 00 29 d1 31 d2 f7 f1 8b 45 ac 89 d6
0x1060: 8b 55 b0 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 55 cc 48 63 d0 8b 74 95 d0 48 63 d1
0x1080: 8b 54 95 d0 48 63 c9 89 74 8d d0 48 63 c8 89 54 8d d0 83 c0 01 83 f8 09 89 45 b4 0f 85 a3 ff ff
0x10a0: ff 8a 45 c7 8a 4d c6 49 89 e1 49 81 c1 40 dc ff ff 4c 89 cc 8b 55 e8 48 83 c2 01 4c 69 d2 40 03
0x10c0: 00 00 4c 89 cf 4c 01 d7 8b 55 ec 48 83 c2 01 4c 69 c2 40 03 00 00 4c 89 ce 4c 01 c6 4d 89 c3 4d
0x10e0: 29 d3 80 e1 01 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c 01 c2 41 c6
0x1100: 04 09 00 4c 89 c9 48 01 d1 0f ae 39 8b 4d e0 48 83 c1 01 4c 69 d9 40 03 00 00 4c 89 ca 4c 01 da
0x1120: 8b 4d e4 48 83 c1 01 4c 69 d1 40 03 00 00 4c 89 c9 4c 01 d1 4c 89 d3 4c 29 db 24 01 0f b6 c0 41
0x1140: 89 c0 4c 89 c0 48 0f af c3 4c 01 d8 4d 29 d3 4d 0f af c3 4d 01 d0 41 c6 04 01 00 4c 89 c8 4c 01
0x1160: c0 0f ae 38 8b 45 f0 48 83 c0 01 4c 69 c0 40 03 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c
0x1180: 01 c0 48 89 45 a0 4d 89 c8 4d 01 d0 0f ae 38 8b 45 f4 48 83 c0 01 4c 69 d8 40 03 00 00 4d 89 da
0x11a0: 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 45 98 4d 01 d1 0f ae 38 0f ae f0 e8 01 01 00 00 48
0x11c0: 8b 7d 98 0f ae f0 e8 b5 00 00 00 48 8b 7d a0 48 3d b5 00 00 00 0f 92 c0 88 45 ab e8 a0 00 00 00
0x11e0: 8a 55 ab 48 8b 4d b8 48 3d b5 00 00 00 0f 92 c0 30 d0 34 ff 0c 00 80 e2 01 80 ca 00 80 ca 00 80
0x1200: ca 00 80 ca 00 80 ca 00 80 ca 00 80 ca 00 88 11 24 01 0f b6 c0 48 8d 65 f8 5b 5d c3

== F1  start 0x1230  length 64 bytes ==
0x1230: 48 c7 c1 99 3a 00 00 48 c7 c0 9b 06 00 00 48 c7 c2 b5 0d 00 00 66 f7 f1 66 f7 f1 66 f7 f1 66 f7
0x1250: f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 48 01 14 24 c3 66 90

== F2  start 0x1280  length 40 bytes ==
0x1280: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0x12a0: 24 f8 48 8b 44 24 f8 c3

== F3  start 0x12c0  length 596 bytes ==
0x12c0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 5e ff ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x12e0: b6 09 4c 8d 14 3b 47 8a 94 0a 00 01 00 00 4c 8d 14 33 47 8a 94 02 00 01 00 00 4d 8d 14 3b 47 8a
0x1300: 94 02 00 01 00 00 4d 8d 14 33 47 8a 94 0a 00 01 00 00
0x1312: [byte 90 repeated 512 times]
0x1512: 5b c3
```

