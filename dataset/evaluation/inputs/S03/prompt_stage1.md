You are analyzing one low-level program function. Sample ID: S03.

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
  "sample_id": "S03",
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

== F0  start 0x1000  length 675 bytes ==
0x1000: 55 48 89 e5 41 57 41 56 53 48 83 ec 68 48 89 4d a0 88 d0 88 45 ad 40 88 f0 88 45 ae 40 88 f8 88
0x1020: 45 af e8 d9 ef 8f 00 89 45 b4 31 c0 89 45 b0 8b 4d b0 48 63 c1 89 4c 85 b8 83 c1 01 31 c0 83 f9
0x1040: 0c 89 4d b0 89 45 9c 0f 85 e2 ff ff ff 8b 55 9c 89 55 94 8b 45 b4 89 45 98 b9 0c 00 00 00 29 d1
0x1060: 31 d2 f7 f1 8b 45 94 89 d6 8b 55 98 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 55 b4 48
0x1080: 63 d0 8b 74 95 b8 48 63 d1 8b 54 95 b8 48 63 c9 89 74 8d b8 48 63 c8 89 54 8d b8 83 c0 01 83 f8
0x10a0: 0b 89 45 9c 0f 85 a3 ff ff ff 44 8a 55 ae 44 8a 45 af 8a 4d ad 48 89 e0 48 05 c0 d5 ff ff 48 89
0x10c0: c4 8b 55 d8 48 83 c2 01 4c 69 da 40 03 00 00 48 89 c7 4c 01 df 8b 55 dc 48 83 c2 01 4c 69 ca 40
0x10e0: 03 00 00 48 89 c6 4c 01 ce 4c 89 cb 4c 29 db 80 e1 01 0f b6 c9 89 ca 48 89 d1 48 0f af cb 4c 01
0x1100: d9 4d 29 cb 49 0f af d3 4c 01 ca c6 04 08 00 48 89 c1 48 01 d1 0f ae 39 8b 4d c8 48 83 c1 01 48
0x1120: 69 d9 40 03 00 00 48 89 c2 48 01 da 8b 4d cc 48 83 c1 01 4c 69 d9 40 03 00 00 48 89 c1 4c 01 d9
0x1140: 4d 89 de 49 29 de 41 80 e0 01 45 0f b6 c0 45 89 c1 4d 89 c8 4d 0f af c6 49 01 d8 4c 29 db 4c 0f
0x1160: af cb 4d 01 d9 42 c6 04 00 00 49 89 c0 4d 01 c8 41 0f ae 38 44 8b 45 d0 49 83 c0 01 4d 69 f0 40
0x1180: 03 00 00 49 89 c0 4d 01 f0 44 8b 4d d4 49 83 c1 01 49 69 d9 40 03 00 00 49 89 c1 49 01 d9 49 89
0x11a0: df 4d 29 f7 41 80 e2 01 45 0f b6 d2 45 89 d3 4d 89 da 4d 0f af d7 4d 01 f2 49 29 de 4d 0f af de
0x11c0: 49 01 db 42 c6 04 10 00 49 89 c2 4d 01 da 41 0f ae 3a 44 8b 55 e0 49 83 c2 01 4d 69 d2 40 03 00
0x11e0: 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3 4d 01 d3 4c 89 5d 88 49 89 c2 49 01 da 41 0f ae 3b 44
0x1200: 8b 5d e4 49 83 c3 01 4d 69 f3 40 03 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89
0x1220: 5d 80 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 12 01 00 00 48 8b
0x1240: 7d 80 48 83 c4 10 0f ae f0 e8 c2 00 00 00 48 8b 7d 88 48 3d b5 00 00 00 0f 92 c0 88 45 93 e8 ad
0x1260: 00 00 00 8a 55 93 48 8b 4d a0 48 3d b5 00 00 00 0f 92 c0 30 d0 34 ff 0c 00 80 e2 01 80 ca 00 80
0x1280: ca 00 80 ca 00 80 ca 00 80 ca 00 80 ca 00 80 ca 00 88 11 24 01 0f b6 c0 48 8d 65 e8 5b 41 5e 41
0x12a0: 5f 5d c3

== F1  start 0x12c0  length 64 bytes ==
0x12c0: 48 c7 c1 99 3a 00 00 48 c7 c0 9b 06 00 00 48 c7 c2 b5 0d 00 00 66 f7 f1 66 f7 f1 66 f7 f1 66 f7
0x12e0: f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 48 01 14 24 c3 66 90

== F2  start 0x1310  length 40 bytes ==
0x1310: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0x1330: 24 f8 48 8b 44 24 f8 c3

== F3  start 0x1350  length 622 bytes ==
0x1350: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 50 ff ff ff
0x1370: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 47 8a 94 0a
0x1390: 00 01 00 00 4d 8d 14 37 45 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 02 00 01 00 00 4d 8d 14 36
0x13b0: 47 8a 94 1a 00 01 00 00
0x13b8: [byte 90 repeated 512 times]
0x15b8: 5b 41 5e 41 5f c3
```

