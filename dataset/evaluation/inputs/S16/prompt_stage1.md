You are analyzing one low-level program function. Sample ID: S16.

Information provided: BINARY + DISASSEMBLY: the machine-code bytes in hexadecimal and their x86-64 disassembly.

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
  "sample_id": "S16",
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

### disassembly.txt

```
== F0  start 0x1000  length 10073 bytes ==
0x1000: push rbp
0x1001: mov rbp, rsp
0x1004: push r15
0x1006: push r14
0x1008: push r13
0x100a: push r12
0x100c: push rbx
0x100d: sub rsp, 0x5f8
0x1014: mov qword ptr [rbp - 0x248], rdi
0x101b: mov qword ptr [rbp - 0x240], rsi
0x1022: mov qword ptr [rbp - 0x238], rdx
0x1029: mov qword ptr [rbp - 0x230], rcx
0x1030: mov qword ptr [rbp - 0x228], r8
0x1037: call import:rand
0x103c: mov dword ptr [rbp - 0x21c], eax
0x1042: xor eax, eax
0x1044: mov dword ptr [rbp - 0x220], eax
0x104a: mov ecx, dword ptr [rbp - 0x220]
0x1050: movsxd rax, ecx
0x1053: mov dword ptr [rbp + rax*4 - 0x218], ecx
0x105a: add ecx, 1
0x105d: xor eax, eax
0x105f: cmp ecx, 0x7c
0x1062: mov dword ptr [rbp - 0x220], ecx
0x1068: mov dword ptr [rbp - 0x24c], eax
0x106e: jne 0x104a
0x1074: mov edx, dword ptr [rbp - 0x24c]
0x107a: mov dword ptr [rbp - 0x254], edx
0x1080: mov eax, dword ptr [rbp - 0x21c]
0x1086: mov dword ptr [rbp - 0x250], eax
0x108c: mov ecx, 0x7c
0x1091: sub ecx, edx
0x1093: xor edx, edx
0x1095: div ecx
0x1097: mov eax, dword ptr [rbp - 0x254]
0x109d: mov esi, edx
0x109f: mov edx, dword ptr [rbp - 0x250]
0x10a5: mov ecx, eax
0x10a7: add ecx, esi
0x10a9: imul edx, edx, 0x19660d
0x10af: add edx, 0x3c6ef35f
0x10b5: mov dword ptr [rbp - 0x21c], edx
0x10bb: movsxd rdx, eax
0x10be: mov esi, dword ptr [rbp + rdx*4 - 0x218]
0x10c5: movsxd rdx, ecx
0x10c8: mov edx, dword ptr [rbp + rdx*4 - 0x218]
0x10cf: movsxd rcx, ecx
0x10d2: mov dword ptr [rbp + rcx*4 - 0x218], esi
0x10d9: movsxd rcx, eax
0x10dc: mov dword ptr [rbp + rcx*4 - 0x218], edx
0x10e3: add eax, 1
0x10e6: cmp eax, 0x7b
0x10e9: mov dword ptr [rbp - 0x24c], eax
0x10ef: jne 0x1074
0x10f5: mov r8, qword ptr [rbp - 0x238]
0x10fc: mov rcx, qword ptr [rbp - 0x248]
0x1103: mov rax, rsp
0x1106: add rax, -0x21340
0x110c: mov qword ptr [rbp - 0x2f0], rax
0x1113: mov rsp, rax
0x1116: mov dl, byte ptr [r8]
0x1119: shr dl, 1
0x111b: and dl, 1
0x111e: mov byte ptr [rbp - 0x619], dl
0x1124: mov esi, dword ptr [rbp - 0x1c0]
0x112a: add rsi, 1
0x112e: imul r11, rsi, 0x440
0x1135: mov qword ptr [rbp - 0x618], r11
0x113c: mov rdi, rax
0x113f: add rdi, r11
0x1142: mov qword ptr [rbp - 0x608], rdi
0x1149: mov esi, dword ptr [rbp - 0x1bc]
0x114f: add rsi, 1
0x1153: imul r10, rsi, 0x440
0x115a: mov qword ptr [rbp - 0x5e8], r10
0x1161: mov rsi, rax
0x1164: add rsi, r10
0x1167: mov qword ptr [rbp - 0x600], rsi
0x116e: mov rbx, r10
0x1171: sub rbx, r11
0x1174: movzx edx, dl
0x1177: mov r9d, edx
0x117a: mov rdx, r9
0x117d: imul rdx, rbx
0x1181: add rdx, r11
0x1184: sub r11, r10
0x1187: imul r9, r11
0x118b: add r9, r10
0x118e: mov byte ptr [rax + rdx], 0
0x1192: mov rdx, rax
0x1195: add rdx, r9
0x1198: clflush byte ptr [rdx]
0x119b: mov r9b, byte ptr [rcx]
0x119e: and r9b, 1
0x11a2: mov ecx, dword ptr [rbp - 0x208]
0x11a8: add rcx, 1
0x11ac: imul rbx, rcx, 0x440
0x11b3: mov rdx, rax
0x11b6: add rdx, rbx
0x11b9: mov ecx, dword ptr [rbp - 0x204]
0x11bf: add rcx, 1
0x11c3: imul r11, rcx, 0x440
0x11ca: mov rcx, rax
0x11cd: add rcx, r11
0x11d0: mov r14, r11
0x11d3: sub r14, rbx
0x11d6: movzx r9d, r9b
0x11da: mov r10d, r9d
0x11dd: mov r9, r10
0x11e0: imul r9, r14
0x11e4: add r9, rbx
0x11e7: sub rbx, r11
0x11ea: imul r10, rbx
0x11ee: add r10, r11
0x11f1: mov byte ptr [rax + r9], 0
0x11f6: mov r9, rax
0x11f9: add r9, r10
0x11fc: clflush byte ptr [r9]
0x1200: mov r10b, byte ptr [r8]
0x1203: and r10b, 1
0x1207: mov byte ptr [rbp - 0x5c1], r10b
0x120e: mov r8d, dword ptr [rbp - 0x1c8]
0x1215: add r8, 1
0x1219: imul rbx, r8, 0x440
0x1220: mov qword ptr [rbp - 0x610], rbx
0x1227: mov r8, rax
0x122a: add r8, rbx
0x122d: mov qword ptr [rbp - 0x5f8], r8
0x1234: mov r9d, dword ptr [rbp - 0x1c4]
0x123b: add r9, 1
0x123f: imul r13, r9, 0x440
0x1246: mov r9, rax
0x1249: add r9, r13
0x124c: mov qword ptr [rbp - 0x5f0], r9
0x1253: mov r14, r13
0x1256: sub r14, rbx
0x1259: movzx r10d, r10b
0x125d: mov r11d, r10d
0x1260: mov r10, r11
0x1263: imul r10, r14
0x1267: add r10, rbx
0x126a: sub rbx, r13
0x126d: imul r11, rbx
0x1271: add r11, r13
0x1274: mov byte ptr [rax + r10], 0
0x1279: mov r10, rax
0x127c: add r10, r11
0x127f: clflush byte ptr [r10]
0x1283: mov r10d, dword ptr [rbp - 0x168]
0x128a: add r10, 1
0x128e: imul r10, r10, 0x440
0x1295: mov rbx, r10
0x1298: sub rbx, 0x100
0x129f: mov r11, rax
0x12a2: add r11, r10
0x12a5: mov qword ptr [rbp - 0x580], r11
0x12ac: mov r10, rax
0x12af: add r10, rbx
0x12b2: clflush byte ptr [r11]
0x12b6: mov r11d, dword ptr [rbp - 0x164]
0x12bd: add r11, 1
0x12c1: imul r14, r11, 0x440
0x12c8: mov rbx, r14
0x12cb: sub rbx, 0x100
0x12d2: mov r11, rax
0x12d5: add r11, r14
0x12d8: mov qword ptr [rbp - 0x578], r11
0x12df: add rax, rbx
0x12e2: clflush byte ptr [r11]
0x12e6: mfence
0x12e9: sub rsp, 0x10
0x12ed: mov qword ptr [rsp], r10
0x12f1: mov qword ptr [rsp + 8], rax
0x12f6: call F3
0x12fb: mov rcx, qword ptr [rbp - 0x240]
0x1302: mov rax, qword ptr [rbp - 0x238]
0x1309: mov r11, qword ptr [rbp - 0x2f0]
0x1310: add rsp, 0x10
0x1314: mfence
0x1317: mov dl, byte ptr [rax]
0x1319: shr dl, 3
0x131c: and dl, 1
0x131f: mov byte ptr [rbp - 0x5b2], dl
0x1325: mov esi, dword ptr [rbp - 0x1b0]
0x132b: add rsi, 1
0x132f: imul r12, rsi, 0x440
0x1336: mov rdi, r11
0x1339: add rdi, r12
0x133c: mov qword ptr [rbp - 0x5b0], rdi
0x1343: mov esi, dword ptr [rbp - 0x1ac]
0x1349: add rsi, 1
0x134d: imul r15, rsi, 0x440
0x1354: mov rsi, r11
0x1357: add rsi, r15
0x135a: mov qword ptr [rbp - 0x5a8], rsi
0x1361: mov r8, r15
0x1364: sub r8, r12
0x1367: movzx edx, dl
0x136a: mov esi, edx
0x136c: mov rdx, rsi
0x136f: imul rdx, r8
0x1373: add rdx, r12
0x1376: mov r8, r12
0x1379: sub r8, r15
0x137c: imul rsi, r8
0x1380: add rsi, r15
0x1383: mov byte ptr [r11 + rdx], 0
0x1388: mov rdx, r11
0x138b: add rdx, rsi
0x138e: clflush byte ptr [rdx]
0x1391: mov sil, byte ptr [rcx]
0x1394: and sil, 1
0x1398: mov ecx, dword ptr [rbp - 0x1e8]
0x139e: add rcx, 1
0x13a2: imul r10, rcx, 0x440
0x13a9: mov rdx, r11
0x13ac: add rdx, r10
0x13af: mov ecx, dword ptr [rbp - 0x1e4]
0x13b5: add rcx, 1
0x13b9: imul r9, rcx, 0x440
0x13c0: mov rcx, r11
0x13c3: add rcx, r9
0x13c6: mov rbx, r9
0x13c9: sub rbx, r10
0x13cc: movzx esi, sil
0x13d0: mov r8d, esi
0x13d3: mov rsi, r8
0x13d6: imul rsi, rbx
0x13da: add rsi, r10
0x13dd: sub r10, r9
0x13e0: imul r8, r10
0x13e4: add r8, r9
0x13e7: mov byte ptr [r11 + rsi], 0
0x13ec: mov rsi, r11
0x13ef: add rsi, r8
0x13f2: clflush byte ptr [rsi]
0x13f5: mov al, byte ptr [rax]
0x13f7: shr al, 2
0x13fa: and al, 1
0x13fc: mov byte ptr [rbp - 0x5b1], al
0x1402: mov esi, dword ptr [rbp - 0x1b8]
0x1408: add rsi, 1
0x140c: imul r14, rsi, 0x440
0x1413: mov r8, r11
0x1416: add r8, r14
0x1419: mov qword ptr [rbp - 0x5a0], r8
0x1420: mov esi, dword ptr [rbp - 0x1b4]
0x1426: add rsi, 1
0x142a: imul rbx, rsi, 0x440
0x1431: mov r9, r11
0x1434: add r9, rbx
0x1437: mov qword ptr [rbp - 0x598], r9
0x143e: mov r10, rbx
0x1441: sub r10, r14
0x1444: movzx eax, al
0x1447: mov esi, eax
0x1449: mov rax, rsi
0x144c: imul rax, r10
0x1450: add rax, r14
0x1453: mov r10, r14
0x1456: sub r10, rbx
0x1459: imul rsi, r10
0x145d: add rsi, rbx
0x1460: mov byte ptr [r11 + rax], 0
0x1465: mov rax, r11
0x1468: add rax, rsi
0x146b: clflush byte ptr [rax]
0x146e: mov eax, dword ptr [rbp - 0x170]
0x1474: add rax, 1
0x1478: imul r10, rax, 0x440
0x147f: mov rsi, r10
0x1482: sub rsi, 0x100
0x1489: mov rax, r11
0x148c: add rax, r10
0x148f: mov qword ptr [rbp - 0x590], rax
0x1496: mov r10, r11
0x1499: add r10, rsi
0x149c: clflush byte ptr [rax]
0x149f: mov eax, dword ptr [rbp - 0x16c]
0x14a5: add rax, 1
0x14a9: imul rax, rax, 0x440
0x14b0: mov rsi, rax
0x14b3: sub rsi, 0x100
0x14ba: add r11, rax
0x14bd: mov rax, qword ptr [rbp - 0x2f0]
0x14c4: mov qword ptr [rbp - 0x588], r11
0x14cb: add rax, rsi
0x14ce: mov rsi, qword ptr [rbp - 0x5a8]
0x14d5: clflush byte ptr [r11]
0x14d9: mfence
0x14dc: sub rsp, 0x10
0x14e0: mov qword ptr [rsp], r10
0x14e4: mov qword ptr [rsp + 8], rax
0x14e9: call F3
0x14ee: mov cl, byte ptr [rbp - 0x619]
0x14f4: mov rdi, qword ptr [rbp - 0x618]
0x14fb: mov rsi, qword ptr [rbp - 0x5e8]
0x1502: mov rax, qword ptr [rbp - 0x248]
0x1509: mov r10, qword ptr [rbp - 0x610]
0x1510: mov r11, qword ptr [rbp - 0x2f0]
0x1517: add rsp, 0x10
0x151b: mfence
0x151e: mov r8, rsi
0x1521: sub r8, rdi
0x1524: movzx ecx, cl
0x1527: mov edx, ecx
0x1529: mov rcx, rdx
0x152c: imul rcx, r8
0x1530: add rcx, rdi
0x1533: sub rdi, rsi
0x1536: imul rdx, rdi
0x153a: add rdx, rsi
0x153d: mov byte ptr [r11 + rcx], 0
0x1542: mov rcx, r11
0x1545: add rcx, rdx
0x1548: clflush byte ptr [rcx]
0x154b: mov sil, byte ptr [rax]
0x154e: shr sil, 1
0x1551: and sil, 1
0x1555: mov eax, dword ptr [rbp - 0x200]
0x155b: add rax, 1
0x155f: imul r8, rax, 0x440
0x1566: mov rdx, r11
0x1569: add rdx, r8
0x156c: mov eax, dword ptr [rbp - 0x1fc]
0x1572: add rax, 1
0x1576: imul rax, rax, 0x440
0x157d: mov rcx, r11
0x1580: add rcx, rax
0x1583: mov r9, rax
0x1586: sub r9, r8
0x1589: movzx esi, sil
0x158d: mov edi, esi
0x158f: mov rsi, rdi
0x1592: imul rsi, r9
0x1596: mov r9, qword ptr [rbp - 0x5f0]
0x159d: add rsi, r8
0x15a0: sub r8, rax
0x15a3: imul rdi, r8
0x15a7: mov r8, qword ptr [rbp - 0x5f8]
0x15ae: add rdi, rax
0x15b1: mov al, byte ptr [rbp - 0x5c1]
0x15b7: mov byte ptr [r11 + rsi], 0
0x15bc: mov rsi, r11
0x15bf: add rsi, rdi
0x15c2: clflush byte ptr [rsi]
0x15c5: mov rdi, r13
0x15c8: sub rdi, r10
0x15cb: movzx eax, al
0x15ce: mov esi, eax
0x15d0: mov rax, rsi
0x15d3: imul rax, rdi
0x15d7: mov rdi, qword ptr [rbp - 0x608]
0x15de: add rax, r10
0x15e1: sub r10, r13
0x15e4: imul rsi, r10
0x15e8: add rsi, r13
0x15eb: mov byte ptr [r11 + rax], 0
0x15f0: mov rax, r11
0x15f3: add rax, rsi
0x15f6: clflush byte ptr [rax]
0x15f9: mov eax, dword ptr [rbp - 0x150]
0x15ff: add rax, 1
0x1603: imul r10, rax, 0x440
0x160a: mov rsi, r10
0x160d: sub rsi, 0x100
0x1614: mov rax, r11
0x1617: add rax, r10
0x161a: mov qword ptr [rbp - 0x560], rax
0x1621: mov r10, r11
0x1624: add r10, rsi
0x1627: clflush byte ptr [rax]
0x162a: mov eax, dword ptr [rbp - 0x14c]
0x1630: add rax, 1
0x1634: imul rax, rax, 0x440
0x163b: mov rsi, rax
0x163e: sub rsi, 0x100
0x1645: add r11, rax
0x1648: mov rax, qword ptr [rbp - 0x2f0]
0x164f: mov qword ptr [rbp - 0x558], r11
0x1656: add rax, rsi
0x1659: mov rsi, qword ptr [rbp - 0x600]
0x1660: clflush byte ptr [r11]
0x1664: mfence
0x1667: sub rsp, 0x10
0x166b: mov qword ptr [rsp], r10
0x166f: mov qword ptr [rsp + 8], rax
0x1674: call F3
0x1679: mov cl, byte ptr [rbp - 0x5b2]
0x167f: mov rax, qword ptr [rbp - 0x240]
0x1686: mov r9, qword ptr [rbp - 0x598]
0x168d: mov r11, qword ptr [rbp - 0x2f0]
0x1694: add rsp, 0x10
0x1698: mfence
0x169b: mov rsi, r15
0x169e: sub rsi, r12
0x16a1: movzx ecx, cl
0x16a4: mov edx, ecx
0x16a6: mov rcx, rdx
0x16a9: imul rcx, rsi
0x16ad: add rcx, r12
0x16b0: mov rsi, r12
0x16b3: sub rsi, r15
0x16b6: imul rdx, rsi
0x16ba: add rdx, r15
0x16bd: mov byte ptr [r11 + rcx], 0
0x16c2: mov rcx, r11
0x16c5: add rcx, rdx
0x16c8: clflush byte ptr [rcx]
0x16cb: mov sil, byte ptr [rax]
0x16ce: shr sil, 1
0x16d1: and sil, 1
0x16d5: mov eax, dword ptr [rbp - 0x1e0]
0x16db: add rax, 1
0x16df: imul rdi, rax, 0x440
0x16e6: mov rdx, r11
0x16e9: add rdx, rdi
0x16ec: mov eax, dword ptr [rbp - 0x1dc]
0x16f2: add rax, 1
0x16f6: imul rax, rax, 0x440
0x16fd: mov rcx, r11
0x1700: add rcx, rax
0x1703: mov r8, rax
0x1706: sub r8, rdi
0x1709: movzx esi, sil
0x170d: mov r10d, esi
0x1710: mov rsi, r10
0x1713: imul rsi, r8
0x1717: mov r8, qword ptr [rbp - 0x5a0]
0x171e: add rsi, rdi
0x1721: sub rdi, rax
0x1724: imul r10, rdi
0x1728: mov rdi, qword ptr [rbp - 0x5b0]
0x172f: add r10, rax
0x1732: mov al, byte ptr [rbp - 0x5b1]
0x1738: mov byte ptr [r11 + rsi], 0
0x173d: mov rsi, r11
0x1740: add rsi, r10
0x1743: clflush byte ptr [rsi]
0x1746: mov r10, rbx
0x1749: sub r10, r14
0x174c: movzx eax, al
0x174f: mov esi, eax
0x1751: mov rax, rsi
0x1754: imul rax, r10
0x1758: add rax, r14
0x175b: mov r10, r14
0x175e: sub r10, rbx
0x1761: imul rsi, r10
0x1765: add rsi, rbx
0x1768: mov byte ptr [r11 + rax], 0
0x176d: mov rax, r11
0x1770: add rax, rsi
0x1773: clflush byte ptr [rax]
0x1776: mov eax, dword ptr [rbp - 0x158]
0x177c: add rax, 1
0x1780: imul r10, rax, 0x440
0x1787: mov rsi, r10
0x178a: sub rsi, 0x100
0x1791: mov rax, r11
0x1794: add rax, r10
0x1797: mov qword ptr [rbp - 0x570], rax
0x179e: mov r10, r11
0x17a1: add r10, rsi
0x17a4: clflush byte ptr [rax]
0x17a7: mov eax, dword ptr [rbp - 0x154]
0x17ad: add rax, 1
0x17b1: imul rax, rax, 0x440
0x17b8: mov rsi, rax
0x17bb: sub rsi, 0x100
0x17c2: add r11, rax
0x17c5: mov rax, qword ptr [rbp - 0x2f0]
0x17cc: mov qword ptr [rbp - 0x568], r11
0x17d3: add rax, rsi
0x17d6: mov rsi, qword ptr [rbp - 0x5a8]
0x17dd: clflush byte ptr [r11]
0x17e1: mfence
0x17e4: sub rsp, 0x10
0x17e8: mov qword ptr [rsp], r10
0x17ec: mov qword ptr [rsp + 8], rax
0x17f1: call F3
0x17f6: mov cl, byte ptr [rbp - 0x619]
0x17fc: mov rdi, qword ptr [rbp - 0x618]
0x1803: mov rsi, qword ptr [rbp - 0x5e8]
0x180a: mov rax, qword ptr [rbp - 0x248]
0x1811: mov r10, qword ptr [rbp - 0x610]
0x1818: mov r11, qword ptr [rbp - 0x2f0]
0x181f: add rsp, 0x10
0x1823: mfence
0x1826: mov r8, rsi
0x1829: sub r8, rdi
0x182c: movzx ecx, cl
0x182f: mov edx, ecx
0x1831: mov rcx, rdx
0x1834: imul rcx, r8
0x1838: add rcx, rdi
0x183b: sub rdi, rsi
0x183e: imul rdx, rdi
0x1842: add rdx, rsi
0x1845: mov byte ptr [r11 + rcx], 0
0x184a: mov rcx, r11
0x184d: add rcx, rdx
0x1850: clflush byte ptr [rcx]
0x1853: mov sil, byte ptr [rax]
0x1856: shr sil, 2
0x185a: and sil, 1
0x185e: mov eax, dword ptr [rbp - 0x1f8]
0x1864: add rax, 1
0x1868: imul r8, rax, 0x440
0x186f: mov rdx, r11
0x1872: add rdx, r8
0x1875: mov eax, dword ptr [rbp - 0x1f4]
0x187b: add rax, 1
0x187f: imul rax, rax, 0x440
0x1886: mov rcx, r11
0x1889: add rcx, rax
0x188c: mov r9, rax
0x188f: sub r9, r8
0x1892: movzx esi, sil
0x1896: mov edi, esi
0x1898: mov rsi, rdi
0x189b: imul rsi, r9
0x189f: mov r9, qword ptr [rbp - 0x5f0]
0x18a6: add rsi, r8
0x18a9: sub r8, rax
0x18ac: imul rdi, r8
0x18b0: mov r8, qword ptr [rbp - 0x5f8]
0x18b7: add rdi, rax
0x18ba: mov al, byte ptr [rbp - 0x5c1]
0x18c0: mov byte ptr [r11 + rsi], 0
0x18c5: mov rsi, r11
0x18c8: add rsi, rdi
0x18cb: clflush byte ptr [rsi]
0x18ce: mov rdi, r13
0x18d1: sub rdi, r10
0x18d4: movzx eax, al
0x18d7: mov esi, eax
0x18d9: mov rax, rsi
0x18dc: imul rax, rdi
0x18e0: mov rdi, qword ptr [rbp - 0x608]
0x18e7: add rax, r10
0x18ea: sub r10, r13
0x18ed: imul rsi, r10
0x18f1: add rsi, r13
0x18f4: mov byte ptr [r11 + rax], 0
0x18f9: mov rax, r11
0x18fc: add rax, rsi
0x18ff: clflush byte ptr [rax]
0x1902: mov eax, dword ptr [rbp - 0x130]
0x1908: add rax, 1
0x190c: imul r10, rax, 0x440
0x1913: mov rsi, r10
0x1916: sub rsi, 0x100
0x191d: mov rax, r11
0x1920: add rax, r10
0x1923: mov qword ptr [rbp - 0x540], rax
0x192a: mov r10, r11
0x192d: add r10, rsi
0x1930: clflush byte ptr [rax]
0x1933: mov eax, dword ptr [rbp - 0x12c]
0x1939: add rax, 1
0x193d: imul rax, rax, 0x440
0x1944: mov rsi, rax
0x1947: sub rsi, 0x100
0x194e: add r11, rax
0x1951: mov rax, qword ptr [rbp - 0x2f0]
0x1958: mov qword ptr [rbp - 0x538], r11
0x195f: add rax, rsi
0x1962: mov rsi, qword ptr [rbp - 0x600]
0x1969: clflush byte ptr [r11]
0x196d: mfence
0x1970: sub rsp, 0x10
0x1974: mov qword ptr [rsp], r10
0x1978: mov qword ptr [rsp + 8], rax
0x197d: call F3
0x1982: mov cl, byte ptr [rbp - 0x5b2]
0x1988: mov rax, qword ptr [rbp - 0x240]
0x198f: mov r9, qword ptr [rbp - 0x598]
0x1996: mov r11, qword ptr [rbp - 0x2f0]
0x199d: add rsp, 0x10
0x19a1: mfence
0x19a4: mov rsi, r15
0x19a7: sub rsi, r12
0x19aa: movzx ecx, cl
0x19ad: mov edx, ecx
0x19af: mov rcx, rdx
0x19b2: imul rcx, rsi
0x19b6: add rcx, r12
0x19b9: mov rsi, r12
0x19bc: sub rsi, r15
0x19bf: imul rdx, rsi
0x19c3: add rdx, r15
0x19c6: mov byte ptr [r11 + rcx], 0
0x19cb: mov rcx, r11
0x19ce: add rcx, rdx
0x19d1: clflush byte ptr [rcx]
0x19d4: mov sil, byte ptr [rax]
0x19d7: shr sil, 2
0x19db: and sil, 1
0x19df: mov eax, dword ptr [rbp - 0x1d8]
0x19e5: add rax, 1
0x19e9: imul rdi, rax, 0x440
0x19f0: mov rdx, r11
0x19f3: add rdx, rdi
0x19f6: mov eax, dword ptr [rbp - 0x1d4]
0x19fc: add rax, 1
0x1a00: imul rax, rax, 0x440
0x1a07: mov rcx, r11
0x1a0a: add rcx, rax
0x1a0d: mov r8, rax
0x1a10: sub r8, rdi
0x1a13: movzx esi, sil
0x1a17: mov r10d, esi
0x1a1a: mov rsi, r10
0x1a1d: imul rsi, r8
0x1a21: mov r8, qword ptr [rbp - 0x5a0]
0x1a28: add rsi, rdi
0x1a2b: sub rdi, rax
0x1a2e: imul r10, rdi
0x1a32: mov rdi, qword ptr [rbp - 0x5b0]
0x1a39: add r10, rax
0x1a3c: mov al, byte ptr [rbp - 0x5b1]
0x1a42: mov byte ptr [r11 + rsi], 0
0x1a47: mov rsi, r11
0x1a4a: add rsi, r10
0x1a4d: clflush byte ptr [rsi]
0x1a50: mov r10, rbx
0x1a53: sub r10, r14
0x1a56: movzx eax, al
0x1a59: mov esi, eax
0x1a5b: mov rax, rsi
0x1a5e: imul rax, r10
0x1a62: add rax, r14
0x1a65: mov r10, r14
0x1a68: sub r10, rbx
0x1a6b: imul rsi, r10
0x1a6f: add rsi, rbx
0x1a72: mov byte ptr [r11 + rax], 0
0x1a77: mov rax, r11
0x1a7a: add rax, rsi
0x1a7d: clflush byte ptr [rax]
0x1a80: mov eax, dword ptr [rbp - 0x138]
0x1a86: add rax, 1
0x1a8a: imul r10, rax, 0x440
0x1a91: mov rsi, r10
0x1a94: sub rsi, 0x100
0x1a9b: mov rax, r11
0x1a9e: add rax, r10
0x1aa1: mov qword ptr [rbp - 0x550], rax
0x1aa8: mov r10, r11
0x1aab: add r10, rsi
0x1aae: clflush byte ptr [rax]
0x1ab1: mov eax, dword ptr [rbp - 0x134]
0x1ab7: add rax, 1
0x1abb: imul rax, rax, 0x440
0x1ac2: mov rsi, rax
0x1ac5: sub rsi, 0x100
0x1acc: add r11, rax
0x1acf: mov rax, qword ptr [rbp - 0x2f0]
0x1ad6: mov qword ptr [rbp - 0x548], r11
0x1add: add rax, rsi
0x1ae0: mov rsi, qword ptr [rbp - 0x5a8]
0x1ae7: clflush byte ptr [r11]
0x1aeb: mfence
0x1aee: sub rsp, 0x10
0x1af2: mov qword ptr [rsp], r10
0x1af6: mov qword ptr [rsp + 8], rax
0x1afb: call F3
0x1b00: mov dl, byte ptr [rbp - 0x619]
0x1b06: mov rcx, qword ptr [rbp - 0x618]
0x1b0d: mov rax, qword ptr [rbp - 0x5e8]
0x1b14: mov r11, qword ptr [rbp - 0x610]
0x1b1b: mov rdi, qword ptr [rbp - 0x608]
0x1b22: mov rsi, qword ptr [rbp - 0x600]
0x1b29: mov r8, qword ptr [rbp - 0x5f8]
0x1b30: mov r9, qword ptr [rbp - 0x5f0]
0x1b37: add rsp, 0x10
0x1b3b: mfence
0x1b3e: sub rax, rcx
0x1b41: movzx edx, dl
0x1b44: mov r10d, edx
0x1b47: mov rdx, r10
0x1b4a: imul rdx, rax
0x1b4e: mov rax, qword ptr [rbp - 0x5e8]
0x1b55: add rdx, rcx
0x1b58: sub rcx, rax
0x1b5b: imul r10, rcx
0x1b5f: mov rcx, qword ptr [rbp - 0x2f0]
0x1b66: add r10, rax
0x1b69: mov rax, qword ptr [rbp - 0x248]
0x1b70: mov byte ptr [rcx + rdx], 0
0x1b74: mov rdx, rcx
0x1b77: add rdx, r10
0x1b7a: clflush byte ptr [rdx]
0x1b7d: mov al, byte ptr [rax]
0x1b7f: shr al, 3
0x1b82: and al, 1
0x1b84: mov edx, dword ptr [rbp - 0x1f0]
0x1b8a: add rdx, 1
0x1b8e: imul r10, rdx, 0x440
0x1b95: mov qword ptr [rbp - 0x5d8], r10
0x1b9c: mov rdx, rcx
0x1b9f: add rdx, r10
0x1ba2: mov r10d, dword ptr [rbp - 0x1ec]
0x1ba9: add r10, 1
0x1bad: imul r10, r10, 0x440
0x1bb4: mov qword ptr [rbp - 0x5e0], r10
0x1bbb: add rcx, r10
0x1bbe: mov r10, qword ptr [rbp - 0x5d8]
0x1bc5: mov qword ptr [rbp - 0x5c0], rcx
0x1bcc: mov rcx, qword ptr [rbp - 0x5e0]
0x1bd3: sub rcx, r10
0x1bd6: movzx eax, al
0x1bd9: mov r10d, eax
0x1bdc: mov rax, r10
0x1bdf: imul rax, rcx
0x1be3: mov rcx, qword ptr [rbp - 0x5d8]
0x1bea: add rax, rcx
0x1bed: mov rcx, qword ptr [rbp - 0x5e0]
0x1bf4: mov qword ptr [rbp - 0x5d0], rax
0x1bfb: mov rax, qword ptr [rbp - 0x5d8]
0x1c02: sub rax, rcx
0x1c05: imul r10, rax
0x1c09: mov rax, qword ptr [rbp - 0x5d0]
0x1c10: add r10, rcx
0x1c13: mov rcx, qword ptr [rbp - 0x2f0]
0x1c1a: mov byte ptr [rcx + rax], 0
0x1c1e: mov al, byte ptr [rbp - 0x5c1]
0x1c24: add rcx, r10
0x1c27: clflush byte ptr [rcx]
0x1c2a: mov rcx, r13
0x1c2d: sub rcx, r11
0x1c30: movzx eax, al
0x1c33: mov r10d, eax
0x1c36: mov rax, r10
0x1c39: imul rax, rcx
0x1c3d: mov rcx, qword ptr [rbp - 0x5c0]
0x1c44: add rax, r11
0x1c47: sub r11, r13
0x1c4a: imul r10, r11
0x1c4e: mov r11, qword ptr [rbp - 0x2f0]
0x1c55: add r10, r13
0x1c58: mov byte ptr [r11 + rax], 0
0x1c5d: mov rax, r11
0x1c60: add rax, r10
0x1c63: clflush byte ptr [rax]
0x1c66: mov eax, dword ptr [rbp - 0x110]
0x1c6c: add rax, 1
0x1c70: imul r10, rax, 0x440
0x1c77: mov r13, r10
0x1c7a: sub r13, 0x100
0x1c81: mov rax, r11
0x1c84: add rax, r10
0x1c87: mov qword ptr [rbp - 0x398], rax
0x1c8e: mov r10, r11
0x1c91: add r10, r13
0x1c94: clflush byte ptr [rax]
0x1c97: mov eax, dword ptr [rbp - 0x10c]
0x1c9d: add rax, 1
0x1ca1: imul rax, rax, 0x440
0x1ca8: mov r13, rax
0x1cab: sub r13, 0x100
0x1cb2: add r11, rax
0x1cb5: mov rax, qword ptr [rbp - 0x2f0]
0x1cbc: mov qword ptr [rbp - 0x378], r11
0x1cc3: add rax, r13
0x1cc6: clflush byte ptr [r11]
0x1cca: mfence
0x1ccd: sub rsp, 0x10
0x1cd1: mov qword ptr [rsp], r10
0x1cd5: mov qword ptr [rsp + 8], rax
0x1cda: call F3
0x1cdf: mov dl, byte ptr [rbp - 0x5b2]
0x1ce5: mov rax, qword ptr [rbp - 0x240]
0x1cec: mov r10b, byte ptr [rbp - 0x5b1]
0x1cf3: mov rdi, qword ptr [rbp - 0x5b0]
0x1cfa: mov rsi, qword ptr [rbp - 0x5a8]
0x1d01: mov r8, qword ptr [rbp - 0x5a0]
0x1d08: mov r9, qword ptr [rbp - 0x598]
0x1d0f: mov rcx, qword ptr [rbp - 0x2f0]
0x1d16: add rsp, 0x10
0x1d1a: mfence
0x1d1d: mov r13, r15
0x1d20: sub r13, r12
0x1d23: movzx edx, dl
0x1d26: mov r11d, edx
0x1d29: mov rdx, r11
0x1d2c: imul rdx, r13
0x1d30: add rdx, r12
0x1d33: sub r12, r15
0x1d36: imul r11, r12
0x1d3a: add r11, r15
0x1d3d: mov byte ptr [rcx + rdx], 0
0x1d41: mov rdx, rcx
0x1d44: add rdx, r11
0x1d47: clflush byte ptr [rdx]
0x1d4a: mov r11b, byte ptr [rax]
0x1d4d: shr r11b, 3
0x1d51: and r11b, 1
0x1d55: mov eax, dword ptr [rbp - 0x1d0]
0x1d5b: add rax, 1
0x1d5f: imul r13, rax, 0x440
0x1d66: mov rdx, rcx
0x1d69: add rdx, r13
0x1d6c: mov eax, dword ptr [rbp - 0x1cc]
0x1d72: add rax, 1
0x1d76: imul r12, rax, 0x440
0x1d7d: add rcx, r12
0x1d80: mov rax, r12
0x1d83: sub rax, r13
0x1d86: movzx r11d, r11b
0x1d8a: mov r15d, r11d
0x1d8d: mov r11, r15
0x1d90: imul r11, rax
0x1d94: mov rax, qword ptr [rbp - 0x2f0]
0x1d9b: add r11, r13
0x1d9e: sub r13, r12
0x1da1: imul r15, r13
0x1da5: add r15, r12
0x1da8: mov byte ptr [rax + r11], 0
0x1dad: mov r11, rax
0x1db0: add r11, r15
0x1db3: clflush byte ptr [r11]
0x1db7: mov r15, rbx
0x1dba: sub r15, r14
0x1dbd: movzx r10d, r10b
0x1dc1: mov r11d, r10d
0x1dc4: mov r10, r11
0x1dc7: imul r10, r15
0x1dcb: add r10, r14
0x1dce: sub r14, rbx
0x1dd1: imul r11, r14
0x1dd5: add r11, rbx
0x1dd8: mov byte ptr [rax + r10], 0
0x1ddd: mov r10, rax
0x1de0: add r10, r11
0x1de3: clflush byte ptr [r10]
0x1de7: mov r10d, dword ptr [rbp - 0x118]
0x1dee: add r10, 1
0x1df2: imul r10, r10, 0x440
0x1df9: mov rbx, r10
0x1dfc: sub rbx, 0x100
0x1e03: mov r11, rax
0x1e06: add r11, r10
0x1e09: mov qword ptr [rbp - 0x3a8], r11
0x1e10: mov r10, rax
0x1e13: add r10, rbx
0x1e16: clflush byte ptr [r11]
0x1e1a: mov r11d, dword ptr [rbp - 0x114]
0x1e21: add r11, 1
0x1e25: imul r14, r11, 0x440
0x1e2c: mov rbx, r14
0x1e2f: sub rbx, 0x100
0x1e36: mov r11, rax
0x1e39: add r11, r14
0x1e3c: mov qword ptr [rbp - 0x3a0], r11
0x1e43: add rax, rbx
0x1e46: clflush byte ptr [r11]
0x1e4a: mfence
0x1e4d: sub rsp, 0x10
0x1e51: mov qword ptr [rsp], r10
0x1e55: mov qword ptr [rsp + 8], rax
0x1e5a: call F3
0x1e5f: mov rdi, qword ptr [rbp - 0x590]
0x1e66: mov rsi, qword ptr [rbp - 0x588]
0x1e6d: mov rax, qword ptr [rbp - 0x2f0]
0x1e74: add rsp, 0x10
0x1e78: mfence
0x1e7b: mov ecx, dword ptr [rbp - 0xd8]
0x1e81: add rcx, 1
0x1e85: imul rdx, rcx, 0x440
0x1e8c: mov r8, rdx
0x1e8f: sub r8, 0x100
0x1e96: mov rcx, rax
0x1e99: add rcx, rdx
0x1e9c: mov qword ptr [rbp - 0x530], rcx
0x1ea3: mov rdx, rax
0x1ea6: add rdx, r8
0x1ea9: clflush byte ptr [rcx]
0x1eac: mov ecx, dword ptr [rbp - 0xd4]
0x1eb2: add rcx, 1
0x1eb6: imul rcx, rcx, 0x440
0x1ebd: mov r9, rcx
0x1ec0: sub r9, 0x100
0x1ec7: mov r8, rax
0x1eca: add r8, rcx
0x1ecd: mov qword ptr [rbp - 0x528], r8
0x1ed4: mov rcx, rax
0x1ed7: add rcx, r9
0x1eda: clflush byte ptr [r8]
0x1ede: mov r8d, dword ptr [rbp - 0xd0]
0x1ee5: add r8, 1
0x1ee9: imul r8, r8, 0x440
0x1ef0: mov r10, r8
0x1ef3: sub r10, 0x100
0x1efa: mov r9, rax
0x1efd: add r9, r8
0x1f00: mov qword ptr [rbp - 0x508], r9
0x1f07: mov r8, rax
0x1f0a: add r8, r10
0x1f0d: clflush byte ptr [r9]
0x1f11: mov r9d, dword ptr [rbp - 0xcc]
0x1f18: add r9, 1
0x1f1c: imul r9, r9, 0x440
0x1f23: mov r11, r9
0x1f26: sub r11, 0x100
0x1f2d: mov r10, rax
0x1f30: add r10, r9
0x1f33: mov qword ptr [rbp - 0x500], r10
0x1f3a: mov r9, rax
0x1f3d: add r9, r11
0x1f40: clflush byte ptr [r10]
0x1f44: mov r10d, dword ptr [rbp - 0xc8]
0x1f4b: add r10, 1
0x1f4f: imul r10, r10, 0x440
0x1f56: mov rbx, r10
0x1f59: sub rbx, 0x100
0x1f60: mov r11, rax
0x1f63: add r11, r10
0x1f66: mov qword ptr [rbp - 0x4e8], r11
0x1f6d: mov r10, rax
0x1f70: add r10, rbx
0x1f73: clflush byte ptr [r11]
0x1f77: mov r11d, dword ptr [rbp - 0xc4]
0x1f7e: add r11, 1
0x1f82: imul r14, r11, 0x440
0x1f89: mov rbx, r14
0x1f8c: sub rbx, 0x100
0x1f93: mov r11, rax
0x1f96: add r11, r14
0x1f99: mov qword ptr [rbp - 0x4e0], r11
0x1fa0: add rax, rbx
0x1fa3: clflush byte ptr [r11]
0x1fa7: mfence
0x1faa: sub rsp, 0x10
0x1fae: mov qword ptr [rsp], r10
0x1fb2: mov qword ptr [rsp + 8], rax
0x1fb7: call F4
0x1fbc: mov rdi, qword ptr [rbp - 0x580]
0x1fc3: mov rsi, qword ptr [rbp - 0x578]
0x1fca: mov rax, qword ptr [rbp - 0x2f0]
0x1fd1: add rsp, 0x10
0x1fd5: mfence
0x1fd8: mov ecx, dword ptr [rbp - 0xc0]
0x1fde: add rcx, 1
0x1fe2: imul rdx, rcx, 0x440
0x1fe9: mov r8, rdx
0x1fec: sub r8, 0x100
0x1ff3: mov rcx, rax
0x1ff6: add rcx, rdx
0x1ff9: mov qword ptr [rbp - 0x520], rcx
0x2000: mov rdx, rax
0x2003: add rdx, r8
0x2006: clflush byte ptr [rcx]
0x2009: mov ecx, dword ptr [rbp - 0xbc]
0x200f: add rcx, 1
0x2013: imul rcx, rcx, 0x440
0x201a: mov r9, rcx
0x201d: sub r9, 0x100
0x2024: mov r8, rax
0x2027: add r8, rcx
0x202a: mov qword ptr [rbp - 0x518], r8
0x2031: mov rcx, rax
0x2034: add rcx, r9
0x2037: clflush byte ptr [r8]
0x203b: mov r8d, dword ptr [rbp - 0xb8]
0x2042: add r8, 1
0x2046: imul r8, r8, 0x440
0x204d: mov r10, r8
0x2050: sub r10, 0x100
0x2057: mov r9, rax
0x205a: add r9, r8
0x205d: mov qword ptr [rbp - 0x4f8], r9
0x2064: mov r8, rax
0x2067: add r8, r10
0x206a: clflush byte ptr [r9]
0x206e: mov r9d, dword ptr [rbp - 0xb4]
0x2075: add r9, 1
0x2079: imul r9, r9, 0x440
0x2080: mov r11, r9
0x2083: sub r11, 0x100
0x208a: mov r10, rax
0x208d: add r10, r9
0x2090: mov qword ptr [rbp - 0x4f0], r10
0x2097: mov r9, rax
0x209a: add r9, r11
0x209d: clflush byte ptr [r10]
0x20a1: mov r10d, dword ptr [rbp - 0xb0]
0x20a8: add r10, 1
0x20ac: imul r10, r10, 0x440
0x20b3: mov rbx, r10
0x20b6: sub rbx, 0x100
0x20bd: mov r11, rax
0x20c0: add r11, r10
0x20c3: mov qword ptr [rbp - 0x4d8], r11
0x20ca: mov r10, rax
0x20cd: add r10, rbx
0x20d0: clflush byte ptr [r11]
0x20d4: mov r11d, dword ptr [rbp - 0xac]
0x20db: add r11, 1
0x20df: imul r14, r11, 0x440
0x20e6: mov rbx, r14
0x20e9: sub rbx, 0x100
0x20f0: mov r11, rax
0x20f3: add r11, r14
0x20f6: mov qword ptr [rbp - 0x4b0], r11
0x20fd: add rax, rbx
0x2100: clflush byte ptr [r11]
0x2104: mfence
0x2107: sub rsp, 0x10
0x210b: mov qword ptr [rsp], r10
0x210f: mov qword ptr [rsp + 8], rax
0x2114: call F4
0x2119: mov rdi, qword ptr [rbp - 0x570]
0x2120: mov rsi, qword ptr [rbp - 0x568]
0x2127: mov r9, qword ptr [rbp - 0x2f0]
0x212e: add rsp, 0x10
0x2132: mfence
0x2135: mov eax, dword ptr [rbp - 0x98]
0x213b: add rax, 1
0x213f: imul rdx, rax, 0x440
0x2146: mov rcx, rdx
0x2149: sub rcx, 0x100
0x2150: mov rax, r9
0x2153: add rax, rdx
0x2156: mov qword ptr [rbp - 0x480], rax
0x215d: mov rdx, r9
0x2160: add rdx, rcx
0x2163: clflush byte ptr [rax]
0x2166: mov eax, dword ptr [rbp - 0x94]
0x216c: add rax, 1
0x2170: imul rcx, rax, 0x440
0x2177: mov r8, rcx
0x217a: sub r8, 0x100
0x2181: mov rax, r9
0x2184: add rax, rcx
0x2187: mov qword ptr [rbp - 0x478], rax
0x218e: mov rcx, r9
0x2191: add rcx, r8
0x2194: clflush byte ptr [rax]
0x2197: mov eax, dword ptr [rbp - 0x90]
0x219d: add rax, 1
0x21a1: imul r8, rax, 0x440
0x21a8: mov r10, r8
0x21ab: sub r10, 0x100
0x21b2: mov rax, r9
0x21b5: add rax, r8
0x21b8: mov qword ptr [rbp - 0x4d0], rax
0x21bf: mov r8, r9
0x21c2: add r8, r10
0x21c5: clflush byte ptr [rax]
0x21c8: mov eax, dword ptr [rbp - 0x8c]
0x21ce: add rax, 1
0x21d2: imul r11, rax, 0x440
0x21d9: mov r10, r11
0x21dc: sub r10, 0x100
0x21e3: mov rax, r9
0x21e6: add rax, r11
0x21e9: mov qword ptr [rbp - 0x4c8], rax
0x21f0: add r9, r10
0x21f3: clflush byte ptr [rax]
0x21f6: mfence
0x21f9: call F5
0x21fe: mov rdi, qword ptr [rbp - 0x560]
0x2205: mov rsi, qword ptr [rbp - 0x558]
0x220c: mov r9, qword ptr [rbp - 0x2f0]
0x2213: mfence
0x2216: mov eax, dword ptr [rbp - 0x88]
0x221c: add rax, 1
0x2220: imul rdx, rax, 0x440
0x2227: mov rcx, rdx
0x222a: sub rcx, 0x100
0x2231: mov rax, r9
0x2234: add rax, rdx
0x2237: mov qword ptr [rbp - 0x470], rax
0x223e: mov rdx, r9
0x2241: add rdx, rcx
0x2244: clflush byte ptr [rax]
0x2247: mov eax, dword ptr [rbp - 0x84]
0x224d: add rax, 1
0x2251: imul rcx, rax, 0x440
0x2258: mov r8, rcx
0x225b: sub r8, 0x100
0x2262: mov rax, r9
0x2265: add rax, rcx
0x2268: mov qword ptr [rbp - 0x468], rax
0x226f: mov rcx, r9
0x2272: add rcx, r8
0x2275: clflush byte ptr [rax]
0x2278: mov eax, dword ptr [rbp - 0x80]
0x227b: add rax, 1
0x227f: imul r8, rax, 0x440
0x2286: mov rax, r8
0x2289: sub rax, 0x100
0x228f: mov rbx, r9
0x2292: add rbx, r8
0x2295: mov r8, r9
0x2298: add r8, rax
0x229b: clflush byte ptr [rbx]
0x229e: mov eax, dword ptr [rbp - 0x7c]
0x22a1: add rax, 1
0x22a5: imul r11, rax, 0x440
0x22ac: mov r10, r11
0x22af: sub r10, 0x100
0x22b6: mov rax, r9
0x22b9: add rax, r11
0x22bc: mov qword ptr [rbp - 0x4c0], rax
0x22c3: add r9, r10
0x22c6: clflush byte ptr [rax]
0x22c9: mfence
0x22cc: call F5
0x22d1: mov rdi, qword ptr [rbp - 0x550]
0x22d8: mov rsi, qword ptr [rbp - 0x548]
0x22df: mov r9, qword ptr [rbp - 0x2f0]
0x22e6: mfence
0x22e9: mov eax, dword ptr [rbp - 0x68]
0x22ec: add rax, 1
0x22f0: imul rdx, rax, 0x440
0x22f7: mov rcx, rdx
0x22fa: sub rcx, 0x100
0x2301: mov rax, r9
0x2304: add rax, rdx
0x2307: mov qword ptr [rbp - 0x448], rax
0x230e: mov rdx, r9
0x2311: add rdx, rcx
0x2314: clflush byte ptr [rax]
0x2317: mov eax, dword ptr [rbp - 0x64]
0x231a: add rax, 1
0x231e: imul rcx, rax, 0x440
0x2325: mov r8, rcx
0x2328: sub r8, 0x100
0x232f: mov rax, r9
0x2332: add rax, rcx
0x2335: mov qword ptr [rbp - 0x440], rax
0x233c: mov rcx, r9
0x233f: add rcx, r8
0x2342: clflush byte ptr [rax]
0x2345: mov eax, dword ptr [rbp - 0x60]
0x2348: add rax, 1
0x234c: imul r8, rax, 0x440
0x2353: mov r10, r8
0x2356: sub r10, 0x100
0x235d: mov rax, r9
0x2360: add rax, r8
0x2363: mov qword ptr [rbp - 0x420], rax
0x236a: mov r8, r9
0x236d: add r8, r10
0x2370: clflush byte ptr [rax]
0x2373: mov eax, dword ptr [rbp - 0x5c]
0x2376: add rax, 1
0x237a: imul r11, rax, 0x440
0x2381: mov r10, r11
0x2384: sub r10, 0x100
0x238b: mov rax, r9
0x238e: add rax, r11
0x2391: mov qword ptr [rbp - 0x418], rax
0x2398: add r9, r10
0x239b: clflush byte ptr [rax]
0x239e: mfence
0x23a1: call F5
0x23a6: mov rdi, qword ptr [rbp - 0x540]
0x23ad: mov rsi, qword ptr [rbp - 0x538]
0x23b4: mov r9, qword ptr [rbp - 0x2f0]
0x23bb: mfence
0x23be: mov eax, dword ptr [rbp - 0x58]
0x23c1: add rax, 1
0x23c5: imul rdx, rax, 0x440
0x23cc: mov rcx, rdx
0x23cf: sub rcx, 0x100
0x23d6: mov rax, r9
0x23d9: add rax, rdx
0x23dc: mov qword ptr [rbp - 0x438], rax
0x23e3: mov rdx, r9
0x23e6: add rdx, rcx
0x23e9: clflush byte ptr [rax]
0x23ec: mov eax, dword ptr [rbp - 0x54]
0x23ef: add rax, 1
0x23f3: imul rcx, rax, 0x440
0x23fa: mov r8, rcx
0x23fd: sub r8, 0x100
0x2404: mov rax, r9
0x2407: add rax, rcx
0x240a: mov qword ptr [rbp - 0x430], rax
0x2411: mov rcx, r9
0x2414: add rcx, r8
0x2417: clflush byte ptr [rax]
0x241a: mov eax, dword ptr [rbp - 0x50]
0x241d: add rax, 1
0x2421: imul r8, rax, 0x440
0x2428: mov r10, r8
0x242b: sub r10, 0x100
0x2432: mov rax, r9
0x2435: add rax, r8
0x2438: mov qword ptr [rbp - 0x410], rax
0x243f: mov r8, r9
0x2442: add r8, r10
0x2445: clflush byte ptr [rax]
0x2448: mov eax, dword ptr [rbp - 0x4c]
0x244b: add rax, 1
0x244f: imul r11, rax, 0x440
0x2456: mov r10, r11
0x2459: sub r10, 0x100
0x2460: mov rax, r9
0x2463: add rax, r11
0x2466: mov qword ptr [rbp - 0x3f8], rax
0x246d: add r9, r10
0x2470: clflush byte ptr [rax]
0x2473: mfence
0x2476: call F5
0x247b: mov rdx, qword ptr [rbp - 0x238]
0x2482: mov r8, qword ptr [rbp - 0x530]
0x2489: mov r9, qword ptr [rbp - 0x528]
0x2490: mov rax, qword ptr [rbp - 0x520]
0x2497: mov r11, qword ptr [rbp - 0x518]
0x249e: mov rcx, qword ptr [rbp - 0x2f0]
0x24a5: mfence
0x24a8: mov sil, byte ptr [rdx]
0x24ab: shr sil, 5
0x24af: and sil, 1
0x24b3: mov byte ptr [rbp - 0x329], sil
0x24ba: mov edi, dword ptr [rbp - 0x1a0]
0x24c0: add rdi, 1
0x24c4: imul r12, rdi, 0x440
0x24cb: mov rdi, rcx
0x24ce: add rdi, r12
0x24d1: mov qword ptr [rbp - 0x318], rdi
0x24d8: mov r10d, dword ptr [rbp - 0x19c]
0x24df: add r10, 1
0x24e3: imul r15, r10, 0x440
0x24ea: mov r10, rcx
0x24ed: add r10, r15
0x24f0: mov qword ptr [rbp - 0x310], r10
0x24f7: mov r14, r15
0x24fa: sub r14, r12
0x24fd: movzx esi, sil
0x2501: mov r10d, esi
0x2504: mov rsi, r10
0x2507: imul rsi, r14
0x250b: add rsi, r12
0x250e: mov r14, r12
0x2511: sub r14, r15
0x2514: imul r10, r14
0x2518: add r10, r15
0x251b: mov byte ptr [rcx + rsi], 0
0x251f: mov rsi, rcx
0x2522: add rsi, r10
0x2525: clflush byte ptr [rsi]
0x2528: mov dl, byte ptr [rdx]
0x252a: shr dl, 4
0x252d: and dl, 1
0x2530: mov byte ptr [rbp - 0x3a9], dl
0x2536: mov esi, dword ptr [rbp - 0x1a8]
0x253c: add rsi, 1
0x2540: imul r14, rsi, 0x440
0x2547: mov rsi, rcx
0x254a: add rsi, r14
0x254d: mov qword ptr [rbp - 0x390], rsi
0x2554: mov esi, dword ptr [rbp - 0x1a4]
0x255a: add rsi, 1
0x255e: imul r13, rsi, 0x440
0x2565: mov rsi, rcx
0x2568: add rsi, r13
0x256b: mov qword ptr [rbp - 0x388], rsi
0x2572: mov r10, r13
0x2575: sub r10, r14
0x2578: movzx edx, dl
0x257b: mov esi, edx
0x257d: mov rdx, rsi
0x2580: imul rdx, r10
0x2584: add rdx, r14
0x2587: mov r10, r14
0x258a: sub r10, r13
0x258d: imul rsi, r10
0x2591: add rsi, r13
0x2594: mov byte ptr [rcx + rdx], 0
0x2598: mov rdx, rcx
0x259b: add rdx, rsi
0x259e: clflush byte ptr [rdx]
0x25a1: mov edx, dword ptr [rbp - 0x198]
0x25a7: add rdx, 1
0x25ab: imul r10, rdx, 0x440
0x25b2: mov rsi, r10
0x25b5: sub rsi, 0x100
0x25bc: mov rdx, rcx
0x25bf: add rdx, r10
0x25c2: mov qword ptr [rbp - 0x4a0], rdx
0x25c9: mov r10, rcx
0x25cc: add r10, rsi
0x25cf: clflush byte ptr [rdx]
0x25d2: mov edx, dword ptr [rbp - 0x194]
0x25d8: add rdx, 1
0x25dc: imul rsi, rdx, 0x440
0x25e3: mov rdx, rsi
0x25e6: sub rdx, 0x100
0x25ed: add rcx, rsi
0x25f0: mov rsi, qword ptr [rbp - 0x310]
0x25f7: mov qword ptr [rbp - 0x498], rcx
0x25fe: mov rcx, qword ptr [rbp - 0x2f0]
0x2605: add rcx, rdx
0x2608: mov rdx, qword ptr [rbp - 0x390]
0x260f: mov qword ptr [rbp - 0x510], rcx
0x2616: mov rcx, qword ptr [rbp - 0x498]
0x261d: clflush byte ptr [rcx]
0x2620: mov rcx, qword ptr [rbp - 0x388]
0x2627: mfence
0x262a: sub rsp, 0x20
0x262e: mov qword ptr [rsp], rax
0x2632: mov rax, qword ptr [rbp - 0x510]
0x2639: mov qword ptr [rsp + 8], r11
0x263e: mov qword ptr [rsp + 0x10], r10
0x2643: mov qword ptr [rsp + 0x18], rax
0x2648: call F6
0x264d: mov rdi, qword ptr [rbp - 0x508]
0x2654: mov rsi, qword ptr [rbp - 0x500]
0x265b: mov rdx, qword ptr [rbp - 0x4f8]
0x2662: mov rcx, qword ptr [rbp - 0x4f0]
0x2669: mov r9, qword ptr [rbp - 0x2f0]
0x2670: add rsp, 0x20
0x2674: mfence
0x2677: mov eax, dword ptr [rbp - 0x148]
0x267d: add rax, 1
0x2681: imul r8, rax, 0x440
0x2688: mov r10, r8
0x268b: sub r10, 0x100
0x2692: mov rax, r9
0x2695: add rax, r8
0x2698: mov qword ptr [rbp - 0x458], rax
0x269f: mov r8, r9
0x26a2: add r8, r10
0x26a5: clflush byte ptr [rax]
0x26a8: mov eax, dword ptr [rbp - 0x144]
0x26ae: add rax, 1
0x26b2: imul r11, rax, 0x440
0x26b9: mov r10, r11
0x26bc: sub r10, 0x100
0x26c3: mov rax, r9
0x26c6: add rax, r11
0x26c9: mov qword ptr [rbp - 0x460], rax
0x26d0: add r9, r10
0x26d3: clflush byte ptr [rax]
0x26d6: mfence
0x26d9: call F7
0x26de: mov rdi, qword ptr [rbp - 0x4e8]
0x26e5: mov rsi, qword ptr [rbp - 0x4e0]
0x26ec: mov rdx, qword ptr [rbp - 0x4d8]
0x26f3: mov r8, qword ptr [rbp - 0x4d0]
0x26fa: mov r9, qword ptr [rbp - 0x4c8]
0x2701: mov r11, qword ptr [rbp - 0x4c0]
0x2708: mov rax, qword ptr [rbp - 0x2f0]
0x270f: mfence
0x2712: mov ecx, dword ptr [rbp - 0x128]
0x2718: add rcx, 1
0x271c: imul r10, rcx, 0x440
0x2723: mov rcx, r10
0x2726: sub rcx, 0x100
0x272d: add rax, r10
0x2730: mov r10, qword ptr [rbp - 0x2f0]
0x2737: mov qword ptr [rbp - 0x490], rax
0x273e: add r10, rcx
0x2741: clflush byte ptr [rax]
0x2744: mov eax, dword ptr [rbp - 0x124]
0x274a: add rax, 1
0x274e: imul rcx, rax, 0x440
0x2755: mov rax, rcx
0x2758: sub rax, 0x100
0x275e: mov qword ptr [rbp - 0x4b8], rax
0x2765: mov rax, qword ptr [rbp - 0x2f0]
0x276c: add rax, rcx
0x276f: mov rcx, qword ptr [rbp - 0x4b8]
0x2776: mov qword ptr [rbp - 0x488], rax
0x277d: mov rax, qword ptr [rbp - 0x2f0]
0x2784: add rax, rcx
0x2787: mov rcx, qword ptr [rbp - 0x4b0]
0x278e: mov qword ptr [rbp - 0x4a8], rax
0x2795: mov rax, qword ptr [rbp - 0x488]
0x279c: clflush byte ptr [rax]
0x279f: mov rax, qword ptr [rbp - 0x4a8]
0x27a6: mfence
0x27a9: sub rsp, 0x20
0x27ad: mov qword ptr [rsp], rbx
0x27b1: mov qword ptr [rsp + 8], r11
0x27b6: mov qword ptr [rsp + 0x10], r10
0x27bb: mov qword ptr [rsp + 0x18], rax
0x27c0: call F8
0x27c5: mov rdi, qword ptr [rbp - 0x4a0]
0x27cc: mov rsi, qword ptr [rbp - 0x498]
0x27d3: mov r9, qword ptr [rbp - 0x2f0]
0x27da: add rsp, 0x20
0x27de: mfence
0x27e1: mov eax, dword ptr [rbp - 0xf8]
0x27e7: add rax, 1
0x27eb: imul rdx, rax, 0x440
0x27f2: mov rcx, rdx
0x27f5: sub rcx, 0x100
0x27fc: mov rax, r9
0x27ff: add rax, rdx
0x2802: mov qword ptr [rbp - 0x360], rax
0x2809: mov rdx, r9
0x280c: add rdx, rcx
0x280f: clflush byte ptr [rax]
0x2812: mov eax, dword ptr [rbp - 0xf4]
0x2818: add rax, 1
0x281c: imul rcx, rax, 0x440
0x2823: mov r8, rcx
0x2826: sub r8, 0x100
0x282d: mov rax, r9
0x2830: add rax, rcx
0x2833: mov qword ptr [rbp - 0x358], rax
0x283a: mov rcx, r9
0x283d: add rcx, r8
0x2840: clflush byte ptr [rax]
0x2843: mov eax, dword ptr [rbp - 0xf0]
0x2849: add rax, 1
0x284d: imul r8, rax, 0x440
0x2854: mov r10, r8
0x2857: sub r10, 0x100
0x285e: mov rax, r9
0x2861: add rax, r8
0x2864: mov qword ptr [rbp - 0x2d0], rax
0x286b: mov r8, r9
0x286e: add r8, r10
0x2871: clflush byte ptr [rax]
0x2874: mov eax, dword ptr [rbp - 0xec]
0x287a: add rax, 1
0x287e: imul r11, rax, 0x440
0x2885: mov r10, r11
0x2888: sub r10, 0x100
0x288f: mov rax, r9
0x2892: add rax, r11
0x2895: mov qword ptr [rbp - 0x2d8], rax
0x289c: add r9, r10
0x289f: clflush byte ptr [rax]
0x28a2: mfence
0x28a5: call F5
0x28aa: mov rdi, qword ptr [rbp - 0x490]
0x28b1: mov rsi, qword ptr [rbp - 0x488]
0x28b8: mov r9, qword ptr [rbp - 0x2f0]
0x28bf: mfence
0x28c2: mov eax, dword ptr [rbp - 0x48]
0x28c5: add rax, 1
0x28c9: imul rcx, rax, 0x440
0x28d0: mov rax, rcx
0x28d3: sub rax, 0x100
0x28d9: mov rbx, r9
0x28dc: add rbx, rcx
0x28df: mov rdx, r9
0x28e2: add rdx, rax
0x28e5: clflush byte ptr [rbx]
0x28e8: mov eax, dword ptr [rbp - 0x44]
0x28eb: add rax, 1
0x28ef: imul rcx, rax, 0x440
0x28f6: mov r8, rcx
0x28f9: sub r8, 0x100
0x2900: mov rax, r9
0x2903: add rax, rcx
0x2906: mov qword ptr [rbp - 0x428], rax
0x290d: mov rcx, r9
0x2910: add rcx, r8
0x2913: clflush byte ptr [rax]
0x2916: mov eax, dword ptr [rbp - 0x40]
0x2919: add rax, 1
0x291d: imul r8, rax, 0x440
0x2924: mov r10, r8
0x2927: sub r10, 0x100
0x292e: mov rax, r9
0x2931: add rax, r8
0x2934: mov qword ptr [rbp - 0x408], rax
0x293b: mov r8, r9
0x293e: add r8, r10
0x2941: clflush byte ptr [rax]
0x2944: mov eax, dword ptr [rbp - 0x3c]
0x2947: add rax, 1
0x294b: imul r11, rax, 0x440
0x2952: mov r10, r11
0x2955: sub r10, 0x100
0x295c: mov rax, r9
0x295f: add rax, r11
0x2962: mov qword ptr [rbp - 0x400], rax
0x2969: add r9, r10
0x296c: clflush byte ptr [rax]
0x296f: mfence
0x2972: call F5
0x2977: mov rdi, qword ptr [rbp - 0x480]
0x297e: mov rsi, qword ptr [rbp - 0x478]
0x2985: mov rdx, qword ptr [rbp - 0x470]
0x298c: mov rcx, qword ptr [rbp - 0x468]
0x2993: mov r11, qword ptr [rbp - 0x460]
0x299a: mov al, byte ptr [rbp - 0x3a9]
0x29a0: mov r8, qword ptr [rbp - 0x2f0]
0x29a7: mfence
0x29aa: mov r10, r13
0x29ad: sub r10, r14
0x29b0: movzx eax, al
0x29b3: mov r9d, eax
0x29b6: mov rax, r9
0x29b9: imul rax, r10
0x29bd: add rax, r14
0x29c0: mov r10, r14
0x29c3: sub r10, r13
0x29c6: imul r9, r10
0x29ca: add r9, r13
0x29cd: mov byte ptr [r8 + rax], 0
0x29d2: mov rax, r8
0x29d5: add rax, r9
0x29d8: clflush byte ptr [rax]
0x29db: mov eax, dword ptr [rbp - 0x160]
0x29e1: add rax, 1
0x29e5: imul r10, rax, 0x440
0x29ec: mov r9, r10
0x29ef: sub r9, 0x100
0x29f6: mov rax, r8
0x29f9: add rax, r10
0x29fc: mov qword ptr [rbp - 0x3f0], rax
0x2a03: mov r10, r8
0x2a06: add r10, r9
0x2a09: clflush byte ptr [rax]
0x2a0c: mov eax, dword ptr [rbp - 0x15c]
0x2a12: add rax, 1
0x2a16: imul rax, rax, 0x440
0x2a1d: mov r9, rax
0x2a20: sub r9, 0x100
0x2a27: add r8, rax
0x2a2a: mov rax, qword ptr [rbp - 0x458]
0x2a31: mov qword ptr [rbp - 0x3e8], r8
0x2a38: mov r8, qword ptr [rbp - 0x2f0]
0x2a3f: add r8, r9
0x2a42: mov r9, qword ptr [rbp - 0x388]
0x2a49: mov qword ptr [rbp - 0x450], r8
0x2a50: mov r8, qword ptr [rbp - 0x3e8]
0x2a57: clflush byte ptr [r8]
0x2a5b: mov r8, qword ptr [rbp - 0x390]
0x2a62: mfence
0x2a65: sub rsp, 0x20
0x2a69: mov qword ptr [rsp], rax
0x2a6d: mov rax, qword ptr [rbp - 0x450]
0x2a74: mov qword ptr [rsp + 8], r11
0x2a79: mov qword ptr [rsp + 0x10], r10
0x2a7e: mov qword ptr [rsp + 0x18], rax
0x2a83: call F9
0x2a88: mov rdi, qword ptr [rbp - 0x448]
0x2a8f: mov rsi, qword ptr [rbp - 0x440]
0x2a96: mov rdx, qword ptr [rbp - 0x438]
0x2a9d: mov rcx, qword ptr [rbp - 0x430]
0x2aa4: mov r11, qword ptr [rbp - 0x428]
0x2aab: mov r8b, byte ptr [rbp - 0x3a9]
0x2ab2: mov rax, qword ptr [rbp - 0x2f0]
0x2ab9: add rsp, 0x20
0x2abd: mfence
0x2ac0: mov r10, r13
0x2ac3: sub r10, r14
0x2ac6: movzx r8d, r8b
0x2aca: mov r9d, r8d
0x2acd: mov r8, r9
0x2ad0: imul r8, r10
0x2ad4: add r8, r14
0x2ad7: mov r10, r14
0x2ada: sub r10, r13
0x2add: imul r9, r10
0x2ae1: add r9, r13
0x2ae4: mov byte ptr [rax + r8], 0
0x2ae9: mov r8, rax
0x2aec: add r8, r9
0x2aef: clflush byte ptr [r8]
0x2af3: mov r8d, dword ptr [rbp - 0x140]
0x2afa: add r8, 1
0x2afe: imul r10, r8, 0x440
0x2b05: mov r9, r10
0x2b08: sub r9, 0x100
0x2b0f: mov r8, rax
0x2b12: add r8, r10
0x2b15: mov qword ptr [rbp - 0x3e0], r8
0x2b1c: mov r10, rax
0x2b1f: add r10, r9
0x2b22: clflush byte ptr [r8]
0x2b26: mov r8d, dword ptr [rbp - 0x13c]
0x2b2d: add r8, 1
0x2b31: imul r9, r8, 0x440
0x2b38: mov r8, r9
0x2b3b: sub r8, 0x100
0x2b42: add rax, r9
0x2b45: mov r9, qword ptr [rbp - 0x388]
0x2b4c: mov qword ptr [rbp - 0x3d8], rax
0x2b53: mov rax, qword ptr [rbp - 0x2f0]
0x2b5a: add rax, r8
0x2b5d: mov r8, qword ptr [rbp - 0x3d8]
0x2b64: clflush byte ptr [r8]
0x2b68: mov r8, qword ptr [rbp - 0x390]
0x2b6f: mfence
0x2b72: sub rsp, 0x20
0x2b76: mov qword ptr [rsp], rbx
0x2b7a: mov qword ptr [rsp + 8], r11
0x2b7f: mov qword ptr [rsp + 0x10], r10
0x2b84: mov qword ptr [rsp + 0x18], rax
0x2b89: call F10
0x2b8e: mov rdi, qword ptr [rbp - 0x420]
0x2b95: mov rsi, qword ptr [rbp - 0x418]
0x2b9c: mov rdx, qword ptr [rbp - 0x410]
0x2ba3: mov r8, qword ptr [rbp - 0x408]
0x2baa: mov r9, qword ptr [rbp - 0x400]
0x2bb1: mov rax, qword ptr [rbp - 0x2f0]
0x2bb8: add rsp, 0x20
0x2bbc: mfence
0x2bbf: mov ecx, dword ptr [rbp - 0x108]
0x2bc5: add rcx, 1
0x2bc9: imul r10, rcx, 0x440
0x2bd0: mov rcx, r10
0x2bd3: sub rcx, 0x100
0x2bda: mov rbx, rax
0x2bdd: add rbx, r10
0x2be0: mov r10, rax
0x2be3: add r10, rcx
0x2be6: clflush byte ptr [rbx]
0x2be9: mov ecx, dword ptr [rbp - 0x104]
0x2bef: add rcx, 1
0x2bf3: imul rcx, rcx, 0x440
0x2bfa: mov r11, rcx
0x2bfd: sub r11, 0x100
0x2c04: add rax, rcx
0x2c07: mov rcx, qword ptr [rbp - 0x3f8]
0x2c0e: mov qword ptr [rbp - 0x380], rax
0x2c15: mov rax, qword ptr [rbp - 0x2f0]
0x2c1c: add rax, r11
0x2c1f: mov r11, qword ptr [rbp - 0x380]
0x2c26: clflush byte ptr [r11]
0x2c2a: mfence
0x2c2d: sub rsp, 0x10
0x2c31: mov qword ptr [rsp], r10
0x2c35: mov qword ptr [rsp + 8], rax
0x2c3a: call F11
0x2c3f: mov rdi, qword ptr [rbp - 0x3f0]
0x2c46: mov rsi, qword ptr [rbp - 0x3e8]
0x2c4d: mov r9, qword ptr [rbp - 0x2f0]
0x2c54: add rsp, 0x10
0x2c58: mfence
0x2c5b: mov eax, dword ptr [rbp - 0xa8]
0x2c61: add rax, 1
0x2c65: imul rdx, rax, 0x440
0x2c6c: mov rcx, rdx
0x2c6f: sub rcx, 0x100
0x2c76: mov rax, r9
0x2c79: add rax, rdx
0x2c7c: mov qword ptr [rbp - 0x3d0], rax
0x2c83: mov rdx, r9
0x2c86: add rdx, rcx
0x2c89: clflush byte ptr [rax]
0x2c8c: mov eax, dword ptr [rbp - 0xa4]
0x2c92: add rax, 1
0x2c96: imul rcx, rax, 0x440
0x2c9d: mov r8, rcx
0x2ca0: sub r8, 0x100
0x2ca7: mov rax, r9
0x2caa: add rax, rcx
0x2cad: mov qword ptr [rbp - 0x3c8], rax
0x2cb4: mov rcx, r9
0x2cb7: add rcx, r8
0x2cba: clflush byte ptr [rax]
0x2cbd: mov eax, dword ptr [rbp - 0xa0]
0x2cc3: add rax, 1
0x2cc7: imul r8, rax, 0x440
0x2cce: mov r10, r8
0x2cd1: sub r10, 0x100
0x2cd8: mov rax, r9
0x2cdb: add rax, r8
0x2cde: mov qword ptr [rbp - 0x370], rax
0x2ce5: mov r8, r9
0x2ce8: add r8, r10
0x2ceb: clflush byte ptr [rax]
0x2cee: mov eax, dword ptr [rbp - 0x9c]
0x2cf4: add rax, 1
0x2cf8: imul r11, rax, 0x440
0x2cff: mov r10, r11
0x2d02: sub r10, 0x100
0x2d09: mov rax, r9
0x2d0c: add rax, r11
0x2d0f: mov qword ptr [rbp - 0x368], rax
0x2d16: add r9, r10
0x2d19: clflush byte ptr [rax]
0x2d1c: mfence
0x2d1f: call F5
0x2d24: mov rdi, qword ptr [rbp - 0x3e0]
0x2d2b: mov rsi, qword ptr [rbp - 0x3d8]
0x2d32: mov r9, qword ptr [rbp - 0x2f0]
0x2d39: mfence
0x2d3c: mov eax, dword ptr [rbp - 0x78]
0x2d3f: add rax, 1
0x2d43: imul rdx, rax, 0x440
0x2d4a: mov rcx, rdx
0x2d4d: sub rcx, 0x100
0x2d54: mov rax, r9
0x2d57: add rax, rdx
0x2d5a: mov qword ptr [rbp - 0x3c0], rax
0x2d61: mov rdx, r9
0x2d64: add rdx, rcx
0x2d67: clflush byte ptr [rax]
0x2d6a: mov eax, dword ptr [rbp - 0x74]
0x2d6d: add rax, 1
0x2d71: imul rcx, rax, 0x440
0x2d78: mov r8, rcx
0x2d7b: sub r8, 0x100
0x2d82: mov rax, r9
0x2d85: add rax, rcx
0x2d88: mov qword ptr [rbp - 0x3b8], rax
0x2d8f: mov rcx, r9
0x2d92: add rcx, r8
0x2d95: clflush byte ptr [rax]
0x2d98: mov eax, dword ptr [rbp - 0x70]
0x2d9b: add rax, 1
0x2d9f: imul r8, rax, 0x440
0x2da6: mov r10, r8
0x2da9: sub r10, 0x100
0x2db0: mov rax, r9
0x2db3: add rax, r8
0x2db6: mov qword ptr [rbp - 0x308], rax
0x2dbd: mov r8, r9
0x2dc0: add r8, r10
0x2dc3: clflush byte ptr [rax]
0x2dc6: mov eax, dword ptr [rbp - 0x6c]
0x2dc9: add rax, 1
0x2dcd: imul r11, rax, 0x440
0x2dd4: mov r10, r11
0x2dd7: sub r10, 0x100
0x2dde: mov rax, r9
0x2de1: add rax, r11
0x2de4: mov qword ptr [rbp - 0x300], rax
0x2deb: add r9, r10
0x2dee: clflush byte ptr [rax]
0x2df1: mfence
0x2df4: call F5
0x2df9: mov rdx, qword ptr [rbp - 0x3d0]
0x2e00: mov rcx, qword ptr [rbp - 0x3c8]
0x2e07: mov al, byte ptr [rbp - 0x329]
0x2e0d: mov rdi, qword ptr [rbp - 0x318]
0x2e14: mov rsi, qword ptr [rbp - 0x310]
0x2e1b: mov r9, qword ptr [rbp - 0x2f0]
0x2e22: mfence
0x2e25: mov r10, r15
0x2e28: sub r10, r12
0x2e2b: movzx eax, al
0x2e2e: mov r8d, eax
0x2e31: mov rax, r8
0x2e34: imul rax, r10
0x2e38: add rax, r12
0x2e3b: mov r10, r12
0x2e3e: sub r10, r15
0x2e41: imul r8, r10
0x2e45: add r8, r15
0x2e48: mov byte ptr [r9 + rax], 0
0x2e4d: mov rax, r9
0x2e50: add rax, r8
0x2e53: clflush byte ptr [rax]
0x2e56: mov eax, dword ptr [rbp - 0x190]
0x2e5c: add rax, 1
0x2e60: imul r8, rax, 0x440
0x2e67: mov r10, r8
0x2e6a: sub r10, 0x100
0x2e71: mov rax, r9
0x2e74: add rax, r8
0x2e77: mov qword ptr [rbp - 0x2c0], rax
0x2e7e: mov r8, r9
0x2e81: add r8, r10
0x2e84: clflush byte ptr [rax]
0x2e87: mov eax, dword ptr [rbp - 0x18c]
0x2e8d: add rax, 1
0x2e91: imul r11, rax, 0x440
0x2e98: mov r10, r11
0x2e9b: sub r10, 0x100
0x2ea2: mov rax, r9
0x2ea5: add rax, r11
0x2ea8: mov qword ptr [rbp - 0x2c8], rax
0x2eaf: add r9, r10
0x2eb2: clflush byte ptr [rax]
0x2eb5: mfence
0x2eb8: call F12
0x2ebd: mov rdx, qword ptr [rbp - 0x3c0]
0x2ec4: mov rcx, qword ptr [rbp - 0x3b8]
0x2ecb: mov al, byte ptr [rbp - 0x329]
0x2ed1: mov rdi, qword ptr [rbp - 0x318]
0x2ed8: mov rsi, qword ptr [rbp - 0x310]
0x2edf: mov r9, qword ptr [rbp - 0x2f0]
0x2ee6: mfence
0x2ee9: mov r10, r15
0x2eec: sub r10, r12
0x2eef: movzx eax, al
0x2ef2: mov r8d, eax
0x2ef5: mov rax, r8
0x2ef8: imul rax, r10
0x2efc: add rax, r12
0x2eff: mov r10, r12
0x2f02: sub r10, r15
0x2f05: imul r8, r10
0x2f09: add r8, r15
0x2f0c: mov byte ptr [r9 + rax], 0
0x2f11: mov rax, r9
0x2f14: add rax, r8
0x2f17: clflush byte ptr [rax]
0x2f1a: mov eax, dword ptr [rbp - 0x188]
0x2f20: add rax, 1
0x2f24: imul r8, rax, 0x440
0x2f2b: mov r10, r8
0x2f2e: sub r10, 0x100
0x2f35: mov rax, r9
0x2f38: add rax, r8
0x2f3b: mov qword ptr [rbp - 0x2b0], rax
0x2f42: mov r8, r9
0x2f45: add r8, r10
0x2f48: clflush byte ptr [rax]
0x2f4b: mov eax, dword ptr [rbp - 0x184]
0x2f51: add rax, 1
0x2f55: imul r11, rax, 0x440
0x2f5c: mov r10, r11
0x2f5f: sub r10, 0x100
0x2f66: mov rax, r9
0x2f69: add rax, r11
0x2f6c: mov qword ptr [rbp - 0x2b8], rax
0x2f73: add r9, r10
0x2f76: clflush byte ptr [rax]
0x2f79: mfence
0x2f7c: call F12
0x2f81: mov al, byte ptr [rbp - 0x3a9]
0x2f87: mov rdi, qword ptr [rbp - 0x3a8]
0x2f8e: mov rsi, qword ptr [rbp - 0x3a0]
0x2f95: mov rdx, qword ptr [rbp - 0x398]
0x2f9c: mov r8, qword ptr [rbp - 0x390]
0x2fa3: mov r9, qword ptr [rbp - 0x388]
0x2faa: mov r11, qword ptr [rbp - 0x380]
0x2fb1: mfence
0x2fb4: mov rcx, r13
0x2fb7: sub rcx, r14
0x2fba: movzx eax, al
0x2fbd: mov r10d, eax
0x2fc0: mov rax, r10
0x2fc3: imul rax, rcx
0x2fc7: mov rcx, qword ptr [rbp - 0x378]
0x2fce: add rax, r14
0x2fd1: sub r14, r13
0x2fd4: imul r10, r14
0x2fd8: mov r14, qword ptr [rbp - 0x2f0]
0x2fdf: add r10, r13
0x2fe2: mov byte ptr [r14 + rax], 0
0x2fe7: mov rax, r14
0x2fea: add rax, r10
0x2fed: clflush byte ptr [rax]
0x2ff0: mov eax, dword ptr [rbp - 0x120]
0x2ff6: add rax, 1
0x2ffa: imul r10, rax, 0x440
0x3001: mov r13, r10
0x3004: sub r13, 0x100
0x300b: mov rax, r14
0x300e: add rax, r10
0x3011: mov qword ptr [rbp - 0x350], rax
0x3018: mov r10, r14
0x301b: add r10, r13
0x301e: clflush byte ptr [rax]
0x3021: mov eax, dword ptr [rbp - 0x11c]
0x3027: add rax, 1
0x302b: imul rax, rax, 0x440
0x3032: mov r13, rax
0x3035: sub r13, 0x100
0x303c: add r14, rax
0x303f: mov rax, qword ptr [rbp - 0x2f0]
0x3046: mov qword ptr [rbp - 0x348], r14
0x304d: add rax, r13
0x3050: clflush byte ptr [r14]
0x3054: mfence
0x3057: sub rsp, 0x20
0x305b: mov qword ptr [rsp], rbx
0x305f: mov qword ptr [rsp + 8], r11
0x3064: mov qword ptr [rsp + 0x10], r10
0x3069: mov qword ptr [rsp + 0x18], rax
0x306e: call F10
0x3073: mov rdx, qword ptr [rbp - 0x370]
0x307a: mov rcx, qword ptr [rbp - 0x368]
0x3081: mov r8, qword ptr [rbp - 0x360]
0x3088: mov r9, qword ptr [rbp - 0x358]
0x308f: mov r10b, byte ptr [rbp - 0x329]
0x3096: mov rdi, qword ptr [rbp - 0x318]
0x309d: mov rsi, qword ptr [rbp - 0x310]
0x30a4: mov rax, qword ptr [rbp - 0x2f0]
0x30ab: add rsp, 0x20
0x30af: mfence
0x30b2: mov rbx, r15
0x30b5: sub rbx, r12
0x30b8: movzx r10d, r10b
0x30bc: mov r11d, r10d
0x30bf: mov r10, r11
0x30c2: imul r10, rbx
0x30c6: add r10, r12
0x30c9: mov rbx, r12
0x30cc: sub rbx, r15
0x30cf: imul r11, rbx
0x30d3: add r11, r15
0x30d6: mov byte ptr [rax + r10], 0
0x30db: mov r10, rax
0x30de: add r10, r11
0x30e1: clflush byte ptr [r10]
0x30e5: mov r10d, dword ptr [rbp - 0x100]
0x30ec: add r10, 1
0x30f0: imul r10, r10, 0x440
0x30f7: mov rbx, r10
0x30fa: sub rbx, 0x100
0x3101: mov r11, rax
0x3104: add r11, r10
0x3107: mov qword ptr [rbp - 0x328], r11
0x310e: mov r10, rax
0x3111: add r10, rbx
0x3114: clflush byte ptr [r11]
0x3118: mov r11d, dword ptr [rbp - 0xfc]
0x311f: add r11, 1
0x3123: imul r14, r11, 0x440
0x312a: mov rbx, r14
0x312d: sub rbx, 0x100
0x3134: mov r11, rax
0x3137: add r11, r14
0x313a: mov qword ptr [rbp - 0x320], r11
0x3141: add rax, rbx
0x3144: clflush byte ptr [r11]
0x3148: mfence
0x314b: sub rsp, 0x10
0x314f: mov qword ptr [rsp], r10
0x3153: mov qword ptr [rsp + 8], rax
0x3158: call F13
0x315d: mov rdi, qword ptr [rbp - 0x350]
0x3164: mov rsi, qword ptr [rbp - 0x348]
0x316b: mov r9, qword ptr [rbp - 0x2f0]
0x3172: add rsp, 0x10
0x3176: mfence
0x3179: mov eax, dword ptr [rbp - 0x38]
0x317c: add rax, 1
0x3180: imul rdx, rax, 0x440
0x3187: mov rcx, rdx
0x318a: sub rcx, 0x100
0x3191: mov rax, r9
0x3194: add rax, rdx
0x3197: mov qword ptr [rbp - 0x340], rax
0x319e: mov rdx, r9
0x31a1: add rdx, rcx
0x31a4: clflush byte ptr [rax]
0x31a7: mov eax, dword ptr [rbp - 0x34]
0x31aa: add rax, 1
0x31ae: imul rcx, rax, 0x440
0x31b5: mov r8, rcx
0x31b8: sub r8, 0x100
0x31bf: mov rax, r9
0x31c2: add rax, rcx
0x31c5: mov qword ptr [rbp - 0x338], rax
0x31cc: mov rcx, r9
0x31cf: add rcx, r8
0x31d2: clflush byte ptr [rax]
0x31d5: mov eax, dword ptr [rbp - 0x30]
0x31d8: add rax, 1
0x31dc: imul r8, rax, 0x440
0x31e3: mov rax, r8
0x31e6: sub rax, 0x100
0x31ec: mov rbx, r9
0x31ef: add rbx, r8
0x31f2: mov r8, r9
0x31f5: add r8, rax
0x31f8: clflush byte ptr [rbx]
0x31fb: mov eax, dword ptr [rbp - 0x2c]
0x31fe: add rax, 1
0x3202: imul r11, rax, 0x440
0x3209: mov r10, r11
0x320c: sub r10, 0x100
0x3213: mov rax, r9
0x3216: add rax, r11
0x3219: mov qword ptr [rbp - 0x2f8], rax
0x3220: add r9, r10
0x3223: clflush byte ptr [rax]
0x3226: mfence
0x3229: call F5
0x322e: mov rdx, qword ptr [rbp - 0x340]
0x3235: mov rcx, qword ptr [rbp - 0x338]
0x323c: mov al, byte ptr [rbp - 0x329]
0x3242: mov rdi, qword ptr [rbp - 0x318]
0x3249: mov rsi, qword ptr [rbp - 0x310]
0x3250: mov r9, qword ptr [rbp - 0x2f0]
0x3257: mfence
0x325a: mov r10, r15
0x325d: sub r10, r12
0x3260: movzx eax, al
0x3263: mov r8d, eax
0x3266: mov rax, r8
0x3269: imul rax, r10
0x326d: add rax, r12
0x3270: mov r10, r12
0x3273: sub r10, r15
0x3276: imul r8, r10
0x327a: add r8, r15
0x327d: mov byte ptr [r9 + rax], 0
0x3282: mov rax, r9
0x3285: add rax, r8
0x3288: clflush byte ptr [rax]
0x328b: mov eax, dword ptr [rbp - 0x178]
0x3291: add rax, 1
0x3295: imul r8, rax, 0x440
0x329c: mov r10, r8
0x329f: sub r10, 0x100
0x32a6: mov rax, r9
0x32a9: add rax, r8
0x32ac: mov qword ptr [rbp - 0x2e8], rax
0x32b3: mov r8, r9
0x32b6: add r8, r10
0x32b9: clflush byte ptr [rax]
0x32bc: mov eax, dword ptr [rbp - 0x174]
0x32c2: add rax, 1
0x32c6: imul r11, rax, 0x440
0x32cd: mov r10, r11
0x32d0: sub r10, 0x100
0x32d7: mov rax, r9
0x32da: add rax, r11
0x32dd: mov qword ptr [rbp - 0x2e0], rax
0x32e4: add r9, r10
0x32e7: clflush byte ptr [rax]
0x32ea: mfence
0x32ed: call F12
0x32f2: mov r10b, byte ptr [rbp - 0x329]
0x32f9: mov rdi, qword ptr [rbp - 0x328]
0x3300: mov rsi, qword ptr [rbp - 0x320]
0x3307: mov rdx, qword ptr [rbp - 0x318]
0x330e: mov rcx, qword ptr [rbp - 0x310]
0x3315: mov r8, qword ptr [rbp - 0x308]
0x331c: mov r9, qword ptr [rbp - 0x300]
0x3323: mov r11, qword ptr [rbp - 0x2f8]
0x332a: mov rax, qword ptr [rbp - 0x2f0]
0x3331: mfence
0x3334: mov r13, r15
0x3337: sub r13, r12
0x333a: movzx r10d, r10b
0x333e: mov r14d, r10d
0x3341: mov r10, r14
0x3344: imul r10, r13
0x3348: add r10, r12
0x334b: sub r12, r15
0x334e: imul r14, r12
0x3352: add r14, r15
0x3355: mov byte ptr [rax + r10], 0
0x335a: mov r10, rax
0x335d: add r10, r14
0x3360: clflush byte ptr [r10]
0x3364: mov r10d, dword ptr [rbp - 0x180]
0x336b: add r10, 1
0x336f: imul r10, r10, 0x440
0x3376: mov r15, r10
0x3379: sub r15, 0x100
0x3380: mov r14, rax
0x3383: add r14, r10
0x3386: mov qword ptr [rbp - 0x280], r14
0x338d: mov r10, rax
0x3390: add r10, r15
0x3393: clflush byte ptr [r14]
0x3397: mov r14d, dword ptr [rbp - 0x17c]
0x339e: add r14, 1
0x33a2: imul r12, r14, 0x440
0x33a9: mov r15, r12
0x33ac: sub r15, 0x100
0x33b3: mov r14, rax
0x33b6: add r14, r12
0x33b9: mov qword ptr [rbp - 0x290], r14
0x33c0: add rax, r15
0x33c3: clflush byte ptr [r14]
0x33c7: mfence
0x33ca: sub rsp, 0x20
0x33ce: mov qword ptr [rsp], rbx
0x33d2: mov qword ptr [rsp + 8], r11
0x33d7: mov qword ptr [rsp + 0x10], r10
0x33dc: mov qword ptr [rsp + 0x18], rax
0x33e1: call F14
0x33e6: mov r9, qword ptr [rbp - 0x2f0]
0x33ed: mov rdi, qword ptr [rbp - 0x2e8]
0x33f4: mov rsi, qword ptr [rbp - 0x2e0]
0x33fb: add rsp, 0x20
0x33ff: mfence
0x3402: mov eax, dword ptr [rbp - 0xe8]
0x3408: add rax, 1
0x340c: imul rdx, rax, 0x440
0x3413: mov rcx, rdx
0x3416: sub rcx, 0x100
0x341d: mov rax, r9
0x3420: add rax, rdx
0x3423: mov qword ptr [rbp - 0x298], rax
0x342a: mov rdx, r9
0x342d: add rdx, rcx
0x3430: clflush byte ptr [rax]
0x3433: mov eax, dword ptr [rbp - 0xe4]
0x3439: add rax, 1
0x343d: imul rcx, rax, 0x440
0x3444: mov r8, rcx
0x3447: sub r8, 0x100
0x344e: mov rax, r9
0x3451: add rax, rcx
0x3454: mov qword ptr [rbp - 0x2a8], rax
0x345b: mov rcx, r9
0x345e: add rcx, r8
0x3461: clflush byte ptr [rax]
0x3464: mov eax, dword ptr [rbp - 0xe0]
0x346a: add rax, 1
0x346e: imul r8, rax, 0x440
0x3475: mov r10, r8
0x3478: sub r10, 0x100
0x347f: mov rax, r9
0x3482: add rax, r8
0x3485: mov qword ptr [rbp - 0x268], rax
0x348c: mov r8, r9
0x348f: add r8, r10
0x3492: clflush byte ptr [rax]
0x3495: mov eax, dword ptr [rbp - 0xdc]
0x349b: add rax, 1
0x349f: imul r11, rax, 0x440
0x34a6: mov r10, r11
0x34a9: sub r10, 0x100
0x34b0: mov rax, r9
0x34b3: add rax, r11
0x34b6: mov qword ptr [rbp - 0x278], rax
0x34bd: add r9, r10
0x34c0: clflush byte ptr [rax]
0x34c3: mfence
0x34c6: call F5
0x34cb: mov rdi, qword ptr [rbp - 0x2d8]
0x34d2: mfence
0x34d5: call F2
0x34da: mov rdi, qword ptr [rbp - 0x2d0]
0x34e1: cmp rax, 0xb5
0x34e7: setb al
0x34ea: mov byte ptr [rbp - 0x25b], al
0x34f0: call F2
0x34f5: mov rdi, qword ptr [rbp - 0x2c8]
0x34fc: mov rcx, rax
0x34ff: mov al, byte ptr [rbp - 0x25b]
0x3505: cmp rcx, 0xb5
0x350c: setb bl
0x350f: xor bl, al
0x3511: xor bl, 0xff
0x3514: call F2
0x3519: mov rdi, qword ptr [rbp - 0x2c0]
0x3520: cmp rax, 0xb5
0x3526: setb al
0x3529: mov byte ptr [rbp - 0x25a], al
0x352f: call F2
0x3534: mov rdi, qword ptr [rbp - 0x2b8]
0x353b: mov rcx, rax
0x353e: mov al, byte ptr [rbp - 0x25a]
0x3544: cmp rcx, 0xb5
0x354b: setb cl
0x354e: xor cl, al
0x3550: xor cl, 0xff
0x3553: mov byte ptr [rbp - 0x25c], cl
0x3559: mov al, bl
0x355b: or al, cl
0x355d: mov byte ptr [rbp - 0x299], al
0x3563: call F2
0x3568: mov rdi, qword ptr [rbp - 0x2b0]
0x356f: cmp rax, 0xb5
0x3575: setb al
0x3578: mov byte ptr [rbp - 0x259], al
0x357e: call F2
0x3583: mov rdi, qword ptr [rbp - 0x2a8]
0x358a: mov cl, byte ptr [rbp - 0x259]
0x3590: mov rdx, rax
0x3593: mov al, byte ptr [rbp - 0x299]
0x3599: cmp rdx, 0xb5
0x35a0: setb r13b
0x35a4: xor r13b, cl
0x35a7: xor r13b, 0xff
0x35ab: or al, r13b
0x35ae: mov byte ptr [rbp - 0x281], al
0x35b4: call F2
0x35b9: mov rdi, qword ptr [rbp - 0x298]
0x35c0: cmp rax, 0xb5
0x35c6: setb al
0x35c9: mov byte ptr [rbp - 0x258], al
0x35cf: call F2
0x35d4: mov rdi, qword ptr [rbp - 0x290]
0x35db: mov cl, byte ptr [rbp - 0x258]
0x35e1: mov rdx, rax
0x35e4: mov al, byte ptr [rbp - 0x281]
0x35ea: cmp rdx, 0xb5
0x35f1: setb r12b
0x35f5: xor r12b, cl
0x35f8: xor r12b, 0xff
0x35fc: or al, r12b
0x35ff: mov byte ptr [rbp - 0x269], al
0x3605: call F2
0x360a: mov rdi, qword ptr [rbp - 0x280]
0x3611: cmp rax, 0xb5
0x3617: setb al
0x361a: mov byte ptr [rbp - 0x257], al
0x3620: call F2
0x3625: mov rdi, qword ptr [rbp - 0x278]
0x362c: mov cl, byte ptr [rbp - 0x257]
0x3632: mov rdx, rax
0x3635: mov al, byte ptr [rbp - 0x269]
0x363b: cmp rdx, 0xb5
0x3642: setb r15b
0x3646: xor r15b, cl
0x3649: xor r15b, 0xff
0x364d: or al, r15b
0x3650: mov byte ptr [rbp - 0x255], al
0x3656: call F2
0x365b: mov rdi, qword ptr [rbp - 0x268]
0x3662: cmp rax, 0xb5
0x3668: setb al
0x366b: mov byte ptr [rbp - 0x256], al
0x3671: call F2
0x3676: mov cl, byte ptr [rbp - 0x25c]
0x367c: mov r11, qword ptr [rbp - 0x228]
0x3683: mov dl, byte ptr [rbp - 0x25b]
0x3689: mov r10b, byte ptr [rbp - 0x25a]
0x3690: mov r9b, byte ptr [rbp - 0x259]
0x3697: mov r8b, byte ptr [rbp - 0x258]
0x369e: mov dil, byte ptr [rbp - 0x257]
0x36a5: mov sil, byte ptr [rbp - 0x256]
0x36ac: mov r14, rax
0x36af: mov al, byte ptr [rbp - 0x255]
0x36b5: cmp r14, 0xb5
0x36bc: setb r14b
0x36c0: xor r14b, sil
0x36c3: xor r14b, 0xff
0x36c7: or al, r14b
0x36ca: and bl, 1
0x36cd: and cl, 1
0x36d0: shl cl, 1
0x36d2: or bl, cl
0x36d4: mov rcx, qword ptr [rbp - 0x230]
0x36db: and r13b, 1
0x36df: shl r13b, 2
0x36e3: or bl, r13b
0x36e6: and r12b, 1
0x36ea: shl r12b, 3
0x36ee: or bl, r12b
0x36f1: and r15b, 1
0x36f5: shl r15b, 4
0x36f9: or bl, r15b
0x36fc: and r14b, 1
0x3700: shl r14b, 5
0x3704: or bl, r14b
0x3707: mov byte ptr [r11], bl
0x370a: and dl, 1
0x370d: and r10b, 1
0x3711: shl r10b, 1
0x3714: or dl, r10b
0x3717: and r9b, 1
0x371b: shl r9b, 2
0x371f: or dl, r9b
0x3722: and r8b, 1
0x3726: shl r8b, 3
0x372a: or dl, r8b
0x372d: and dil, 1
0x3731: shl dil, 4
0x3735: or dl, dil
0x3738: and sil, 1
0x373c: shl sil, 5
0x3740: or dl, sil
0x3743: mov byte ptr [rcx], dl
0x3745: and al, 1
0x3747: movzx eax, al
0x374a: lea rsp, [rbp - 0x28]
0x374e: pop rbx
0x374f: pop r12
0x3751: pop r13
0x3753: pop r14
0x3755: pop r15
0x3757: pop rbp
0x3758: ret

== F1  start 0x3770  length 32 bytes ==
0x3770: mov rcx, 0x3a99
0x3777: mov rax, 0x4002
0x377e: mov rdx, 0x2d04
0x3785: div cx
0x3788: div cx
0x378b: add qword ptr [rsp], rdx
0x378f: ret

== F2  start 0x37a0  length 40 bytes ==
0x37a0: rdtscp
0x37a3: shl rdx, 0x20
0x37a7: mov rsi, rdx
0x37aa: or esi, eax
0x37ac: mov al, byte ptr [rdi]
0x37ae: rdtscp
0x37b1: shl rdx, 0x20
0x37b5: or edx, eax
0x37b7: sub rdx, rsi
0x37ba: mov rdi, rdx
0x37bd: mov qword ptr [rsp - 8], rdi
0x37c2: mov rax, qword ptr [rsp - 8]
0x37c7: ret

== F3  start 0x37e0  length 652 bytes ==
0x37e0: push r15
0x37e2: push r14
0x37e4: push rbx
0x37e5: mov rbx, r9
0x37e8: mov r11, r8
0x37eb: mov r9, rcx
0x37ee: mov r8, rdx
0x37f1: mov r15, qword ptr [rsp + 0x28]
0x37f6: mov r14, qword ptr [rsp + 0x20]
0x37fb: call F1
0x3800: movzx rdi, byte ptr [rdi]
0x3804: movzx rsi, byte ptr [rsi]
0x3808: movzx r8, byte ptr [r8]
0x380c: movzx r9, byte ptr [r9]
0x3810: movzx r11, byte ptr [r11]
0x3814: movzx rbx, byte ptr [rbx]
0x3818: lea r10, [r15 + rdi]
0x381c: mov r10b, byte ptr [r10 + rbx + 0x100]
0x3824: lea r10, [r15 + rdi]
0x3828: mov r10b, byte ptr [r10 + r8 + 0x100]
0x3830: lea r10, [r15 + rsi]
0x3834: add r10, r11
0x3837: mov r10b, byte ptr [r10 + r9 + 0x100]
0x383f: lea r10, [r14 + rdi]
0x3843: add r10, r11
0x3846: mov r10b, byte ptr [r10 + r9 + 0x100]
0x384e: lea r10, [r14 + rsi]
0x3852: mov r10b, byte ptr [r10 + rbx + 0x100]
0x385a: lea r10, [r14 + rsi]
0x385e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x3866: nop   [repeated 512 times]
0x3a66: pop rbx
0x3a67: pop r14
0x3a69: pop r15
0x3a6b: ret

== F4  start 0x3a80  length 606 bytes ==
0x3a80: push r15
0x3a82: push r14
0x3a84: push rbx
0x3a85: mov rbx, r9
0x3a88: mov r11, r8
0x3a8b: mov r9, rcx
0x3a8e: mov r8, rdx
0x3a91: mov r15, qword ptr [rsp + 0x28]
0x3a96: mov r14, qword ptr [rsp + 0x20]
0x3a9b: call F1
0x3aa0: movzx rdi, byte ptr [rdi]
0x3aa4: movzx rsi, byte ptr [rsi]
0x3aa8: mov r10b, byte ptr [r9 + rsi + 0x100]
0x3ab0: mov r10b, byte ptr [r8 + rdi + 0x100]
0x3ab8: mov r10b, byte ptr [rbx + rsi + 0x100]
0x3ac0: mov r10b, byte ptr [r11 + rdi + 0x100]
0x3ac8: mov r10b, byte ptr [r15 + rsi + 0x100]
0x3ad0: mov r10b, byte ptr [r14 + rdi + 0x100]
0x3ad8: nop   [repeated 512 times]
0x3cd8: pop rbx
0x3cd9: pop r14
0x3cdb: pop r15
0x3cdd: ret

== F5  start 0x3cf0  length 572 bytes ==
0x3cf0: push rbx
0x3cf1: mov rbx, r9
0x3cf4: mov r11, r8
0x3cf7: mov r9, rcx
0x3cfa: mov r8, rdx
0x3cfd: call F1
0x3d02: movzx rdi, byte ptr [rdi]
0x3d06: movzx rsi, byte ptr [rsi]
0x3d0a: mov r10b, byte ptr [r9 + rsi + 0x100]
0x3d12: mov r10b, byte ptr [r8 + rdi + 0x100]
0x3d1a: mov r10b, byte ptr [rbx + rsi + 0x100]
0x3d22: mov r10b, byte ptr [r11 + rdi + 0x100]
0x3d2a: nop   [repeated 512 times]
0x3f2a: pop rbx
0x3f2b: ret

== F6  start 0x3f40  length 841 bytes ==
0x3f40: push r15
0x3f42: push r14
0x3f44: push r13
0x3f46: push r12
0x3f48: push rbx
0x3f49: mov rbx, r9
0x3f4c: mov r11, r8
0x3f4f: mov r9, rcx
0x3f52: mov r8, rdx
0x3f55: mov r13, qword ptr [rsp + 0x48]
0x3f5a: mov r12, qword ptr [rsp + 0x40]
0x3f5f: mov r15, qword ptr [rsp + 0x38]
0x3f64: mov r14, qword ptr [rsp + 0x30]
0x3f69: call F1
0x3f6e: movzx rdi, byte ptr [rdi]
0x3f72: movzx rsi, byte ptr [rsi]
0x3f76: movzx r8, byte ptr [r8]
0x3f7a: movzx r9, byte ptr [r9]
0x3f7e: movzx r11, byte ptr [r11]
0x3f82: movzx rbx, byte ptr [rbx]
0x3f86: movzx r14, byte ptr [r14]
0x3f8a: movzx r15, byte ptr [r15]
0x3f8e: lea r10, [r13 + rdi]
0x3f93: add r10, r11
0x3f96: add r10, r14
0x3f99: mov r10b, byte ptr [r10 + r8 + 0x100]
0x3fa1: lea r10, [r13 + rdi]
0x3fa6: add r10, r11
0x3fa9: add r10, r15
0x3fac: mov r10b, byte ptr [r10 + r9 + 0x100]
0x3fb4: lea r10, [r13 + rdi]
0x3fb9: add r10, rbx
0x3fbc: add r10, r14
0x3fbf: mov r10b, byte ptr [r10 + r9 + 0x100]
0x3fc7: lea r10, [r13 + rsi]
0x3fcc: add r10, r15
0x3fcf: mov r10b, byte ptr [r10 + rbx + 0x100]
0x3fd7: lea r10, [r13 + rsi]
0x3fdc: add r10, r15
0x3fdf: mov r10b, byte ptr [r10 + r8 + 0x100]
0x3fe7: lea r10, [r13 + rsi]
0x3fec: add r10, rbx
0x3fef: mov r10b, byte ptr [r10 + r8 + 0x100]
0x3ff7: lea r10, [r13 + rsi]
0x3ffc: add r10, r11
0x3fff: add r10, r14
0x4002: mov r10b, byte ptr [r10 + r9 + 0x100]
0x400a: lea r10, [r12 + rdi]
0x400e: add r10, r15
0x4011: mov r10b, byte ptr [r10 + rbx + 0x100]
0x4019: lea r10, [r12 + rdi]
0x401d: add r10, r15
0x4020: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4028: lea r10, [r12 + rdi]
0x402c: add r10, rbx
0x402f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4037: lea r10, [r12 + rdi]
0x403b: add r10, r11
0x403e: add r10, r14
0x4041: mov r10b, byte ptr [r10 + r9 + 0x100]
0x4049: lea r10, [r12 + rsi]
0x404d: add r10, r11
0x4050: add r10, r14
0x4053: mov r10b, byte ptr [r10 + r8 + 0x100]
0x405b: lea r10, [r12 + rsi]
0x405f: add r10, r11
0x4062: add r10, r15
0x4065: mov r10b, byte ptr [r10 + r9 + 0x100]
0x406d: lea r10, [r12 + rsi]
0x4071: add r10, rbx
0x4074: add r10, r14
0x4077: mov r10b, byte ptr [r10 + r9 + 0x100]
0x407f: nop   [repeated 512 times]
0x427f: pop rbx
0x4280: pop r12
0x4282: pop r13
0x4284: pop r14
0x4286: pop r15
0x4288: ret

== F7  start 0x42a0  length 576 bytes ==
0x42a0: push rbx
0x42a1: mov rbx, r9
0x42a4: mov r11, r8
0x42a7: mov r9, rcx
0x42aa: mov r8, rdx
0x42ad: call F1
0x42b2: movzx rdi, byte ptr [rdi]
0x42b6: movzx rsi, byte ptr [rsi]
0x42ba: movzx r8, byte ptr [r8]
0x42be: movzx r9, byte ptr [r9]
0x42c2: lea r10, [rbx + rdi]
0x42c6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x42ce: mov r10b, byte ptr [r11 + r9 + 0x100]
0x42d6: mov r10b, byte ptr [r11 + rsi + 0x100]
0x42de: nop   [repeated 512 times]
0x44de: pop rbx
0x44df: ret

== F8  start 0x44f0  length 707 bytes ==
0x44f0: push r15
0x44f2: push r14
0x44f4: push r13
0x44f6: push r12
0x44f8: push rbx
0x44f9: mov rbx, r9
0x44fc: mov r11, r8
0x44ff: mov r9, rcx
0x4502: mov r8, rdx
0x4505: mov r13, qword ptr [rsp + 0x48]
0x450a: mov r12, qword ptr [rsp + 0x40]
0x450f: mov r15, qword ptr [rsp + 0x38]
0x4514: mov r14, qword ptr [rsp + 0x30]
0x4519: call F1
0x451e: movzx rdi, byte ptr [rdi]
0x4522: movzx rsi, byte ptr [rsi]
0x4526: movzx r8, byte ptr [r8]
0x452a: movzx r9, byte ptr [r9]
0x452e: movzx r11, byte ptr [r11]
0x4532: movzx rbx, byte ptr [rbx]
0x4536: movzx r14, byte ptr [r14]
0x453a: movzx r15, byte ptr [r15]
0x453e: lea r10, [r13 + rbx]
0x4543: mov r10b, byte ptr [r10 + r15 + 0x100]
0x454b: lea r10, [r13 + r9]
0x4550: mov r10b, byte ptr [r10 + r15 + 0x100]
0x4558: lea r10, [r13 + r9]
0x455d: mov r10b, byte ptr [r10 + rbx + 0x100]
0x4565: lea r10, [r13 + rsi]
0x456a: mov r10b, byte ptr [r10 + r15 + 0x100]
0x4572: lea r10, [r13 + rsi]
0x4577: mov r10b, byte ptr [r10 + rbx + 0x100]
0x457f: lea r10, [r12 + r11]
0x4583: mov r10b, byte ptr [r10 + r14 + 0x100]
0x458b: lea r10, [r12 + rdi]
0x458f: add r10, r14
0x4592: mov r10b, byte ptr [r10 + r8 + 0x100]
0x459a: lea r10, [r12 + rdi]
0x459e: add r10, r11
0x45a1: mov r10b, byte ptr [r10 + r8 + 0x100]
0x45a9: nop   [repeated 512 times]
0x47a9: pop rbx
0x47aa: pop r12
0x47ac: pop r13
0x47ae: pop r14
0x47b0: pop r15
0x47b2: ret

== F9  start 0x47d0  length 777 bytes ==
0x47d0: push r15
0x47d2: push r14
0x47d4: push r13
0x47d6: push r12
0x47d8: push rbx
0x47d9: mov rbx, r9
0x47dc: mov r11, r8
0x47df: mov r9, rcx
0x47e2: mov r8, rdx
0x47e5: mov r13, qword ptr [rsp + 0x48]
0x47ea: mov r12, qword ptr [rsp + 0x40]
0x47ef: mov r15, qword ptr [rsp + 0x38]
0x47f4: mov r14, qword ptr [rsp + 0x30]
0x47f9: call F1
0x47fe: movzx rdi, byte ptr [rdi]
0x4802: movzx rsi, byte ptr [rsi]
0x4806: movzx r8, byte ptr [r8]
0x480a: movzx r9, byte ptr [r9]
0x480e: movzx r11, byte ptr [r11]
0x4812: movzx rbx, byte ptr [rbx]
0x4816: movzx r14, byte ptr [r14]
0x481a: movzx r15, byte ptr [r15]
0x481e: lea r10, [r13 + r9]
0x4823: mov r10b, byte ptr [r10 + r11 + 0x100]
0x482b: lea r10, [r13 + rdi]
0x4830: add r10, rbx
0x4833: add r10, r14
0x4836: mov r10b, byte ptr [r10 + r8 + 0x100]
0x483e: lea r10, [r13 + rdi]
0x4843: add r10, r15
0x4846: mov r10b, byte ptr [r10 + r9 + 0x100]
0x484e: lea r10, [r13 + rsi]
0x4853: mov r10b, byte ptr [r10 + r11 + 0x100]
0x485b: lea r10, [r13 + rsi]
0x4860: add r10, r15
0x4863: mov r10b, byte ptr [r10 + r8 + 0x100]
0x486b: lea r10, [r13 + rsi]
0x4870: add r10, r14
0x4873: mov r10b, byte ptr [r10 + r9 + 0x100]
0x487b: lea r10, [r12 + rdi]
0x487f: add r10, r15
0x4882: mov r10b, byte ptr [r10 + r8 + 0x100]
0x488a: lea r10, [r12 + rdi]
0x488e: add r10, r11
0x4891: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4899: lea r10, [r12 + rdi]
0x489d: add r10, rbx
0x48a0: add r10, r14
0x48a3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x48ab: lea r10, [r12 + rsi]
0x48af: add r10, rbx
0x48b2: add r10, r14
0x48b5: mov r10b, byte ptr [r10 + r8 + 0x100]
0x48bd: lea r10, [r12 + rsi]
0x48c1: add r10, rbx
0x48c4: add r10, r15
0x48c7: mov r10b, byte ptr [r10 + r9 + 0x100]
0x48cf: nop   [repeated 512 times]
0x4acf: pop rbx
0x4ad0: pop r12
0x4ad2: pop r13
0x4ad4: pop r14
0x4ad6: pop r15
0x4ad8: ret

== F10  start 0x4af0  length 777 bytes ==
0x4af0: push r15
0x4af2: push r14
0x4af4: push r13
0x4af6: push r12
0x4af8: push rbx
0x4af9: mov rbx, r9
0x4afc: mov r11, r8
0x4aff: mov r9, rcx
0x4b02: mov r8, rdx
0x4b05: mov r13, qword ptr [rsp + 0x48]
0x4b0a: mov r12, qword ptr [rsp + 0x40]
0x4b0f: mov r15, qword ptr [rsp + 0x38]
0x4b14: mov r14, qword ptr [rsp + 0x30]
0x4b19: call F1
0x4b1e: movzx rdi, byte ptr [rdi]
0x4b22: movzx rsi, byte ptr [rsi]
0x4b26: movzx r8, byte ptr [r8]
0x4b2a: movzx r9, byte ptr [r9]
0x4b2e: movzx r11, byte ptr [r11]
0x4b32: movzx rbx, byte ptr [rbx]
0x4b36: movzx r14, byte ptr [r14]
0x4b3a: movzx r15, byte ptr [r15]
0x4b3e: lea r10, [r13 + r9]
0x4b43: mov r10b, byte ptr [r10 + r11 + 0x100]
0x4b4b: lea r10, [r13 + rdi]
0x4b50: add r10, rbx
0x4b53: add r10, r15
0x4b56: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4b5e: lea r10, [r13 + rdi]
0x4b63: add r10, r14
0x4b66: mov r10b, byte ptr [r10 + r9 + 0x100]
0x4b6e: lea r10, [r13 + rsi]
0x4b73: mov r10b, byte ptr [r10 + r11 + 0x100]
0x4b7b: lea r10, [r13 + rsi]
0x4b80: add r10, r14
0x4b83: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4b8b: lea r10, [r13 + rsi]
0x4b90: add r10, r15
0x4b93: mov r10b, byte ptr [r10 + r9 + 0x100]
0x4b9b: lea r10, [r12 + rdi]
0x4b9f: add r10, r14
0x4ba2: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4baa: lea r10, [r12 + rdi]
0x4bae: add r10, r11
0x4bb1: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4bb9: lea r10, [r12 + rdi]
0x4bbd: add r10, rbx
0x4bc0: add r10, r15
0x4bc3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x4bcb: lea r10, [r12 + rsi]
0x4bcf: add r10, rbx
0x4bd2: add r10, r15
0x4bd5: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4bdd: lea r10, [r12 + rsi]
0x4be1: add r10, rbx
0x4be4: add r10, r14
0x4be7: mov r10b, byte ptr [r10 + r9 + 0x100]
0x4bef: nop   [repeated 512 times]
0x4def: pop rbx
0x4df0: pop r12
0x4df2: pop r13
0x4df4: pop r14
0x4df6: pop r15
0x4df8: ret

== F11  start 0x4e10  length 646 bytes ==
0x4e10: push r15
0x4e12: push r14
0x4e14: push rbx
0x4e15: mov rbx, r9
0x4e18: mov r11, r8
0x4e1b: mov r9, rcx
0x4e1e: mov r8, rdx
0x4e21: mov r15, qword ptr [rsp + 0x28]
0x4e26: mov r14, qword ptr [rsp + 0x20]
0x4e2b: call F1
0x4e30: movzx rdi, byte ptr [rdi]
0x4e34: movzx rsi, byte ptr [rsi]
0x4e38: movzx r8, byte ptr [r8]
0x4e3c: movzx r9, byte ptr [r9]
0x4e40: movzx r11, byte ptr [r11]
0x4e44: movzx rbx, byte ptr [rbx]
0x4e48: lea r10, [r15 + r9]
0x4e4c: mov r10b, byte ptr [r10 + rbx + 0x100]
0x4e54: lea r10, [r15 + rsi]
0x4e58: mov r10b, byte ptr [r10 + rbx + 0x100]
0x4e60: lea r10, [r15 + rsi]
0x4e64: mov r10b, byte ptr [r10 + r9 + 0x100]
0x4e6c: lea r10, [r14 + r8]
0x4e70: mov r10b, byte ptr [r10 + r11 + 0x100]
0x4e78: lea r10, [r14 + rdi]
0x4e7c: mov r10b, byte ptr [r10 + r11 + 0x100]
0x4e84: lea r10, [r14 + rdi]
0x4e88: mov r10b, byte ptr [r10 + r8 + 0x100]
0x4e90: nop   [repeated 512 times]
0x5090: pop rbx
0x5091: pop r14
0x5093: pop r15
0x5095: ret

== F12  start 0x50b0  length 596 bytes ==
0x50b0: push rbx
0x50b1: mov rbx, r9
0x50b4: mov r11, r8
0x50b7: mov r9, rcx
0x50ba: mov r8, rdx
0x50bd: call F1
0x50c2: movzx rdi, byte ptr [rdi]
0x50c6: movzx rsi, byte ptr [rsi]
0x50ca: movzx r8, byte ptr [r8]
0x50ce: movzx r9, byte ptr [r9]
0x50d2: lea r10, [rbx + rdi]
0x50d6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x50de: lea r10, [rbx + rsi]
0x50e2: mov r10b, byte ptr [r10 + r9 + 0x100]
0x50ea: lea r10, [r11 + rdi]
0x50ee: mov r10b, byte ptr [r10 + r9 + 0x100]
0x50f6: lea r10, [r11 + rsi]
0x50fa: mov r10b, byte ptr [r10 + r8 + 0x100]
0x5102: nop   [repeated 512 times]
0x5302: pop rbx
0x5303: ret

== F13  start 0x5320  length 636 bytes ==
0x5320: push r15
0x5322: push r14
0x5324: push rbx
0x5325: mov rbx, r9
0x5328: mov r11, r8
0x532b: mov r9, rcx
0x532e: mov r8, rdx
0x5331: mov r15, qword ptr [rsp + 0x28]
0x5336: mov r14, qword ptr [rsp + 0x20]
0x533b: call F1
0x5340: movzx rdi, byte ptr [rdi]
0x5344: movzx rsi, byte ptr [rsi]
0x5348: movzx r8, byte ptr [r8]
0x534c: movzx r9, byte ptr [r9]
0x5350: movzx r11, byte ptr [r11]
0x5354: movzx rbx, byte ptr [rbx]
0x5358: lea r10, [r15 + rdi]
0x535c: add r10, r11
0x535f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x5367: lea r10, [r15 + rsi]
0x536b: add r10, r11
0x536e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x5376: mov r10b, byte ptr [r14 + rbx + 0x100]
0x537e: lea r10, [r14 + rdi]
0x5382: mov r10b, byte ptr [r10 + r8 + 0x100]
0x538a: lea r10, [r14 + rsi]
0x538e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x5396: nop   [repeated 512 times]
0x5596: pop rbx
0x5597: pop r14
0x5599: pop r15
0x559b: ret

== F14  start 0x55b0  length 682 bytes ==
0x55b0: push r15
0x55b2: push r14
0x55b4: push r13
0x55b6: push r12
0x55b8: push rbx
0x55b9: mov rbx, r9
0x55bc: mov r11, r8
0x55bf: mov r9, rcx
0x55c2: mov r8, rdx
0x55c5: mov r13, qword ptr [rsp + 0x48]
0x55ca: mov r12, qword ptr [rsp + 0x40]
0x55cf: mov r15, qword ptr [rsp + 0x38]
0x55d4: mov r14, qword ptr [rsp + 0x30]
0x55d9: call F1
0x55de: movzx rdi, byte ptr [rdi]
0x55e2: movzx rsi, byte ptr [rsi]
0x55e6: movzx r8, byte ptr [r8]
0x55ea: movzx r9, byte ptr [r9]
0x55ee: movzx r11, byte ptr [r11]
0x55f2: movzx rbx, byte ptr [rbx]
0x55f6: movzx r14, byte ptr [r14]
0x55fa: movzx r15, byte ptr [r15]
0x55fe: lea r10, [r13 + rsi]
0x5603: add r10, rbx
0x5606: add r10, r15
0x5609: mov r10b, byte ptr [r10 + r8 + 0x100]
0x5611: lea r10, [r13 + rsi]
0x5616: add r10, r11
0x5619: add r10, r14
0x561c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x5624: lea r10, [r12 + r11]
0x5628: mov r10b, byte ptr [r10 + r15 + 0x100]
0x5630: lea r10, [r12 + r8]
0x5634: mov r10b, byte ptr [r10 + r14 + 0x100]
0x563c: lea r10, [r12 + r9]
0x5640: mov r10b, byte ptr [r10 + rbx + 0x100]
0x5648: mov r10b, byte ptr [r12 + rdi + 0x100]
0x5650: nop   [repeated 512 times]
0x5850: pop rbx
0x5851: pop r12
0x5853: pop r13
0x5855: pop r14
0x5857: pop r15
0x5859: ret
```

