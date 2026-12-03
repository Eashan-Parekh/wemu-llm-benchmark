You are analyzing one low-level program function. Sample ID: S09.

Information provided: BINARY + SOURCE: the machine-code bytes in hexadecimal and related source code with comments removed and identifiers renamed. Source-to-binary correspondence is not guaranteed.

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
  "sample_id": "S09",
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

== F0  start 0x1000  length 10073 bytes ==
0x1000: 55 48 89 e5 41 57 41 56 41 55 41 54 53 48 81 ec f8 05 00 00 48 89 bd b8 fd ff ff 48 89 b5 c0 fd
0x1020: ff ff 48 89 95 c8 fd ff ff 48 89 8d d0 fd ff ff 4c 89 85 d8 fd ff ff e8 c4 ef 8f 00 89 85 e4 fd
0x1040: ff ff 31 c0 89 85 e0 fd ff ff 8b 8d e0 fd ff ff 48 63 c1 89 8c 85 e8 fd ff ff 83 c1 01 31 c0 83
0x1060: f9 7c 89 8d e0 fd ff ff 89 85 b4 fd ff ff 0f 85 d6 ff ff ff 8b 95 b4 fd ff ff 89 95 ac fd ff ff
0x1080: 8b 85 e4 fd ff ff 89 85 b0 fd ff ff b9 7c 00 00 00 29 d1 31 d2 f7 f1 8b 85 ac fd ff ff 89 d6 8b
0x10a0: 95 b0 fd ff ff 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 95 e4 fd ff ff 48 63 d0 8b b4
0x10c0: 95 e8 fd ff ff 48 63 d1 8b 94 95 e8 fd ff ff 48 63 c9 89 b4 8d e8 fd ff ff 48 63 c8 89 94 8d e8
0x10e0: fd ff ff 83 c0 01 83 f8 7b 89 85 b4 fd ff ff 0f 85 7f ff ff ff 4c 8b 85 c8 fd ff ff 48 8b 8d b8
0x1100: fd ff ff 48 89 e0 48 05 c0 ec fd ff 48 89 85 10 fd ff ff 48 89 c4 41 8a 10 d0 ea 80 e2 01 88 95
0x1120: e7 f9 ff ff 8b b5 40 fe ff ff 48 83 c6 01 4c 69 de 40 04 00 00 4c 89 9d e8 f9 ff ff 48 89 c7 4c
0x1140: 01 df 48 89 bd f8 f9 ff ff 8b b5 44 fe ff ff 48 83 c6 01 4c 69 d6 40 04 00 00 4c 89 95 18 fa ff
0x1160: ff 48 89 c6 4c 01 d6 48 89 b5 00 fa ff ff 4c 89 d3 4c 29 db 0f b6 d2 41 89 d1 4c 89 ca 48 0f af
0x1180: d3 4c 01 da 4d 29 d3 4d 0f af cb 4d 01 d1 c6 04 10 00 48 89 c2 4c 01 ca 0f ae 3a 44 8a 09 41 80
0x11a0: e1 01 8b 8d f8 fd ff ff 48 83 c1 01 48 69 d9 40 04 00 00 48 89 c2 48 01 da 8b 8d fc fd ff ff 48
0x11c0: 83 c1 01 4c 69 d9 40 04 00 00 48 89 c1 4c 01 d9 4d 89 de 49 29 de 45 0f b6 c9 45 89 ca 4d 89 d1
0x11e0: 4d 0f af ce 49 01 d9 4c 29 db 4c 0f af d3 4d 01 da 42 c6 04 08 00 49 89 c1 4d 01 d1 41 0f ae 39
0x1200: 45 8a 10 41 80 e2 01 44 88 95 3f fa ff ff 44 8b 85 38 fe ff ff 49 83 c0 01 49 69 d8 40 04 00 00
0x1220: 48 89 9d f0 f9 ff ff 49 89 c0 49 01 d8 4c 89 85 08 fa ff ff 44 8b 8d 3c fe ff ff 49 83 c1 01 4d
0x1240: 69 e9 40 04 00 00 49 89 c1 4d 01 e9 4c 89 8d 10 fa ff ff 4d 89 ee 49 29 de 45 0f b6 d2 45 89 d3
0x1260: 4d 89 da 4d 0f af d6 49 01 da 4c 29 eb 4c 0f af db 4d 01 eb 42 c6 04 10 00 49 89 c2 4d 01 da 41
0x1280: 0f ae 3a 44 8b 95 98 fe ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4c 89 d3 48 81 eb 00 01 00 00 49
0x12a0: 89 c3 4d 01 d3 4c 89 9d 80 fa ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 9c fe ff ff 49 83 c3
0x12c0: 01 4d 69 f3 40 04 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 88 fa ff ff 48
0x12e0: 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 e5 24 00 00 48 8b 8d c0 fd
0x1300: ff ff 48 8b 85 c8 fd ff ff 4c 8b 9d 10 fd ff ff 48 83 c4 10 0f ae f0 8a 10 c0 ea 03 80 e2 01 88
0x1320: 95 4e fa ff ff 8b b5 50 fe ff ff 48 83 c6 01 4c 69 e6 40 04 00 00 4c 89 df 4c 01 e7 48 89 bd 50
0x1340: fa ff ff 8b b5 54 fe ff ff 48 83 c6 01 4c 69 fe 40 04 00 00 4c 89 de 4c 01 fe 48 89 b5 58 fa ff
0x1360: ff 4d 89 f8 4d 29 e0 0f b6 d2 89 d6 48 89 f2 49 0f af d0 4c 01 e2 4d 89 e0 4d 29 f8 49 0f af f0
0x1380: 4c 01 fe 41 c6 04 13 00 4c 89 da 48 01 f2 0f ae 3a 40 8a 31 40 80 e6 01 8b 8d 18 fe ff ff 48 83
0x13a0: c1 01 4c 69 d1 40 04 00 00 4c 89 da 4c 01 d2 8b 8d 1c fe ff ff 48 83 c1 01 4c 69 c9 40 04 00 00
0x13c0: 4c 89 d9 4c 01 c9 4c 89 cb 4c 29 d3 40 0f b6 f6 41 89 f0 4c 89 c6 48 0f af f3 4c 01 d6 4d 29 ca
0x13e0: 4d 0f af c2 4d 01 c8 41 c6 04 33 00 4c 89 de 4c 01 c6 0f ae 3e 8a 00 c0 e8 02 24 01 88 85 4f fa
0x1400: ff ff 8b b5 48 fe ff ff 48 83 c6 01 4c 69 f6 40 04 00 00 4d 89 d8 4d 01 f0 4c 89 85 60 fa ff ff
0x1420: 8b b5 4c fe ff ff 48 83 c6 01 48 69 de 40 04 00 00 4d 89 d9 49 01 d9 4c 89 8d 68 fa ff ff 49 89
0x1440: da 4d 29 f2 0f b6 c0 89 c6 48 89 f0 49 0f af c2 4c 01 f0 4d 89 f2 49 29 da 49 0f af f2 48 01 de
0x1460: 41 c6 04 03 00 4c 89 d8 48 01 f0 0f ae 38 8b 85 90 fe ff ff 48 83 c0 01 4c 69 d0 40 04 00 00 4c
0x1480: 89 d6 48 81 ee 00 01 00 00 4c 89 d8 4c 01 d0 48 89 85 70 fa ff ff 4d 89 da 49 01 f2 0f ae 38 8b
0x14a0: 85 94 fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 48 89 c6 48 81 ee 00 01 00 00 49 01 c3 48 8b 85
0x14c0: 10 fd ff ff 4c 89 9d 78 fa ff ff 48 01 f0 48 8b b5 58 fa ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10
0x14e0: 4c 89 14 24 48 89 44 24 08 e8 f2 22 00 00 8a 8d e7 f9 ff ff 48 8b bd e8 f9 ff ff 48 8b b5 18 fa
0x1500: ff ff 48 8b 85 b8 fd ff ff 4c 8b 95 f0 f9 ff ff 4c 8b 9d 10 fd ff ff 48 83 c4 10 0f ae f0 49 89
0x1520: f0 49 29 f8 0f b6 c9 89 ca 48 89 d1 49 0f af c8 48 01 f9 48 29 f7 48 0f af d7 48 01 f2 41 c6 04
0x1540: 0b 00 4c 89 d9 48 01 d1 0f ae 39 40 8a 30 40 d0 ee 40 80 e6 01 8b 85 00 fe ff ff 48 83 c0 01 4c
0x1560: 69 c0 40 04 00 00 4c 89 da 4c 01 c2 8b 85 04 fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 4c 89 d9
0x1580: 48 01 c1 49 89 c1 4d 29 c1 40 0f b6 f6 89 f7 48 89 fe 49 0f af f1 4c 8b 8d 10 fa ff ff 4c 01 c6
0x15a0: 49 29 c0 49 0f af f8 4c 8b 85 08 fa ff ff 48 01 c7 8a 85 3f fa ff ff 41 c6 04 33 00 4c 89 de 48
0x15c0: 01 fe 0f ae 3e 4c 89 ef 4c 29 d7 0f b6 c0 89 c6 48 89 f0 48 0f af c7 48 8b bd f8 f9 ff ff 4c 01
0x15e0: d0 4d 29 ea 49 0f af f2 4c 01 ee 41 c6 04 03 00 4c 89 d8 48 01 f0 0f ae 38 8b 85 b0 fe ff ff 48
0x1600: 83 c0 01 4c 69 d0 40 04 00 00 4c 89 d6 48 81 ee 00 01 00 00 4c 89 d8 4c 01 d0 48 89 85 a0 fa ff
0x1620: ff 4d 89 da 49 01 f2 0f ae 38 8b 85 b4 fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 48 89 c6 48 81
0x1640: ee 00 01 00 00 49 01 c3 48 8b 85 10 fd ff ff 4c 89 9d a8 fa ff ff 48 01 f0 48 8b b5 00 fa ff ff
0x1660: 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 67 21 00 00 8a 8d 4e fa ff ff 48
0x1680: 8b 85 c0 fd ff ff 4c 8b 8d 68 fa ff ff 4c 8b 9d 10 fd ff ff 48 83 c4 10 0f ae f0 4c 89 fe 4c 29
0x16a0: e6 0f b6 c9 89 ca 48 89 d1 48 0f af ce 4c 01 e1 4c 89 e6 4c 29 fe 48 0f af d6 4c 01 fa 41 c6 04
0x16c0: 0b 00 4c 89 d9 48 01 d1 0f ae 39 40 8a 30 40 d0 ee 40 80 e6 01 8b 85 20 fe ff ff 48 83 c0 01 48
0x16e0: 69 f8 40 04 00 00 4c 89 da 48 01 fa 8b 85 24 fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 4c 89 d9
0x1700: 48 01 c1 49 89 c0 49 29 f8 40 0f b6 f6 41 89 f2 4c 89 d6 49 0f af f0 4c 8b 85 60 fa ff ff 48 01
0x1720: fe 48 29 c7 4c 0f af d7 48 8b bd 50 fa ff ff 49 01 c2 8a 85 4f fa ff ff 41 c6 04 33 00 4c 89 de
0x1740: 4c 01 d6 0f ae 3e 49 89 da 4d 29 f2 0f b6 c0 89 c6 48 89 f0 49 0f af c2 4c 01 f0 4d 89 f2 49 29
0x1760: da 49 0f af f2 48 01 de 41 c6 04 03 00 4c 89 d8 48 01 f0 0f ae 38 8b 85 a8 fe ff ff 48 83 c0 01
0x1780: 4c 69 d0 40 04 00 00 4c 89 d6 48 81 ee 00 01 00 00 4c 89 d8 4c 01 d0 48 89 85 90 fa ff ff 4d 89
0x17a0: da 49 01 f2 0f ae 38 8b 85 ac fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 48 89 c6 48 81 ee 00 01
0x17c0: 00 00 49 01 c3 48 8b 85 10 fd ff ff 4c 89 9d 98 fa ff ff 48 01 f0 48 8b b5 58 fa ff ff 41 0f ae
0x17e0: 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 ea 1f 00 00 8a 8d e7 f9 ff ff 48 8b bd e8
0x1800: f9 ff ff 48 8b b5 18 fa ff ff 48 8b 85 b8 fd ff ff 4c 8b 95 f0 f9 ff ff 4c 8b 9d 10 fd ff ff 48
0x1820: 83 c4 10 0f ae f0 49 89 f0 49 29 f8 0f b6 c9 89 ca 48 89 d1 49 0f af c8 48 01 f9 48 29 f7 48 0f
0x1840: af d7 48 01 f2 41 c6 04 0b 00 4c 89 d9 48 01 d1 0f ae 39 40 8a 30 40 c0 ee 02 40 80 e6 01 8b 85
0x1860: 08 fe ff ff 48 83 c0 01 4c 69 c0 40 04 00 00 4c 89 da 4c 01 c2 8b 85 0c fe ff ff 48 83 c0 01 48
0x1880: 69 c0 40 04 00 00 4c 89 d9 48 01 c1 49 89 c1 4d 29 c1 40 0f b6 f6 89 f7 48 89 fe 49 0f af f1 4c
0x18a0: 8b 8d 10 fa ff ff 4c 01 c6 49 29 c0 49 0f af f8 4c 8b 85 08 fa ff ff 48 01 c7 8a 85 3f fa ff ff
0x18c0: 41 c6 04 33 00 4c 89 de 48 01 fe 0f ae 3e 4c 89 ef 4c 29 d7 0f b6 c0 89 c6 48 89 f0 48 0f af c7
0x18e0: 48 8b bd f8 f9 ff ff 4c 01 d0 4d 29 ea 49 0f af f2 4c 01 ee 41 c6 04 03 00 4c 89 d8 48 01 f0 0f
0x1900: ae 38 8b 85 d0 fe ff ff 48 83 c0 01 4c 69 d0 40 04 00 00 4c 89 d6 48 81 ee 00 01 00 00 4c 89 d8
0x1920: 4c 01 d0 48 89 85 c0 fa ff ff 4d 89 da 49 01 f2 0f ae 38 8b 85 d4 fe ff ff 48 83 c0 01 48 69 c0
0x1940: 40 04 00 00 48 89 c6 48 81 ee 00 01 00 00 49 01 c3 48 8b 85 10 fd ff ff 4c 89 9d c8 fa ff ff 48
0x1960: 01 f0 48 8b b5 00 fa ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 5e 1e
0x1980: 00 00 8a 8d 4e fa ff ff 48 8b 85 c0 fd ff ff 4c 8b 8d 68 fa ff ff 4c 8b 9d 10 fd ff ff 48 83 c4
0x19a0: 10 0f ae f0 4c 89 fe 4c 29 e6 0f b6 c9 89 ca 48 89 d1 48 0f af ce 4c 01 e1 4c 89 e6 4c 29 fe 48
0x19c0: 0f af d6 4c 01 fa 41 c6 04 0b 00 4c 89 d9 48 01 d1 0f ae 39 40 8a 30 40 c0 ee 02 40 80 e6 01 8b
0x19e0: 85 28 fe ff ff 48 83 c0 01 48 69 f8 40 04 00 00 4c 89 da 48 01 fa 8b 85 2c fe ff ff 48 83 c0 01
0x1a00: 48 69 c0 40 04 00 00 4c 89 d9 48 01 c1 49 89 c0 49 29 f8 40 0f b6 f6 41 89 f2 4c 89 d6 49 0f af
0x1a20: f0 4c 8b 85 60 fa ff ff 48 01 fe 48 29 c7 4c 0f af d7 48 8b bd 50 fa ff ff 49 01 c2 8a 85 4f fa
0x1a40: ff ff 41 c6 04 33 00 4c 89 de 4c 01 d6 0f ae 3e 49 89 da 4d 29 f2 0f b6 c0 89 c6 48 89 f0 49 0f
0x1a60: af c2 4c 01 f0 4d 89 f2 49 29 da 49 0f af f2 48 01 de 41 c6 04 03 00 4c 89 d8 48 01 f0 0f ae 38
0x1a80: 8b 85 c8 fe ff ff 48 83 c0 01 4c 69 d0 40 04 00 00 4c 89 d6 48 81 ee 00 01 00 00 4c 89 d8 4c 01
0x1aa0: d0 48 89 85 b0 fa ff ff 4d 89 da 49 01 f2 0f ae 38 8b 85 cc fe ff ff 48 83 c0 01 48 69 c0 40 04
0x1ac0: 00 00 48 89 c6 48 81 ee 00 01 00 00 49 01 c3 48 8b 85 10 fd ff ff 4c 89 9d b8 fa ff ff 48 01 f0
0x1ae0: 48 8b b5 58 fa ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 e0 1c 00 00
0x1b00: 8a 95 e7 f9 ff ff 48 8b 8d e8 f9 ff ff 48 8b 85 18 fa ff ff 4c 8b 9d f0 f9 ff ff 48 8b bd f8 f9
0x1b20: ff ff 48 8b b5 00 fa ff ff 4c 8b 85 08 fa ff ff 4c 8b 8d 10 fa ff ff 48 83 c4 10 0f ae f0 48 29
0x1b40: c8 0f b6 d2 41 89 d2 4c 89 d2 48 0f af d0 48 8b 85 18 fa ff ff 48 01 ca 48 29 c1 4c 0f af d1 48
0x1b60: 8b 8d 10 fd ff ff 49 01 c2 48 8b 85 b8 fd ff ff c6 04 11 00 48 89 ca 4c 01 d2 0f ae 3a 8a 00 c0
0x1b80: e8 03 24 01 8b 95 10 fe ff ff 48 83 c2 01 4c 69 d2 40 04 00 00 4c 89 95 28 fa ff ff 48 89 ca 4c
0x1ba0: 01 d2 44 8b 95 14 fe ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4c 89 95 20 fa ff ff 4c 01 d1 4c 8b
0x1bc0: 95 28 fa ff ff 48 89 8d 40 fa ff ff 48 8b 8d 20 fa ff ff 4c 29 d1 0f b6 c0 41 89 c2 4c 89 d0 48
0x1be0: 0f af c1 48 8b 8d 28 fa ff ff 48 01 c8 48 8b 8d 20 fa ff ff 48 89 85 30 fa ff ff 48 8b 85 28 fa
0x1c00: ff ff 48 29 c8 4c 0f af d0 48 8b 85 30 fa ff ff 49 01 ca 48 8b 8d 10 fd ff ff c6 04 01 00 8a 85
0x1c20: 3f fa ff ff 4c 01 d1 0f ae 39 4c 89 e9 4c 29 d9 0f b6 c0 41 89 c2 4c 89 d0 48 0f af c1 48 8b 8d
0x1c40: 40 fa ff ff 4c 01 d8 4d 29 eb 4d 0f af d3 4c 8b 9d 10 fd ff ff 4d 01 ea 41 c6 04 03 00 4c 89 d8
0x1c60: 4c 01 d0 0f ae 38 8b 85 f0 fe ff ff 48 83 c0 01 4c 69 d0 40 04 00 00 4d 89 d5 49 81 ed 00 01 00
0x1c80: 00 4c 89 d8 4c 01 d0 48 89 85 68 fc ff ff 4d 89 da 4d 01 ea 0f ae 38 8b 85 f4 fe ff ff 48 83 c0
0x1ca0: 01 48 69 c0 40 04 00 00 49 89 c5 49 81 ed 00 01 00 00 49 01 c3 48 8b 85 10 fd ff ff 4c 89 9d 88
0x1cc0: fc ff ff 4c 01 e8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 01 1b 00 00 8a
0x1ce0: 95 4e fa ff ff 48 8b 85 c0 fd ff ff 44 8a 95 4f fa ff ff 48 8b bd 50 fa ff ff 48 8b b5 58 fa ff
0x1d00: ff 4c 8b 85 60 fa ff ff 4c 8b 8d 68 fa ff ff 48 8b 8d 10 fd ff ff 48 83 c4 10 0f ae f0 4d 89 fd
0x1d20: 4d 29 e5 0f b6 d2 41 89 d3 4c 89 da 49 0f af d5 4c 01 e2 4d 29 fc 4d 0f af dc 4d 01 fb c6 04 11
0x1d40: 00 48 89 ca 4c 01 da 0f ae 3a 44 8a 18 41 c0 eb 03 41 80 e3 01 8b 85 30 fe ff ff 48 83 c0 01 4c
0x1d60: 69 e8 40 04 00 00 48 89 ca 4c 01 ea 8b 85 34 fe ff ff 48 83 c0 01 4c 69 e0 40 04 00 00 4c 01 e1
0x1d80: 4c 89 e0 4c 29 e8 45 0f b6 db 45 89 df 4d 89 fb 4c 0f af d8 48 8b 85 10 fd ff ff 4d 01 eb 4d 29
0x1da0: e5 4d 0f af fd 4d 01 e7 42 c6 04 18 00 49 89 c3 4d 01 fb 41 0f ae 3b 49 89 df 4d 29 f7 45 0f b6
0x1dc0: d2 45 89 d3 4d 89 da 4d 0f af d7 4d 01 f2 49 29 de 4d 0f af de 49 01 db 42 c6 04 10 00 49 89 c2
0x1de0: 4d 01 da 41 0f ae 3a 44 8b 95 e8 fe ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4c 89 d3 48 81 eb 00
0x1e00: 01 00 00 49 89 c3 4d 01 d3 4c 89 9d 58 fc ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d ec fe ff
0x1e20: ff 49 83 c3 01 4d 69 f3 40 04 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 60
0x1e40: fc ff ff 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 81 19 00 00 48
0x1e60: 8b bd 70 fa ff ff 48 8b b5 78 fa ff ff 48 8b 85 10 fd ff ff 48 83 c4 10 0f ae f0 8b 8d 28 ff ff
0x1e80: ff 48 83 c1 01 48 69 d1 40 04 00 00 49 89 d0 49 81 e8 00 01 00 00 48 89 c1 48 01 d1 48 89 8d d0
0x1ea0: fa ff ff 48 89 c2 4c 01 c2 0f ae 39 8b 8d 2c ff ff ff 48 83 c1 01 48 69 c9 40 04 00 00 49 89 c9
0x1ec0: 49 81 e9 00 01 00 00 49 89 c0 49 01 c8 4c 89 85 d8 fa ff ff 48 89 c1 4c 01 c9 41 0f ae 38 44 8b
0x1ee0: 85 30 ff ff ff 49 83 c0 01 4d 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 49 89 c1 4d 01 c1
0x1f00: 4c 89 8d f8 fa ff ff 49 89 c0 4d 01 d0 41 0f ae 39 44 8b 8d 34 ff ff ff 49 83 c1 01 4d 69 c9 40
0x1f20: 04 00 00 4d 89 cb 49 81 eb 00 01 00 00 49 89 c2 4d 01 ca 4c 89 95 00 fb ff ff 49 89 c1 4d 01 d9
0x1f40: 41 0f ae 3a 44 8b 95 38 ff ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4c 89 d3 48 81 eb 00 01 00 00
0x1f60: 49 89 c3 4d 01 d3 4c 89 9d 18 fb ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 3c ff ff ff 49 83
0x1f80: c3 01 4d 69 f3 40 04 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 20 fb ff ff
0x1fa0: 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 c4 1a 00 00 48 8b bd 80
0x1fc0: fa ff ff 48 8b b5 88 fa ff ff 48 8b 85 10 fd ff ff 48 83 c4 10 0f ae f0 8b 8d 40 ff ff ff 48 83
0x1fe0: c1 01 48 69 d1 40 04 00 00 49 89 d0 49 81 e8 00 01 00 00 48 89 c1 48 01 d1 48 89 8d e0 fa ff ff
0x2000: 48 89 c2 4c 01 c2 0f ae 39 8b 8d 44 ff ff ff 48 83 c1 01 48 69 c9 40 04 00 00 49 89 c9 49 81 e9
0x2020: 00 01 00 00 49 89 c0 49 01 c8 4c 89 85 e8 fa ff ff 48 89 c1 4c 01 c9 41 0f ae 38 44 8b 85 48 ff
0x2040: ff ff 49 83 c0 01 4d 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 49 89 c1 4d 01 c1 4c 89 8d
0x2060: 08 fb ff ff 49 89 c0 4d 01 d0 41 0f ae 39 44 8b 8d 4c ff ff ff 49 83 c1 01 4d 69 c9 40 04 00 00
0x2080: 4d 89 cb 49 81 eb 00 01 00 00 49 89 c2 4d 01 ca 4c 89 95 10 fb ff ff 49 89 c1 4d 01 d9 41 0f ae
0x20a0: 3a 44 8b 95 50 ff ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3
0x20c0: 4d 01 d3 4c 89 9d 28 fb ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 54 ff ff ff 49 83 c3 01 4d
0x20e0: 69 f3 40 04 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 50 fb ff ff 48 01 d8
0x2100: 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 67 19 00 00 48 8b bd 90 fa ff ff
0x2120: 48 8b b5 98 fa ff ff 4c 8b 8d 10 fd ff ff 48 83 c4 10 0f ae f0 8b 85 68 ff ff ff 48 83 c0 01 48
0x2140: 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48 01 d0 48 89 85 80 fb ff ff 4c 89 ca
0x2160: 48 01 ca 0f ae 38 8b 85 6c ff ff ff 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8 49 81 e8 00 01 00
0x2180: 00 4c 89 c8 48 01 c8 48 89 85 88 fb ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 85 70 ff ff ff 48 83 c0
0x21a0: 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 30 fb ff ff 4d
0x21c0: 89 c8 4d 01 d0 0f ae 38 8b 85 74 ff ff ff 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00
0x21e0: 01 00 00 4c 89 c8 4c 01 d8 48 89 85 38 fb ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 f2 1a 00 00 48 8b
0x2200: bd a0 fa ff ff 48 8b b5 a8 fa ff ff 4c 8b 8d 10 fd ff ff 0f ae f0 8b 85 78 ff ff ff 48 83 c0 01
0x2220: 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48 01 d0 48 89 85 90 fb ff ff 4c 89
0x2240: ca 48 01 ca 0f ae 38 8b 85 7c ff ff ff 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8 49 81 e8 00 01
0x2260: 00 00 4c 89 c8 48 01 c8 48 89 85 98 fb ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 45 80 48 83 c0 01 4c
0x2280: 69 c0 40 04 00 00 4c 89 c0 48 2d 00 01 00 00 4c 89 cb 4c 01 c3 4d 89 c8 49 01 c0 0f ae 3b 8b 45
0x22a0: 84 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 40
0x22c0: fb ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 1f 1a 00 00 48 8b bd b0 fa ff ff 48 8b b5 b8 fa ff ff 4c
0x22e0: 8b 8d 10 fd ff ff 0f ae f0 8b 45 98 48 83 c0 01 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00
0x2300: 00 4c 89 c8 48 01 d0 48 89 85 b8 fb ff ff 4c 89 ca 48 01 ca 0f ae 38 8b 45 9c 48 83 c0 01 48 69
0x2320: c8 40 04 00 00 49 89 c8 49 81 e8 00 01 00 00 4c 89 c8 48 01 c8 48 89 85 c0 fb ff ff 4c 89 c9 4c
0x2340: 01 c1 0f ae 38 8b 45 a0 48 83 c0 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8
0x2360: 4c 01 c0 48 89 85 e0 fb ff ff 4d 89 c8 4d 01 d0 0f ae 38 8b 45 a4 48 83 c0 01 4c 69 d8 40 04 00
0x2380: 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 e8 fb ff ff 4d 01 d1 0f ae 38 0f ae
0x23a0: f0 e8 4a 19 00 00 48 8b bd c0 fa ff ff 48 8b b5 c8 fa ff ff 4c 8b 8d 10 fd ff ff 0f ae f0 8b 45
0x23c0: a8 48 83 c0 01 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48 01 d0 48 89 85 c8
0x23e0: fb ff ff 4c 89 ca 48 01 ca 0f ae 38 8b 45 ac 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8 49 81 e8
0x2400: 00 01 00 00 4c 89 c8 48 01 c8 48 89 85 d0 fb ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 45 b0 48 83 c0
0x2420: 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 f0 fb ff ff 4d
0x2440: 89 c8 4d 01 d0 0f ae 38 8b 45 b4 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00
0x2460: 4c 89 c8 4c 01 d8 48 89 85 08 fc ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 75 18 00 00 48 8b 95 c8 fd
0x2480: ff ff 4c 8b 85 d0 fa ff ff 4c 8b 8d d8 fa ff ff 48 8b 85 e0 fa ff ff 4c 8b 9d e8 fa ff ff 48 8b
0x24a0: 8d 10 fd ff ff 0f ae f0 40 8a 32 40 c0 ee 05 40 80 e6 01 40 88 b5 d7 fc ff ff 8b bd 60 fe ff ff
0x24c0: 48 83 c7 01 4c 69 e7 40 04 00 00 48 89 cf 4c 01 e7 48 89 bd e8 fc ff ff 44 8b 95 64 fe ff ff 49
0x24e0: 83 c2 01 4d 69 fa 40 04 00 00 49 89 ca 4d 01 fa 4c 89 95 f0 fc ff ff 4d 89 fe 4d 29 e6 40 0f b6
0x2500: f6 41 89 f2 4c 89 d6 49 0f af f6 4c 01 e6 4d 89 e6 4d 29 fe 4d 0f af d6 4d 01 fa c6 04 31 00 48
0x2520: 89 ce 4c 01 d6 0f ae 3e 8a 12 c0 ea 04 80 e2 01 88 95 57 fc ff ff 8b b5 58 fe ff ff 48 83 c6 01
0x2540: 4c 69 f6 40 04 00 00 48 89 ce 4c 01 f6 48 89 b5 70 fc ff ff 8b b5 5c fe ff ff 48 83 c6 01 4c 69
0x2560: ee 40 04 00 00 48 89 ce 4c 01 ee 48 89 b5 78 fc ff ff 4d 89 ea 4d 29 f2 0f b6 d2 89 d6 48 89 f2
0x2580: 49 0f af d2 4c 01 f2 4d 89 f2 4d 29 ea 49 0f af f2 4c 01 ee c6 04 11 00 48 89 ca 48 01 f2 0f ae
0x25a0: 3a 8b 95 68 fe ff ff 48 83 c2 01 4c 69 d2 40 04 00 00 4c 89 d6 48 81 ee 00 01 00 00 48 89 ca 4c
0x25c0: 01 d2 48 89 95 60 fb ff ff 49 89 ca 49 01 f2 0f ae 3a 8b 95 6c fe ff ff 48 83 c2 01 48 69 f2 40
0x25e0: 04 00 00 48 89 f2 48 81 ea 00 01 00 00 48 01 f1 48 8b b5 f0 fc ff ff 48 89 8d 68 fb ff ff 48 8b
0x2600: 8d 10 fd ff ff 48 01 d1 48 8b 95 70 fc ff ff 48 89 8d f0 fa ff ff 48 8b 8d 68 fb ff ff 0f ae 39
0x2620: 48 8b 8d 78 fc ff ff 0f ae f0 48 83 ec 20 48 89 04 24 48 8b 85 f0 fa ff ff 4c 89 5c 24 08 4c 89
0x2640: 54 24 10 48 89 44 24 18 e8 f3 18 00 00 48 8b bd f8 fa ff ff 48 8b b5 00 fb ff ff 48 8b 95 08 fb
0x2660: ff ff 48 8b 8d 10 fb ff ff 4c 8b 8d 10 fd ff ff 48 83 c4 20 0f ae f0 8b 85 b8 fe ff ff 48 83 c0
0x2680: 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 a8 fb ff ff 4d
0x26a0: 89 c8 4d 01 d0 0f ae 38 8b 85 bc fe ff ff 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00
0x26c0: 01 00 00 4c 89 c8 4c 01 d8 48 89 85 a0 fb ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 c2 1b 00 00 48 8b
0x26e0: bd 18 fb ff ff 48 8b b5 20 fb ff ff 48 8b 95 28 fb ff ff 4c 8b 85 30 fb ff ff 4c 8b 8d 38 fb ff
0x2700: ff 4c 8b 9d 40 fb ff ff 48 8b 85 10 fd ff ff 0f ae f0 8b 8d d8 fe ff ff 48 83 c1 01 4c 69 d1 40
0x2720: 04 00 00 4c 89 d1 48 81 e9 00 01 00 00 4c 01 d0 4c 8b 95 10 fd ff ff 48 89 85 70 fb ff ff 49 01
0x2740: ca 0f ae 38 8b 85 dc fe ff ff 48 83 c0 01 48 69 c8 40 04 00 00 48 89 c8 48 2d 00 01 00 00 48 89
0x2760: 85 48 fb ff ff 48 8b 85 10 fd ff ff 48 01 c8 48 8b 8d 48 fb ff ff 48 89 85 78 fb ff ff 48 8b 85
0x2780: 10 fd ff ff 48 01 c8 48 8b 8d 50 fb ff ff 48 89 85 58 fb ff ff 48 8b 85 78 fb ff ff 0f ae 38 48
0x27a0: 8b 85 58 fb ff ff 0f ae f0 48 83 ec 20 48 89 1c 24 4c 89 5c 24 08 4c 89 54 24 10 48 89 44 24 18
0x27c0: e8 2b 1d 00 00 48 8b bd 60 fb ff ff 48 8b b5 68 fb ff ff 4c 8b 8d 10 fd ff ff 48 83 c4 20 0f ae
0x27e0: f0 8b 85 08 ff ff ff 48 83 c0 01 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48
0x2800: 01 d0 48 89 85 a0 fc ff ff 4c 89 ca 48 01 ca 0f ae 38 8b 85 0c ff ff ff 48 83 c0 01 48 69 c8 40
0x2820: 04 00 00 49 89 c8 49 81 e8 00 01 00 00 4c 89 c8 48 01 c8 48 89 85 a8 fc ff ff 4c 89 c9 4c 01 c1
0x2840: 0f ae 38 8b 85 10 ff ff ff 48 83 c0 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89
0x2860: c8 4c 01 c0 48 89 85 30 fd ff ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 14 ff ff ff 48 83 c0 01 4c 69
0x2880: d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 28 fd ff ff 4d 01 d1 0f
0x28a0: ae 38 0f ae f0 e8 46 14 00 00 48 8b bd 70 fb ff ff 48 8b b5 78 fb ff ff 4c 8b 8d 10 fd ff ff 0f
0x28c0: ae f0 8b 45 b8 48 83 c0 01 48 69 c8 40 04 00 00 48 89 c8 48 2d 00 01 00 00 4c 89 cb 48 01 cb 4c
0x28e0: 89 ca 48 01 c2 0f ae 3b 8b 45 bc 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8 49 81 e8 00 01 00 00
0x2900: 4c 89 c8 48 01 c8 48 89 85 d8 fb ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 45 c0 48 83 c0 01 4c 69 c0
0x2920: 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 f8 fb ff ff 4d 89 c8 4d 01
0x2940: d0 0f ae 38 8b 45 c4 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c
0x2960: 01 d8 48 89 85 00 fc ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 79 13 00 00 48 8b bd 80 fb ff ff 48 8b
0x2980: b5 88 fb ff ff 48 8b 95 90 fb ff ff 48 8b 8d 98 fb ff ff 4c 8b 9d a0 fb ff ff 8a 85 57 fc ff ff
0x29a0: 4c 8b 85 10 fd ff ff 0f ae f0 4d 89 ea 4d 29 f2 0f b6 c0 41 89 c1 4c 89 c8 49 0f af c2 4c 01 f0
0x29c0: 4d 89 f2 4d 29 ea 4d 0f af ca 4d 01 e9 41 c6 04 00 00 4c 89 c0 4c 01 c8 0f ae 38 8b 85 a0 fe ff
0x29e0: ff 48 83 c0 01 4c 69 d0 40 04 00 00 4d 89 d1 49 81 e9 00 01 00 00 4c 89 c0 4c 01 d0 48 89 85 10
0x2a00: fc ff ff 4d 89 c2 4d 01 ca 0f ae 38 8b 85 a4 fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 49 89 c1
0x2a20: 49 81 e9 00 01 00 00 49 01 c0 48 8b 85 a8 fb ff ff 4c 89 85 18 fc ff ff 4c 8b 85 10 fd ff ff 4d
0x2a40: 01 c8 4c 8b 8d 78 fc ff ff 4c 89 85 b0 fb ff ff 4c 8b 85 18 fc ff ff 41 0f ae 38 4c 8b 85 70 fc
0x2a60: ff ff 0f ae f0 48 83 ec 20 48 89 04 24 48 8b 85 b0 fb ff ff 4c 89 5c 24 08 4c 89 54 24 10 48 89
0x2a80: 44 24 18 e8 48 1d 00 00 48 8b bd b8 fb ff ff 48 8b b5 c0 fb ff ff 48 8b 95 c8 fb ff ff 48 8b 8d
0x2aa0: d0 fb ff ff 4c 8b 9d d8 fb ff ff 44 8a 85 57 fc ff ff 48 8b 85 10 fd ff ff 48 83 c4 20 0f ae f0
0x2ac0: 4d 89 ea 4d 29 f2 45 0f b6 c0 45 89 c1 4d 89 c8 4d 0f af c2 4d 01 f0 4d 89 f2 4d 29 ea 4d 0f af
0x2ae0: ca 4d 01 e9 42 c6 04 00 00 49 89 c0 4d 01 c8 41 0f ae 38 44 8b 85 c0 fe ff ff 49 83 c0 01 4d 69
0x2b00: d0 40 04 00 00 4d 89 d1 49 81 e9 00 01 00 00 49 89 c0 4d 01 d0 4c 89 85 20 fc ff ff 49 89 c2 4d
0x2b20: 01 ca 41 0f ae 38 44 8b 85 c4 fe ff ff 49 83 c0 01 4d 69 c8 40 04 00 00 4d 89 c8 49 81 e8 00 01
0x2b40: 00 00 4c 01 c8 4c 8b 8d 78 fc ff ff 48 89 85 28 fc ff ff 48 8b 85 10 fd ff ff 4c 01 c0 4c 8b 85
0x2b60: 28 fc ff ff 41 0f ae 38 4c 8b 85 70 fc ff ff 0f ae f0 48 83 ec 20 48 89 1c 24 4c 89 5c 24 08 4c
0x2b80: 89 54 24 10 48 89 44 24 18 e8 62 1f 00 00 48 8b bd e0 fb ff ff 48 8b b5 e8 fb ff ff 48 8b 95 f0
0x2ba0: fb ff ff 4c 8b 85 f8 fb ff ff 4c 8b 8d 00 fc ff ff 48 8b 85 10 fd ff ff 48 83 c4 20 0f ae f0 8b
0x2bc0: 8d f8 fe ff ff 48 83 c1 01 4c 69 d1 40 04 00 00 4c 89 d1 48 81 e9 00 01 00 00 48 89 c3 4c 01 d3
0x2be0: 49 89 c2 49 01 ca 0f ae 3b 8b 8d fc fe ff ff 48 83 c1 01 48 69 c9 40 04 00 00 49 89 cb 49 81 eb
0x2c00: 00 01 00 00 48 01 c8 48 8b 8d 08 fc ff ff 48 89 85 80 fc ff ff 48 8b 85 10 fd ff ff 4c 01 d8 4c
0x2c20: 8b 9d 80 fc ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 d1 21 00 00 48
0x2c40: 8b bd 10 fc ff ff 48 8b b5 18 fc ff ff 4c 8b 8d 10 fd ff ff 48 83 c4 10 0f ae f0 8b 85 58 ff ff
0x2c60: ff 48 83 c0 01 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48 01 d0 48 89 85 30
0x2c80: fc ff ff 4c 89 ca 48 01 ca 0f ae 38 8b 85 5c ff ff ff 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8
0x2ca0: 49 81 e8 00 01 00 00 4c 89 c8 48 01 c8 48 89 85 38 fc ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 85 60
0x2cc0: ff ff ff 48 83 c0 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89
0x2ce0: 85 90 fc ff ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 64 ff ff ff 48 83 c0 01 4c 69 d8 40 04 00 00 4d
0x2d00: 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 98 fc ff ff 4d 01 d1 0f ae 38 0f ae f0 e8
0x2d20: cc 0f 00 00 48 8b bd 20 fc ff ff 48 8b b5 28 fc ff ff 4c 8b 8d 10 fd ff ff 0f ae f0 8b 45 88 48
0x2d40: 83 c0 01 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48 01 d0 48 89 85 40 fc ff
0x2d60: ff 4c 89 ca 48 01 ca 0f ae 38 8b 45 8c 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8 49 81 e8 00 01
0x2d80: 00 00 4c 89 c8 48 01 c8 48 89 85 48 fc ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 45 90 48 83 c0 01 4c
0x2da0: 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 f8 fc ff ff 4d 89 c8
0x2dc0: 4d 01 d0 0f ae 38 8b 45 94 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89
0x2de0: c8 4c 01 d8 48 89 85 00 fd ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 f7 0e 00 00 48 8b 95 30 fc ff ff
0x2e00: 48 8b 8d 38 fc ff ff 8a 85 d7 fc ff ff 48 8b bd e8 fc ff ff 48 8b b5 f0 fc ff ff 4c 8b 8d 10 fd
0x2e20: ff ff 0f ae f0 4d 89 fa 4d 29 e2 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29
0x2e40: fa 4d 0f af c2 4d 01 f8 41 c6 04 01 00 4c 89 c8 4c 01 c0 0f ae 38 8b 85 70 fe ff ff 48 83 c0 01
0x2e60: 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 40 fd ff ff 4d 89
0x2e80: c8 4d 01 d0 0f ae 38 8b 85 74 fe ff ff 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01
0x2ea0: 00 00 4c 89 c8 4c 01 d8 48 89 85 38 fd ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 f3 21 00 00 48 8b 95
0x2ec0: 40 fc ff ff 48 8b 8d 48 fc ff ff 8a 85 d7 fc ff ff 48 8b bd e8 fc ff ff 48 8b b5 f0 fc ff ff 4c
0x2ee0: 8b 8d 10 fd ff ff 0f ae f0 4d 89 fa 4d 29 e2 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d
0x2f00: 89 e2 4d 29 fa 4d 0f af c2 4d 01 f8 41 c6 04 01 00 4c 89 c8 4c 01 c0 0f ae 38 8b 85 78 fe ff ff
0x2f20: 48 83 c0 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 50 fd
0x2f40: ff ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 7c fe ff ff 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49
0x2f60: 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 48 fd ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 2f 21 00
0x2f80: 00 8a 85 57 fc ff ff 48 8b bd 58 fc ff ff 48 8b b5 60 fc ff ff 48 8b 95 68 fc ff ff 4c 8b 85 70
0x2fa0: fc ff ff 4c 8b 8d 78 fc ff ff 4c 8b 9d 80 fc ff ff 0f ae f0 4c 89 e9 4c 29 f1 0f b6 c0 41 89 c2
0x2fc0: 4c 89 d0 48 0f af c1 48 8b 8d 88 fc ff ff 4c 01 f0 4d 29 ee 4d 0f af d6 4c 8b b5 10 fd ff ff 4d
0x2fe0: 01 ea 41 c6 04 06 00 4c 89 f0 4c 01 d0 0f ae 38 8b 85 e0 fe ff ff 48 83 c0 01 4c 69 d0 40 04 00
0x3000: 00 4d 89 d5 49 81 ed 00 01 00 00 4c 89 f0 4c 01 d0 48 89 85 b0 fc ff ff 4d 89 f2 4d 01 ea 0f ae
0x3020: 38 8b 85 e4 fe ff ff 48 83 c0 01 48 69 c0 40 04 00 00 49 89 c5 49 81 ed 00 01 00 00 49 01 c6 48
0x3040: 8b 85 10 fd ff ff 4c 89 b5 b8 fc ff ff 4c 01 e8 41 0f ae 3e 0f ae f0 48 83 ec 20 48 89 1c 24 4c
0x3060: 89 5c 24 08 4c 89 54 24 10 48 89 44 24 18 e8 7d 1a 00 00 48 8b 95 90 fc ff ff 48 8b 8d 98 fc ff
0x3080: ff 4c 8b 85 a0 fc ff ff 4c 8b 8d a8 fc ff ff 44 8a 95 d7 fc ff ff 48 8b bd e8 fc ff ff 48 8b b5
0x30a0: f0 fc ff ff 48 8b 85 10 fd ff ff 48 83 c4 20 0f ae f0 4c 89 fb 4c 29 e3 45 0f b6 d2 45 89 d3 4d
0x30c0: 89 da 4c 0f af d3 4d 01 e2 4c 89 e3 4c 29 fb 4c 0f af db 4d 01 fb 42 c6 04 10 00 49 89 c2 4d 01
0x30e0: da 41 0f ae 3a 44 8b 95 00 ff ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4c 89 d3 48 81 eb 00 01 00
0x3100: 00 49 89 c3 4d 01 d3 4c 89 9d d8 fc ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 04 ff ff ff 49
0x3120: 83 c3 01 4d 69 f3 40 04 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d e0 fc ff
0x3140: ff 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 c3 21 00 00 48 8b bd
0x3160: b0 fc ff ff 48 8b b5 b8 fc ff ff 4c 8b 8d 10 fd ff ff 48 83 c4 10 0f ae f0 8b 45 c8 48 83 c0 01
0x3180: 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8 48 01 d0 48 89 85 c0 fc ff ff 4c 89
0x31a0: ca 48 01 ca 0f ae 38 8b 45 cc 48 83 c0 01 48 69 c8 40 04 00 00 49 89 c8 49 81 e8 00 01 00 00 4c
0x31c0: 89 c8 48 01 c8 48 89 85 c8 fc ff ff 4c 89 c9 4c 01 c1 0f ae 38 8b 45 d0 48 83 c0 01 4c 69 c0 40
0x31e0: 04 00 00 4c 89 c0 48 2d 00 01 00 00 4c 89 cb 4c 01 c3 4d 89 c8 49 01 c0 0f ae 3b 8b 45 d4 48 83
0x3200: c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 08 fd ff ff
0x3220: 4d 01 d1 0f ae 38 0f ae f0 e8 c2 0a 00 00 48 8b 95 c0 fc ff ff 48 8b 8d c8 fc ff ff 8a 85 d7 fc
0x3240: ff ff 48 8b bd e8 fc ff ff 48 8b b5 f0 fc ff ff 4c 8b 8d 10 fd ff ff 0f ae f0 4d 89 fa 4d 29 e2
0x3260: 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f af c2 4d 01 f8 41 c6 04
0x3280: 01 00 4c 89 c8 4c 01 c0 0f ae 38 8b 85 88 fe ff ff 48 83 c0 01 4c 69 c0 40 04 00 00 4d 89 c2 49
0x32a0: 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 18 fd ff ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 8c fe
0x32c0: ff ff 48 83 c0 01 4c 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85
0x32e0: 20 fd ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 be 1d 00 00 44 8a 95 d7 fc ff ff 48 8b bd d8 fc ff ff
0x3300: 48 8b b5 e0 fc ff ff 48 8b 95 e8 fc ff ff 48 8b 8d f0 fc ff ff 4c 8b 85 f8 fc ff ff 4c 8b 8d 00
0x3320: fd ff ff 4c 8b 9d 08 fd ff ff 48 8b 85 10 fd ff ff 0f ae f0 4d 89 fd 4d 29 e5 45 0f b6 d2 45 89
0x3340: d6 4d 89 f2 4d 0f af d5 4d 01 e2 4d 29 fc 4d 0f af f4 4d 01 fe 42 c6 04 10 00 49 89 c2 4d 01 f2
0x3360: 41 0f ae 3a 44 8b 95 80 fe ff ff 49 83 c2 01 4d 69 d2 40 04 00 00 4d 89 d7 49 81 ef 00 01 00 00
0x3380: 49 89 c6 4d 01 d6 4c 89 b5 80 fd ff ff 49 89 c2 4d 01 fa 41 0f ae 3e 44 8b b5 84 fe ff ff 49 83
0x33a0: c6 01 4d 69 e6 40 04 00 00 4d 89 e7 49 81 ef 00 01 00 00 49 89 c6 4d 01 e6 4c 89 b5 70 fd ff ff
0x33c0: 4c 01 f8 41 0f ae 3e 0f ae f0 48 83 ec 20 48 89 1c 24 4c 89 5c 24 08 4c 89 54 24 10 48 89 44 24
0x33e0: 18 e8 ca 21 00 00 4c 8b 8d 10 fd ff ff 48 8b bd 18 fd ff ff 48 8b b5 20 fd ff ff 48 83 c4 20 0f
0x3400: ae f0 8b 85 18 ff ff ff 48 83 c0 01 48 69 d0 40 04 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 c8
0x3420: 48 01 d0 48 89 85 68 fd ff ff 4c 89 ca 48 01 ca 0f ae 38 8b 85 1c ff ff ff 48 83 c0 01 48 69 c8
0x3440: 40 04 00 00 49 89 c8 49 81 e8 00 01 00 00 4c 89 c8 48 01 c8 48 89 85 58 fd ff ff 4c 89 c9 4c 01
0x3460: c1 0f ae 38 8b 85 20 ff ff ff 48 83 c0 01 4c 69 c0 40 04 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c
0x3480: 89 c8 4c 01 c0 48 89 85 98 fd ff ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 24 ff ff ff 48 83 c0 01 4c
0x34a0: 69 d8 40 04 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 88 fd ff ff 4d 01 d1
0x34c0: 0f ae 38 0f ae f0 e8 25 08 00 00 48 8b bd 28 fd ff ff 0f ae f0 e8 c6 02 00 00 48 8b bd 30 fd ff
0x34e0: ff 48 3d b5 00 00 00 0f 92 c0 88 85 a5 fd ff ff e8 ab 02 00 00 48 8b bd 38 fd ff ff 48 89 c1 8a
0x3500: 85 a5 fd ff ff 48 81 f9 b5 00 00 00 0f 92 c3 30 c3 80 f3 ff e8 87 02 00 00 48 8b bd 40 fd ff ff
0x3520: 48 3d b5 00 00 00 0f 92 c0 88 85 a6 fd ff ff e8 6c 02 00 00 48 8b bd 48 fd ff ff 48 89 c1 8a 85
0x3540: a6 fd ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 c1 80 f1 ff 88 8d a4 fd ff ff 88 d8 08 c8 88 85 67
0x3560: fd ff ff e8 38 02 00 00 48 8b bd 50 fd ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 a7 fd ff ff e8 1d
0x3580: 02 00 00 48 8b bd 58 fd ff ff 8a 8d a7 fd ff ff 48 89 c2 8a 85 67 fd ff ff 48 81 fa b5 00 00 00
0x35a0: 41 0f 92 c5 41 30 cd 41 80 f5 ff 44 08 e8 88 85 7f fd ff ff e8 e7 01 00 00 48 8b bd 68 fd ff ff
0x35c0: 48 3d b5 00 00 00 0f 92 c0 88 85 a8 fd ff ff e8 cc 01 00 00 48 8b bd 70 fd ff ff 8a 8d a8 fd ff
0x35e0: ff 48 89 c2 8a 85 7f fd ff ff 48 81 fa b5 00 00 00 41 0f 92 c4 41 30 cc 41 80 f4 ff 44 08 e0 88
0x3600: 85 97 fd ff ff e8 96 01 00 00 48 8b bd 80 fd ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 a9 fd ff ff
0x3620: e8 7b 01 00 00 48 8b bd 88 fd ff ff 8a 8d a9 fd ff ff 48 89 c2 8a 85 97 fd ff ff 48 81 fa b5 00
0x3640: 00 00 41 0f 92 c7 41 30 cf 41 80 f7 ff 44 08 f8 88 85 ab fd ff ff e8 45 01 00 00 48 8b bd 98 fd
0x3660: ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 aa fd ff ff e8 2a 01 00 00 8a 8d a4 fd ff ff 4c 8b 9d d8
0x3680: fd ff ff 8a 95 a5 fd ff ff 44 8a 95 a6 fd ff ff 44 8a 8d a7 fd ff ff 44 8a 85 a8 fd ff ff 40 8a
0x36a0: bd a9 fd ff ff 40 8a b5 aa fd ff ff 49 89 c6 8a 85 ab fd ff ff 49 81 fe b5 00 00 00 41 0f 92 c6
0x36c0: 41 30 f6 41 80 f6 ff 44 08 f0 80 e3 01 80 e1 01 d0 e1 08 cb 48 8b 8d d0 fd ff ff 41 80 e5 01 41
0x36e0: c0 e5 02 44 08 eb 41 80 e4 01 41 c0 e4 03 44 08 e3 41 80 e7 01 41 c0 e7 04 44 08 fb 41 80 e6 01
0x3700: 41 c0 e6 05 44 08 f3 41 88 1b 80 e2 01 41 80 e2 01 41 d0 e2 44 08 d2 41 80 e1 01 41 c0 e1 02 44
0x3720: 08 ca 41 80 e0 01 41 c0 e0 03 44 08 c2 40 80 e7 01 40 c0 e7 04 40 08 fa 40 80 e6 01 40 c0 e6 05
0x3740: 40 08 f2 88 11 24 01 0f b6 c0 48 8d 65 d8 5b 41 5c 41 5d 41 5e 41 5f 5d c3

== F1  start 0x3770  length 32 bytes ==
0x3770: 48 c7 c1 99 3a 00 00 48 c7 c0 02 40 00 00 48 c7 c2 04 2d 00 00 66 f7 f1 66 f7 f1 48 01 14 24 c3

== F2  start 0x37a0  length 40 bytes ==
0x37a0: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0x37c0: 24 f8 48 8b 44 24 f8 c3

== F3  start 0x37e0  length 652 bytes ==
0x37e0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 70 ff ff ff
0x3800: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 45 8a 94 1a
0x3820: 00 01 00 00 4d 8d 14 3f 47 8a 94 02 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94 0a 00 01 00 00 4d
0x3840: 8d 14 3e 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 45 8a 94 1a 00 01 00 00 4d 8d 14 36 47 8a
0x3860: 94 02 00 01 00 00
0x3866: [byte 90 repeated 512 times]
0x3a66: 5b 41 5e 41 5f c3

== F4  start 0x3a80  length 606 bytes ==
0x3a80: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 d0 fc ff ff
0x3aa0: 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00
0x3ac0: 45 8a 94 3b 00 01 00 00 45 8a 94 37 00 01 00 00 45 8a 94 3e 00 01 00 00
0x3ad8: [byte 90 repeated 512 times]
0x3cd8: 5b 41 5e 41 5f c3

== F5  start 0x3cf0  length 572 bytes ==
0x3cf0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 6e fa ff ff 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01
0x3d10: 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00 45 8a 94 3b 00 01 00 00
0x3d2a: [byte 90 repeated 512 times]
0x3f2a: 5b c3

== F6  start 0x3f40  length 841 bytes ==
0x3f40: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x3f60: 8b 7c 24 38 4c 8b 74 24 30 e8 02 f8 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x3f80: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x3fa0: 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47
0x3fc0: 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 fa 47
0x3fe0: 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d
0x4000: 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 4d 01 fa
0x4020: 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01
0x4040: f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d
0x4060: 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0x407f: [byte 90 repeated 512 times]
0x427f: 5b 41 5c 41 5d 41 5e 41 5f c3

== F7  start 0x42a0  length 576 bytes ==
0x42a0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 be f4 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x42c0: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 47 8a 94 0b 00 01 00 00 45 8a 94 33 00 01 00 00
0x42de: [byte 90 repeated 512 times]
0x44de: 5b c3

== F8  start 0x44f0  length 707 bytes ==
0x44f0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x4510: 8b 7c 24 38 4c 8b 74 24 30 e8 52 f2 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x4530: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00
0x4550: 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 47 8a 94 3a 00 01
0x4570: 00 00 4d 8d 54 35 00 45 8a 94 1a 00 01 00 00 4f 8d 14 1c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 4d
0x4590: 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 47 8a 94 02 00 01 00 00
0x45a9: [byte 90 repeated 512 times]
0x47a9: 5b 41 5c 41 5d 41 5e 41 5f c3

== F9  start 0x47d0  length 777 bytes ==
0x47d0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x47f0: 8b 7c 24 38 4c 8b 74 24 30 e8 72 ef ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x4810: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 0d 00 47 8a 94 1a 00 01 00 00 4d 8d 54 3d 00
0x4830: 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d
0x4850: 54 35 00 47 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00
0x4870: 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01
0x4890: da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 49
0x48b0: 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00
0x48cf: [byte 90 repeated 512 times]
0x4acf: 5b 41 5c 41 5d 41 5e 41 5f c3

== F10  start 0x4af0  length 777 bytes ==
0x4af0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x4b10: 8b 7c 24 38 4c 8b 74 24 30 e8 52 ec ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x4b30: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 0d 00 47 8a 94 1a 00 01 00 00 4d 8d 54 3d 00
0x4b50: 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d
0x4b70: 54 35 00 47 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00
0x4b90: 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01
0x4bb0: da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 49
0x4bd0: 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0x4bef: [byte 90 repeated 512 times]
0x4def: 5b 41 5c 41 5d 41 5e 41 5f c3

== F11  start 0x4e10  length 646 bytes ==
0x4e10: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 40 e9 ff ff
0x4e30: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4f 8d 14 0f 45 8a 94 1a
0x4e50: 00 01 00 00 4d 8d 14 37 45 8a 94 1a 00 01 00 00 4d 8d 14 37 47 8a 94 0a 00 01 00 00 4f 8d 14 06
0x4e70: 47 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 02 00 01 00 00
0x4e90: [byte 90 repeated 512 times]
0x5090: 5b 41 5e 41 5f c3

== F12  start 0x50b0  length 596 bytes ==
0x50b0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 ae e6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x50d0: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 4c 8d 14 33 47 8a 94 0a 00 01 00 00 4d 8d 14 3b 47 8a
0x50f0: 94 0a 00 01 00 00 4d 8d 14 33 47 8a 94 02 00 01 00 00
0x5102: [byte 90 repeated 512 times]
0x5302: 5b c3

== F13  start 0x5320  length 636 bytes ==
0x5320: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 30 e4 ff ff
0x5340: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 4d 01 da 47
0x5360: 8a 94 0a 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94 02 00 01 00 00 45 8a 94 1e 00 01 00 00 4d 8d
0x5380: 14 3e 47 8a 94 02 00 01 00 00 4d 8d 14 36 47 8a 94 0a 00 01 00 00
0x5396: [byte 90 repeated 512 times]
0x5596: 5b 41 5e 41 5f c3

== F14  start 0x55b0  length 682 bytes ==
0x55b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x55d0: 8b 7c 24 38 4c 8b 74 24 30 e8 92 e1 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x55f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x5610: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 1c 47 8a 94 3a 00 01 00 00
0x5630: 4f 8d 14 04 47 8a 94 32 00 01 00 00 4f 8d 14 0c 45 8a 94 1a 00 01 00 00 45 8a 94 3c 00 01 00 00
0x5650: [byte 90 repeated 512 times]
0x5850: 5b 41 5c 41 5d 41 5e 41 5f c3
```

### source.txt

```
Language: Verilog

   1  module v0 (
   2      input [3:0] v1, 
   3      input [3:0] v2,
   4      input [5:0] v3,
   5      output [5:0] v4,  
   6  );
   7    wire v5;  
   8    wire v6;  
   9    wire v7;  
  10    wire v8;  
  11    wire v9;   
  12    wire v10;  
  13    wire [3:0] v11;
  14    wire [3:0] v12;
  15    wire [3:0] v13;
  16    wire [3:0] v14;
  17    wire [3:0] v15;
  18    wire [3:0] v16;
  19    wire [3:0] v17;
  20    wire [3:0] v18;
  21    wire [3:0] v19;
  22    wire [3:0] v20;
  23    wire [3:0] v21;
  24    wire v22;
  25  
  26    assign v5 = v3[0];
  27    assign v6 = v3[1];
  28    assign v7 = v3[2];
  29    assign v8 = v3[3];
  30    assign v9  = v3[4];
  31    assign v10 = v3[5];
  32  
  33    assign v11 = v5 ? 4'b0 : v1;
  34  
  35    assign v12 = ~v11;
  36    assign v13 = v6 ? v12 : v11;
  37  
  38    assign v14 = v7 ? 4'b0 : v2;
  39  
  40    assign v15 = ~v14;
  41    assign v16 = v8 ? v15 : v14;
  42  
  43    assign v17 = v13 & v16;
  44  
  45    assign v18 = v13 + v16;
  46  
  47    assign v19 = v9 ? v18 : v17;
  48  
  49    assign v21 = v10 ? ~v19 : v19;
  50  
  51    assign v4[3:0] = v21;
  52  
  53    assign v22 = |v21;
  54    assign v4[4] = ~v22;
  55  
  56    assign v4[5] = v21[3];
  57  endmodule
```

