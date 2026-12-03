You are analyzing one low-level program function. Sample ID: S04.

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
  "sample_id": "S04",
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

== F0  start 0x1000  length 162084 bytes ==
0x1000: 55 48 89 e5 41 57 41 56 41 55 41 54 53 48 81 ec e8 6f 00 00 48 89 bd 88 de ff ff 89 b5 94 de ff
0x1020: ff 48 89 95 98 de ff ff 48 89 8d a0 de ff ff e8 cc ef 8f 00 89 85 ac de ff ff 31 c0 89 85 a8 de
0x1040: ff ff 8b 8d a8 de ff ff 48 63 c1 89 8c 85 b0 de ff ff 83 c1 01 31 c0 81 f9 4a 08 00 00 89 8d a8
0x1060: de ff ff 89 85 84 de ff ff 0f 85 d3 ff ff ff 8b 95 84 de ff ff 89 95 7c de ff ff 8b 85 ac de ff
0x1080: ff 89 85 80 de ff ff b9 4a 08 00 00 29 d1 31 d2 f7 f1 8b 85 7c de ff ff 89 d6 8b 95 80 de ff ff
0x10a0: 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 95 ac de ff ff 48 63 d0 8b b4 95 b0 de ff ff
0x10c0: 48 63 d1 8b 94 95 b0 de ff ff 48 63 c9 89 b4 8d b0 de ff ff 48 63 c8 89 94 8d b0 de ff ff 83 c0
0x10e0: 01 3d 49 08 00 00 89 85 84 de ff ff 0f 85 7d ff ff ff 48 8b 85 88 de ff ff 49 89 e1 49 81 c1 40
0x1100: a2 f5 ff 4c 89 8d b0 da ff ff 4c 89 cc 8a 48 10 80 e1 01 88 8d 77 9c ff ff 8b 95 c0 e2 ff ff 48
0x1120: 83 c2 01 4c 69 d2 40 01 00 00 4c 89 95 78 9c ff ff 4c 89 cf 4c 01 d7 48 89 bd 98 9c ff ff 8b 95
0x1140: c4 e2 ff ff 48 83 c2 01 4c 69 c2 40 01 00 00 4c 89 85 b8 9c ff ff 4c 89 ce 4c 01 c6 48 89 b5 a0
0x1160: 9c ff ff 4d 89 c3 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c
0x1180: 01 c2 41 c6 04 09 00 4c 89 c9 48 01 d1 0f ae 39 8a 40 03 c0 e8 03 24 01 88 85 22 de ff ff 8b 8d
0x11a0: 98 df ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 4c 89 9d c0 9c ff ff 4c 89 ca 4c 01 da 48 89 95 e8
0x11c0: 9c ff ff 8b 8d 9c df ff ff 48 83 c1 01 4c 69 d1 40 01 00 00 4c 89 95 d0 9c ff ff 4c 89 c9 4c 01
0x11e0: d1 48 89 8d a8 9c ff ff 4c 89 d3 4c 29 db 0f b6 c0 41 89 c0 4c 89 c0 48 0f af c3 4c 01 d8 4d 29
0x1200: d3 4d 0f af c3 4d 01 d0 41 c6 04 01 00 4c 89 c8 4c 01 c0 0f ae 38 8b 85 c8 e5 ff ff 48 83 c0 01
0x1220: 4c 69 c0 40 01 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 90 97 ff ff 4d 89
0x1240: c8 4d 01 d0 0f ae 38 8b 85 cc e5 ff ff 48 83 c0 01 4c 69 d8 40 01 00 00 4d 89 da 49 81 ea 00 01
0x1260: 00 00 4c 89 c8 4c 01 d8 48 89 85 98 97 ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 43 77 02 00 4c 8b 85
0x1280: 88 de ff ff 48 8b 85 b0 da ff ff 0f ae f0 41 8a 48 04 80 e1 01 88 8d 45 de ff ff 8b 95 c0 df ff
0x12a0: ff 48 83 c2 01 4c 69 d2 40 01 00 00 48 89 c7 4c 01 d7 8b 95 c4 df ff ff 48 83 c2 01 4c 69 ca 40
0x12c0: 01 00 00 48 89 c6 4c 01 ce 4d 89 cb 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29
0x12e0: ca 49 0f af d2 4c 01 ca c6 04 08 00 48 89 c1 48 01 d1 0f ae 39 45 8a 48 08 41 80 e1 01 44 88 8d
0x1300: 47 de ff ff 8b 8d c0 e0 ff ff 48 83 c1 01 48 69 d9 40 01 00 00 48 89 c2 48 01 da 8b 8d c4 e0 ff
0x1320: ff 48 83 c1 01 4c 69 d9 40 01 00 00 48 89 c1 4c 01 d9 4d 89 de 49 29 de 45 0f b6 c9 45 89 ca 4d
0x1340: 89 d1 4d 0f af ce 49 01 d9 4c 29 db 4c 0f af d3 4d 01 da 42 c6 04 08 00 49 89 c1 4d 01 d1 41 0f
0x1360: ae 39 45 8a 50 0c 41 80 e2 01 44 88 95 67 de ff ff 44 8b 85 c0 e1 ff ff 49 83 c0 01 4d 69 f0 40
0x1380: 01 00 00 49 89 c0 4d 01 f0 44 8b 8d c4 e1 ff ff 49 83 c1 01 49 69 d9 40 01 00 00 49 89 c1 49 01
0x13a0: d9 49 89 df 4d 29 f7 45 0f b6 d2 45 89 d3 4d 89 da 4d 0f af d7 4d 01 f2 49 29 de 4d 0f af de 49
0x13c0: 01 db 42 c6 04 10 00 49 89 c2 4d 01 da 41 0f ae 3a 44 8b 95 c0 e5 ff ff 49 83 c2 01 4d 69 d2 40
0x13e0: 01 00 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3 4d 01 d3 4c 89 9d 78 97 ff ff 49 89 c2 49 01 da
0x1400: 41 0f ae 3b 44 8b 9d c4 e5 ff ff 49 83 c3 01 4d 69 f3 40 01 00 00 4c 89 f3 48 81 eb 00 01 00 00
0x1420: 49 89 c3 4d 01 f3 4c 89 9d 80 97 ff ff 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48
0x1440: 89 44 24 08 e8 e7 77 02 00 8b 85 94 de ff ff 48 8b 8d 88 de ff ff 4c 8b 9d b0 da ff ff 48 83 c4
0x1460: 10 0f ae f0 8a 51 10 c0 ea 02 80 e2 01 88 95 8f 90 ff ff 8b b5 d0 e2 ff ff 48 83 c6 01 4c 69 d6
0x1480: 40 01 00 00 4c 89 95 90 90 ff ff 4c 89 df 4c 01 d7 48 89 bd a0 90 ff ff 8b b5 d4 e2 ff ff 48 83
0x14a0: c6 01 4c 69 ce 40 01 00 00 4c 89 8d d0 90 ff ff 4c 89 de 4c 01 ce 48 89 b5 a8 90 ff ff 4c 89 cb
0x14c0: 4c 29 d3 0f b6 d2 41 89 d0 4c 89 c2 48 0f af d3 4c 01 d2 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04
0x14e0: 13 00 4c 89 da 4c 01 c2 0f ae 3a 44 8a 41 03 41 c0 e8 05 41 80 e0 01 44 88 85 24 de ff ff 8b 8d
0x1500: a8 df ff ff 48 83 c1 01 4c 69 e9 40 01 00 00 4c 89 da 4c 01 ea 48 89 95 b0 90 ff ff 8b 8d ac df
0x1520: ff ff 48 83 c1 01 4c 69 e1 40 01 00 00 4c 89 d9 4c 01 e1 48 89 8d c8 90 ff ff 4d 89 e2 4d 29 ea
0x1540: 45 0f b6 c0 45 89 c1 4d 89 c8 4d 0f af c2 4d 01 e8 4d 89 ea 4d 29 e2 4d 0f af ca 4d 01 e1 43 c6
0x1560: 04 03 00 4d 89 d8 4d 01 c8 41 0f ae 38 c1 e8 02 24 01 88 85 9f 90 ff ff 44 8b 85 d0 e3 ff ff 49
0x1580: 83 c0 01 4d 69 f0 40 01 00 00 4d 89 d8 4d 01 f0 4c 89 85 b8 90 ff ff 44 8b 8d d4 e3 ff ff 49 83
0x15a0: c1 01 49 69 d9 40 01 00 00 4d 89 d9 49 01 d9 4c 89 8d c0 90 ff ff 49 89 df 4d 29 f7 0f b6 c0 41
0x15c0: 89 c2 4c 89 d0 49 0f af c7 4c 01 f0 4d 89 f7 49 29 df 4d 0f af d7 49 01 da 41 c6 04 03 00 4c 89
0x15e0: d8 4c 01 d0 0f ae 38 8b 85 10 e6 ff ff 48 83 c0 01 4c 69 d0 40 01 00 00 4d 89 d7 49 81 ef 00 01
0x1600: 00 00 4c 89 d8 4c 01 d0 48 89 85 d8 97 ff ff 4d 89 da 4d 01 fa 0f ae 38 8b 85 14 e6 ff ff 48 83
0x1620: c0 01 48 69 c0 40 01 00 00 49 89 c7 49 81 ef 00 01 00 00 49 01 c3 48 8b 85 b0 da ff ff 4c 89 9d
0x1640: e0 97 ff ff 4c 01 f8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 50 78 02 00
0x1660: 8b 85 94 de ff ff 48 8b 8d 88 de ff ff 4c 8b 9d b0 da ff ff 48 83 c4 10 0f ae f0 8a 51 10 d0 ea
0x1680: 80 e2 01 88 95 0f 90 ff ff 8b b5 c8 e2 ff ff 48 83 c6 01 4c 69 d6 40 01 00 00 4c 89 95 10 90 ff
0x16a0: ff 4c 89 df 4c 01 d7 48 89 bd 20 90 ff ff 8b b5 cc e2 ff ff 48 83 c6 01 4c 69 ce 40 01 00 00 4c
0x16c0: 89 8d 50 90 ff ff 4c 89 de 4c 01 ce 48 89 b5 28 90 ff ff 4d 89 cf 4d 29 d7 0f b6 d2 41 89 d0 4c
0x16e0: 89 c2 49 0f af d7 4c 01 d2 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 13 00 4c 89 da 4c 01 c2 0f ae
0x1700: 3a 8a 49 03 c0 e9 04 80 e1 01 88 8d 23 de ff ff 8b 95 a0 df ff ff 48 83 c2 01 4c 69 ca 40 01 00
0x1720: 00 4c 89 8d 60 90 ff ff 4c 89 da 4c 01 ca 48 89 95 30 90 ff ff 8b 95 a4 df ff ff 48 83 c2 01 4c
0x1740: 69 c2 40 01 00 00 4c 89 85 58 90 ff ff 4c 89 da 4c 01 c2 48 89 95 78 90 ff ff 4d 89 c2 4d 29 ca
0x1760: 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0b 00 4c 89
0x1780: d9 48 01 d1 0f ae 39 d1 e8 24 01 88 85 77 90 ff ff 8b 8d c8 e3 ff ff 48 83 c1 01 4c 69 d1 40 01
0x17a0: 00 00 4c 89 95 18 90 ff ff 4d 89 d8 4d 01 d0 4c 89 85 38 90 ff ff 8b 8d cc e3 ff ff 48 83 c1 01
0x17c0: 4c 69 f9 40 01 00 00 4d 89 d9 4d 01 f9 4c 89 8d 40 90 ff ff 4c 89 fa 4c 29 d2 0f b6 c0 89 c1 48
0x17e0: 89 c8 48 0f af c2 48 8b 95 30 90 ff ff 4c 01 d0 4d 29 fa 49 0f af ca 4c 01 f9 41 c6 04 03 00 4c
0x1800: 89 d8 48 01 c8 0f ae 38 8b 85 08 e6 ff ff 48 83 c0 01 4c 69 d0 40 01 00 00 4c 89 d1 48 81 e9 00
0x1820: 01 00 00 4c 89 d8 4c 01 d0 48 89 85 c8 97 ff ff 4d 89 da 49 01 ca 0f ae 38 8b 85 0c e6 ff ff 48
0x1840: 83 c0 01 48 69 c0 40 01 00 00 48 89 c1 48 81 e9 00 01 00 00 49 01 c3 48 8b 85 b0 da ff ff 4c 89
0x1860: 9d d0 97 ff ff 48 01 c8 48 8b 8d 78 90 ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89
0x1880: 44 24 08 e8 f8 78 02 00 48 8b 85 88 de ff ff 4c 8b 8d b0 da ff ff 48 83 c4 10 0f ae f0 8a 48 04
0x18a0: c0 e9 02 80 e1 01 88 8d 27 de ff ff 8b 95 d0 df ff ff 48 83 c2 01 4c 69 d2 40 01 00 00 4c 89 cf
0x18c0: 4c 01 d7 8b 95 d4 df ff ff 48 83 c2 01 4c 69 c2 40 01 00 00 4c 89 ce 4c 01 c6 4d 89 c3 4d 29 d3
0x18e0: 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c 01 c2 41 c6 04 09 00 4c 89
0x1900: c9 48 01 d1 0f ae 39 8a 48 08 c0 e9 02 80 e1 01 88 8d 49 de ff ff 8b 85 d0 e0 ff ff 48 83 c0 01
0x1920: 4c 69 d8 40 01 00 00 4c 89 ca 4c 01 da 8b 85 d4 e0 ff ff 48 83 c0 01 4c 69 d0 40 01 00 00 4c 89
0x1940: c8 4c 01 d0 48 89 85 00 90 ff ff 4c 89 d0 4c 29 d8 0f b6 c9 41 89 c8 4c 89 c1 48 0f af c8 48 8b
0x1960: 85 88 de ff ff 4c 01 d9 4d 29 d3 4d 0f af c3 4d 01 d0 41 c6 04 09 00 4c 89 c9 4c 01 c1 0f ae 39
0x1980: 8a 48 0c c0 e9 02 80 e1 01 88 8d 69 de ff ff 8b 85 d0 e1 ff ff 48 83 c0 01 4c 69 d0 40 01 00 00
0x19a0: 4c 89 95 f8 8f ff ff 4d 89 c8 4d 01 d0 8b 85 d4 e1 ff ff 48 83 c0 01 4c 69 d8 40 01 00 00 4d 01
0x19c0: d9 4c 89 d8 4c 29 d0 0f b6 c9 41 89 ca 4c 89 d1 48 0f af c8 48 8b 85 f8 8f ff ff 48 01 c1 4c 29
0x19e0: d8 4c 0f af d0 48 8b 85 b0 da ff ff 4d 01 da c6 04 08 00 48 89 c1 4c 01 d1 0f ae 39 8b 8d 00 e6
0x1a00: ff ff 48 83 c1 01 4c 69 d1 40 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 48 89 c1 4c 01 d1 48 89 8d
0x1a20: b8 97 ff ff 49 89 c2 4d 01 da 0f ae 39 8b 8d 04 e6 ff ff 48 83 c1 01 48 69 c9 40 01 00 00 49 89
0x1a40: cb 49 81 eb 00 01 00 00 48 01 c8 48 8b 8d 00 90 ff ff 48 89 85 c0 97 ff ff 48 8b 85 b0 da ff ff
0x1a60: 4c 01 d8 4c 8b 9d c0 97 ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 ad
0x1a80: 71 02 00 44 8a 95 0f 90 ff ff 48 8b 85 10 90 ff ff 48 8b 8d 50 90 ff ff 4c 8b 9d 18 90 ff ff 48
0x1aa0: 8b bd 20 90 ff ff 48 8b b5 28 90 ff ff 48 8b 95 30 90 ff ff 4c 8b 85 38 90 ff ff 4c 8b 8d 40 90
0x1ac0: ff ff 48 83 c4 10 0f ae f0 48 29 c1 45 0f b6 d2 4c 89 95 48 90 ff ff 4c 0f af d1 48 8b 8d 50 90
0x1ae0: ff ff 49 01 c2 48 29 c8 48 8b 8d 48 90 ff ff 48 0f af c8 48 8b 85 50 90 ff ff 48 01 c1 48 8b 85
0x1b00: b0 da ff ff 42 c6 04 10 00 4c 8b 95 60 90 ff ff 48 01 c8 48 8b 8d 58 90 ff ff 0f ae 38 8a 85 23
0x1b20: de ff ff 4c 29 d1 0f b6 c0 41 89 c2 4c 89 d0 48 0f af c1 48 8b 8d 60 90 ff ff 48 01 c8 48 8b 8d
0x1b40: 58 90 ff ff 48 89 85 68 90 ff ff 48 8b 85 60 90 ff ff 48 29 c8 4c 0f af d0 48 8b 85 68 90 ff ff
0x1b60: 49 01 ca 48 8b 8d b0 da ff ff c6 04 01 00 8a 85 77 90 ff ff 4c 01 d1 0f ae 39 4c 89 f9 4c 29 d9
0x1b80: 0f b6 c0 41 89 c2 4c 89 d0 48 0f af c1 48 8b 8d 78 90 ff ff 4c 01 d8 4d 29 fb 4d 0f af d3 4c 8b
0x1ba0: 9d b0 da ff ff 4d 01 fa 41 c6 04 03 00 4c 89 d8 4c 01 d0 0f ae 38 8b 85 20 e6 ff ff 48 83 c0 01
0x1bc0: 4c 69 d0 40 01 00 00 4d 89 d7 49 81 ef 00 01 00 00 4c 89 d8 4c 01 d0 48 89 85 f8 97 ff ff 4d 89
0x1be0: da 4d 01 fa 0f ae 38 8b 85 24 e6 ff ff 48 83 c0 01 48 69 c0 40 01 00 00 49 89 c7 49 81 ef 00 01
0x1c00: 00 00 49 01 c3 48 8b 85 b0 da ff ff 4c 89 9d 00 98 ff ff 4c 01 f8 41 0f ae 3b 0f ae f0 48 83 ec
0x1c20: 10 4c 89 14 24 48 89 44 24 08 e8 81 72 02 00 48 8b 85 88 de ff ff 4c 8b 8d b0 da ff ff 48 83 c4
0x1c40: 10 0f ae f0 8a 48 04 d0 e9 80 e1 01 88 8d 46 de ff ff 8b 95 c8 df ff ff 48 83 c2 01 4c 69 d2 40
0x1c60: 01 00 00 4c 89 cf 4c 01 d7 8b 95 cc df ff ff 48 83 c2 01 4c 69 c2 40 01 00 00 4c 89 ce 4c 01 c6
0x1c80: 4d 89 c3 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c 01 c2 41
0x1ca0: c6 04 09 00 4c 89 c9 48 01 d1 0f ae 39 8a 48 08 d0 e9 80 e1 01 88 8d 48 de ff ff 8b 95 c8 e0 ff
0x1cc0: ff 48 83 c2 01 4c 69 da 40 01 00 00 4c 89 ca 4c 01 da 44 8b 85 cc e0 ff ff 49 83 c0 01 4d 69 d0
0x1ce0: 40 01 00 00 4d 89 c8 4d 01 d0 4c 89 85 80 90 ff ff 4d 89 d7 4d 29 df 0f b6 c9 41 89 c8 4c 89 c1
0x1d00: 49 0f af cf 4c 01 d9 4d 29 d3 4d 0f af c3 4d 01 d0 41 c6 04 09 00 4c 89 c9 4c 01 c1 0f ae 39 8a
0x1d20: 40 0c d0 e8 24 01 88 85 68 de ff ff 8b 8d c8 e1 ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 4d 89 c8
0x1d40: 4d 01 d8 8b 8d cc e1 ff ff 48 83 c1 01 4c 69 f9 40 01 00 00 4d 01 f9 4c 89 f9 4c 29 d9 0f b6 c0
0x1d60: 41 89 c2 4c 89 d0 48 0f af c1 48 8b 8d 80 90 ff ff 4c 01 d8 4d 29 fb 4d 0f af d3 4c 8b 9d b0 da
0x1d80: ff ff 4d 01 fa 41 c6 04 03 00 4c 89 d8 4c 01 d0 0f ae 38 8b 85 18 e6 ff ff 48 83 c0 01 4c 69 d0
0x1da0: 40 01 00 00 4d 89 d7 49 81 ef 00 01 00 00 4c 89 d8 4c 01 d0 48 89 85 e8 97 ff ff 4d 89 da 4d 01
0x1dc0: fa 0f ae 38 8b 85 1c e6 ff ff 48 83 c0 01 48 69 c0 40 01 00 00 49 89 c7 49 81 ef 00 01 00 00 49
0x1de0: 01 c3 48 8b 85 b0 da ff ff 4c 89 9d f0 97 ff ff 4c 01 f8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89
0x1e00: 14 24 48 89 44 24 08 e8 24 6e 02 00 44 8a 9d 8f 90 ff ff 48 8b 85 90 90 ff ff 48 8b 8d d0 90 ff
0x1e20: ff 44 8a 95 9f 90 ff ff 48 8b bd a0 90 ff ff 48 8b b5 a8 90 ff ff 48 8b 95 b0 90 ff ff 4c 8b 85
0x1e40: b8 90 ff ff 4c 8b 8d c0 90 ff ff 48 83 c4 10 0f ae f0 48 29 c1 45 0f b6 db 45 89 df 4d 89 fb 4c
0x1e60: 0f af d9 48 8b 8d d0 90 ff ff 49 01 c3 48 29 c8 48 8b 8d c8 90 ff ff 4c 0f af f8 48 8b 85 d0 90
0x1e80: ff ff 49 01 c7 48 8b 85 b0 da ff ff 42 c6 04 18 00 44 8a 9d 24 de ff ff 4c 01 f8 0f ae 38 4c 89
0x1ea0: e0 4c 29 e8 45 0f b6 db 45 89 df 4d 89 fb 4c 0f af d8 48 8b 85 b0 da ff ff 4d 01 eb 4d 29 e5 4d
0x1ec0: 0f af fd 4d 01 e7 42 c6 04 18 00 49 89 c3 4d 01 fb 41 0f ae 3b 49 89 df 4d 29 f7 45 0f b6 d2 45
0x1ee0: 89 d3 4d 89 da 4d 0f af d7 4d 01 f2 49 29 de 4d 0f af de 49 01 db 42 c6 04 10 00 49 89 c2 4d 01
0x1f00: da 41 0f ae 3a 44 8b 95 58 e6 ff ff 49 83 c2 01 4d 69 d2 40 01 00 00 4c 89 d3 48 81 eb 00 01 00
0x1f20: 00 49 89 c3 4d 01 d3 4c 89 9d 18 98 ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 5c e6 ff ff 49
0x1f40: 83 c3 01 4d 69 f3 40 01 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 20 98 ff
0x1f60: ff 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 03 72 02 00 4c 8b 85
0x1f80: 88 de ff ff 48 8b 85 b0 da ff ff 48 83 c4 10 0f ae f0 41 8a 48 04 c0 e9 03 80 e1 01 88 8d 28 de
0x1fa0: ff ff 8b 95 d8 df ff ff 48 83 c2 01 4c 69 d2 40 01 00 00 48 89 c7 4c 01 d7 8b 95 dc df ff ff 48
0x1fc0: 83 c2 01 4c 69 ca 40 01 00 00 48 89 c6 4c 01 ce 4d 89 cb 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f
0x1fe0: af cb 4c 01 d1 4d 29 ca 49 0f af d2 4c 01 ca c6 04 08 00 48 89 c1 48 01 d1 0f ae 39 45 8a 48 08
0x2000: 41 c0 e9 03 41 80 e1 01 44 88 8d 4a de ff ff 8b 8d d8 e0 ff ff 48 83 c1 01 48 69 d9 40 01 00 00
0x2020: 48 89 c2 48 01 da 8b 8d dc e0 ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 48 89 c1 4c 01 d9 4d 89 de
0x2040: 49 29 de 45 0f b6 c9 45 89 ca 4d 89 d1 4d 0f af ce 49 01 d9 4c 29 db 4c 0f af d3 4d 01 da 42 c6
0x2060: 04 08 00 49 89 c1 4d 01 d1 41 0f ae 39 45 8a 50 0c 41 c0 ea 03 41 80 e2 01 44 88 95 6a de ff ff
0x2080: 44 8b 85 d8 e1 ff ff 49 83 c0 01 4d 69 f0 40 01 00 00 49 89 c0 4d 01 f0 44 8b 8d dc e1 ff ff 49
0x20a0: 83 c1 01 49 69 d9 40 01 00 00 49 89 c1 49 01 d9 49 89 df 4d 29 f7 45 0f b6 d2 45 89 d3 4d 89 da
0x20c0: 4d 0f af d7 4d 01 f2 49 29 de 4d 0f af de 49 01 db 42 c6 04 10 00 49 89 c2 4d 01 da 41 0f ae 3a
0x20e0: 44 8b 95 40 e6 ff ff 49 83 c2 01 4d 69 d2 40 01 00 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3 4d
0x2100: 01 d3 4c 89 9d 08 98 ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 44 e6 ff ff 49 83 c3 01 4d 69
0x2120: f3 40 01 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 10 98 ff ff 48 01 d8 41
0x2140: 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 d8 6a 02 00 48 8b 85 88 de ff ff 4c
0x2160: 8b 8d b0 da ff ff 48 83 c4 10 0f ae f0 8a 48 10 c0 e9 03 80 e1 01 88 8d 57 9d ff ff 8b 95 d8 e2
0x2180: ff ff 48 83 c2 01 4c 69 d2 40 01 00 00 4c 89 95 58 9d ff ff 4c 89 cf 4c 01 d7 48 89 bd 60 9d ff
0x21a0: ff 8b 95 dc e2 ff ff 48 83 c2 01 4c 69 c2 40 01 00 00 4c 89 85 98 9d ff ff 4c 89 ce 4c 01 c6 48
0x21c0: 89 b5 68 9d ff ff 4d 89 c3 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f
0x21e0: af d2 4c 01 c2 41 c6 04 09 00 4c 89 c9 48 01 d1 0f ae 39 8a 40 03 c0 e8 06 24 01 88 85 25 de ff
0x2200: ff 8b 8d b0 df ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 4c 89 9d a0 9d ff ff 4c 89 ca 4c 01 da 48
0x2220: 89 95 70 9d ff ff 8b 8d b4 df ff ff 48 83 c1 01 4c 69 d1 40 01 00 00 4c 89 95 b0 9d ff ff 4c 89
0x2240: c9 4c 01 d1 48 89 8d e0 9d ff ff 4c 89 d3 4c 29 db 0f b6 c0 41 89 c0 4c 89 c0 48 0f af c3 4c 01
0x2260: d8 4d 29 d3 4d 0f af c3 4d 01 d0 41 c6 04 01 00 4c 89 c8 4c 01 c0 0f ae 38 8b 85 a0 e6 ff ff 48
0x2280: 83 c0 01 4c 69 c0 40 01 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 38 98 ff
0x22a0: ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 a4 e6 ff ff 48 83 c0 01 4c 69 d8 40 01 00 00 4d 89 da 49 81
0x22c0: ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 40 98 ff ff 4d 01 d1 0f ae 38 0f ae f0 e8 40 71 02 00
0x22e0: 4c 8b 85 88 de ff ff 48 8b 85 b0 da ff ff 0f ae f0 41 8a 48 04 c0 e9 04 80 e1 01 88 8d 29 de ff
0x2300: ff 8b 95 e0 df ff ff 48 83 c2 01 4c 69 d2 40 01 00 00 48 89 c7 4c 01 d7 8b 95 e4 df ff ff 48 83
0x2320: c2 01 4c 69 ca 40 01 00 00 48 89 c6 4c 01 ce 4d 89 cb 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af
0x2340: cb 4c 01 d1 4d 29 ca 49 0f af d2 4c 01 ca c6 04 08 00 48 89 c1 48 01 d1 0f ae 39 45 8a 48 08 41
0x2360: c0 e9 04 41 80 e1 01 44 88 8d 4b de ff ff 8b 8d e0 e0 ff ff 48 83 c1 01 48 69 d9 40 01 00 00 48
0x2380: 89 c2 48 01 da 8b 8d e4 e0 ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 48 89 c1 4c 01 d9 4d 89 de 49
0x23a0: 29 de 45 0f b6 c9 45 89 ca 4d 89 d1 4d 0f af ce 49 01 d9 4c 29 db 4c 0f af d3 4d 01 da 42 c6 04
0x23c0: 08 00 49 89 c1 4d 01 d1 41 0f ae 39 45 8a 50 0c 41 c0 ea 04 41 80 e2 01 44 88 95 6b de ff ff 44
0x23e0: 8b 85 e0 e1 ff ff 49 83 c0 01 4d 69 f0 40 01 00 00 49 89 c0 4d 01 f0 44 8b 8d e4 e1 ff ff 49 83
0x2400: c1 01 49 69 d9 40 01 00 00 49 89 c1 49 01 d9 49 89 df 4d 29 f7 45 0f b6 d2 45 89 d3 4d 89 da 4d
0x2420: 0f af d7 4d 01 f2 49 29 de 4d 0f af de 49 01 db 42 c6 04 10 00 49 89 c2 4d 01 da 41 0f ae 3a 44
0x2440: 8b 95 88 e6 ff ff 49 83 c2 01 4d 69 d2 40 01 00 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3 4d 01
0x2460: d3 4c 89 9d 28 98 ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d 8c e6 ff ff 49 83 c3 01 4d 69 f3
0x2480: 40 01 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 30 98 ff ff 48 01 d8 41 0f
0x24a0: ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 79 67 02 00 44 8b 85 94 de ff ff 48 8b
0x24c0: 8d 88 de ff ff 48 8b 85 b0 da ff ff 48 83 c4 10 0f ae f0 8a 51 10 c0 ea 05 80 e2 01 88 95 df 90
0x24e0: ff ff 8b b5 e8 e2 ff ff 48 83 c6 01 4c 69 de 40 01 00 00 4c 89 9d e0 90 ff ff 48 89 c7 4c 01 df
0x2500: 48 89 bd f0 90 ff ff 8b b5 ec e2 ff ff 48 83 c6 01 4c 69 d6 40 01 00 00 4c 89 95 20 91 ff ff 48
0x2520: 89 c6 4c 01 d6 48 89 b5 f8 90 ff ff 4c 89 d3 4c 29 db 0f b6 d2 41 89 d1 4c 89 ca 48 0f af d3 4c
0x2540: 01 da 4d 29 d3 4d 0f af cb 4d 01 d1 c6 04 10 00 48 89 c2 4c 01 ca 0f ae 3a 44 8a 09 41 80 e1 01
0x2560: 44 88 8d 07 de ff ff 8b 8d c0 de ff ff 48 83 c1 01 48 69 d9 40 01 00 00 48 89 9d 30 91 ff ff 48
0x2580: 89 c2 48 01 da 48 89 95 00 91 ff ff 8b 8d c4 de ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 4c 89 9d
0x25a0: 28 91 ff ff 48 89 c1 4c 01 d9 48 89 8d 48 91 ff ff 4d 89 de 49 29 de 45 0f b6 c9 45 89 ca 4d 89
0x25c0: d1 4d 0f af ce 49 01 d9 4c 29 db 4c 0f af d3 4d 01 da 42 c6 04 08 00 49 89 c1 4d 01 d1 41 0f ae
0x25e0: 39 41 c1 e8 05 45 88 c2 41 80 e2 01 44 88 95 47 91 ff ff 44 8b 85 e8 e3 ff ff 49 83 c0 01 49 69
0x2600: d8 40 01 00 00 48 89 9d e8 90 ff ff 49 89 c0 49 01 d8 4c 89 85 08 91 ff ff 44 8b 8d ec e3 ff ff
0x2620: 49 83 c1 01 4d 69 f9 40 01 00 00 49 89 c1 4d 01 f9 4c 89 8d 10 91 ff ff 4d 89 fe 49 29 de 45 0f
0x2640: b6 d2 45 89 d3 4d 89 da 4d 0f af d6 49 01 da 4c 29 fb 4c 0f af db 4d 01 fb 42 c6 04 10 00 49 89
0x2660: c2 4d 01 da 41 0f ae 3a 44 8b 95 d8 e6 ff ff 49 83 c2 01 4d 69 d2 40 01 00 00 4c 89 d3 48 81 eb
0x2680: 00 01 00 00 49 89 c3 4d 01 d3 4c 89 9d 58 98 ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d dc e6
0x26a0: ff ff 49 83 c3 01 4d 69 f3 40 01 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d
0x26c0: 60 98 ff ff 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 d0 67 02 00
0x26e0: 4c 8b 85 88 de ff ff 48 8b 85 b0 da ff ff 48 83 c4 10 0f ae f0 41 8a 48 04 c0 e9 05 80 e1 01 88
0x2700: 8d 2a de ff ff 8b 95 e8 df ff ff 48 83 c2 01 4c 69 d2 40 01 00 00 48 89 c7 4c 01 d7 8b 95 ec df
0x2720: ff ff 48 83 c2 01 4c 69 ca 40 01 00 00 48 89 c6 4c 01 ce 4d 89 cb 4d 29 d3 0f b6 c9 89 ca 48 89
0x2740: d1 49 0f af cb 4c 01 d1 4d 29 ca 49 0f af d2 4c 01 ca c6 04 08 00 48 89 c1 48 01 d1 0f ae 39 45
0x2760: 8a 48 08 41 c0 e9 05 41 80 e1 01 44 88 8d 4c de ff ff 8b 8d e8 e0 ff ff 48 83 c1 01 48 69 d9 40
0x2780: 01 00 00 48 89 c2 48 01 da 8b 8d ec e0 ff ff 48 83 c1 01 4c 69 d9 40 01 00 00 48 89 c1 4c 01 d9
0x27a0: 4d 89 de 49 29 de 45 0f b6 c9 45 89 ca 4d 89 d1 4d 0f af ce 49 01 d9 4c 29 db 4c 0f af d3 4d 01
0x27c0: da 42 c6 04 08 00 49 89 c1 4d 01 d1 41 0f ae 39 45 8a 50 0c 41 c0 ea 05 41 80 e2 01 44 88 95 6c
0x27e0: de ff ff 44 8b 85 e8 e1 ff ff 49 83 c0 01 4d 69 f0 40 01 00 00 49 89 c0 4d 01 f0
[... 149867 bytes of F0 omitted ...]
0x27166: 8b 8d 3c e5 ff ff 48 83 c1 01 48 69 c9 40 01 00 00 49 89 cb 49 81 eb 00 01 00 00 48 01 c8 48 8b
0x27186: 8d f0 d9 ff ff 48 89 85 20 dc ff ff 48 8b 85 b0 da ff ff 4c 01 d8 4c 8b 9d 20 dc ff ff 41 0f ae
0x271a6: 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 f4 1c 00 00 48 8b bd f8 d9 ff ff 48 8b b5
0x271c6: 00 da ff ff 48 8b 95 08 da ff ff 4c 8b 85 10 da ff ff 4c 8b 8d 18 da ff ff 4c 8b 9d 20 da ff ff
0x271e6: 48 8b 85 b0 da ff ff 48 83 c4 10 0f ae f0 8b 8d 78 e5 ff ff 48 83 c1 01 4c 69 d1 40 01 00 00 4c
0x27206: 89 d1 48 81 e9 00 01 00 00 4c 01 d0 4c 8b 95 b0 da ff ff 48 89 85 f0 dc ff ff 49 01 ca 0f ae 38
0x27226: 8b 85 7c e5 ff ff 48 83 c0 01 48 69 c8 40 01 00 00 48 89 c8 48 2d 00 01 00 00 48 89 85 28 da ff
0x27246: ff 48 8b 85 b0 da ff ff 48 01 c8 48 8b 8d 28 da ff ff 48 89 85 e0 dc ff ff 48 8b 85 b0 da ff ff
0x27266: 48 01 c8 48 8b 8d 30 da ff ff 48 89 85 40 da ff ff 48 8b 85 e0 dc ff ff 0f ae 38 48 8b 85 38 da
0x27286: ff ff 0f ae f0 48 83 ec 20 48 89 04 24 48 8b 85 40 da ff ff 4c 89 5c 24 08 4c 89 54 24 10 48 89
0x272a6: 44 24 18 e8 b2 85 00 00 48 8b bd 48 da ff ff 48 8b b5 50 da ff ff 48 8b 95 58 da ff ff 4c 8b 85
0x272c6: 60 da ff ff 4c 8b 8d 68 da ff ff 48 8b 85 b0 da ff ff 48 83 c4 20 0f ae f0 8b 8d b0 e5 ff ff 48
0x272e6: 83 c1 01 4c 69 d1 40 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 48 89 c1 4c 01 d1 48 89 8d 98 dd ff
0x27306: ff 49 89 c2 4d 01 da 0f ae 39 8b 8d b4 e5 ff ff 48 83 c1 01 48 69 c9 40 01 00 00 49 89 cb 49 81
0x27326: eb 00 01 00 00 48 01 c8 48 8b 8d 70 da ff ff 48 89 85 88 dd ff ff 48 8b 85 b0 da ff ff 4c 01 d8
0x27346: 4c 8b 9d 88 dd ff ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 ca 27 00 00
0x27366: 48 8b 85 b0 da ff ff 48 8b bd 78 da ff ff 48 8b b5 80 da ff ff 48 8b 95 88 da ff ff 4c 8b 85 90
0x27386: da ff ff 4c 8b 8d 98 da ff ff 4c 8b 9d a0 da ff ff 48 83 c4 10 0f ae f0 8b 8d b8 e5 ff ff 48 83
0x273a6: c1 01 4c 69 d1 40 01 00 00 4c 89 d1 48 81 e9 00 01 00 00 4c 01 d0 4c 8b 95 b0 da ff ff 48 89 85
0x273c6: b0 dd ff ff 49 01 ca 0f ae 38 8b 85 bc e5 ff ff 48 83 c0 01 48 69 c8 40 01 00 00 48 89 c8 48 2d
0x273e6: 00 01 00 00 48 89 85 a8 da ff ff 48 8b 85 b0 da ff ff 48 01 c8 48 8b 8d a8 da ff ff 48 89 85 a0
0x27406: dd ff ff 48 8b 85 b0 da ff ff 48 01 c8 48 8b 8d b8 da ff ff 48 89 85 c8 da ff ff 48 8b 85 a0 dd
0x27426: ff ff 0f ae 38 48 8b 85 c0 da ff ff 0f ae f0 48 83 ec 20 48 89 04 24 48 8b 85 c8 da ff ff 4c 89
0x27446: 5c 24 08 4c 89 54 24 10 48 89 44 24 18 e8 58 4a 00 00 48 8b bd d0 da ff ff 48 83 c4 20 0f ae f0
0x27466: e8 15 15 00 00 48 8b bd d8 da ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 e7 dd ff ff e8 fa 14 00 00
0x27486: 48 8b bd e0 da ff ff 8a 8d e7 dd ff ff 48 3d b5 00 00 00 0f 92 c0 30 c8 34 ff 88 85 c7 dd ff ff
0x274a6: e8 d5 14 00 00 48 8b bd e8 da ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 e8 dd ff ff e8 ba 14 00 00
0x274c6: 48 8b bd f0 da ff ff 8a 95 e8 dd ff ff 48 89 c1 8a 85 c7 dd ff ff 48 81 f9 b5 00 00 00 0f 92 c1
0x274e6: 30 d1 80 f1 ff 88 8d c8 dd ff ff 08 c8 88 85 0f db ff ff e8 82 14 00 00 48 8b bd f8 da ff ff 48
0x27506: 3d b5 00 00 00 0f 92 c0 88 85 e9 dd ff ff e8 67 14 00 00 48 8b bd 00 db ff ff 8a 95 e9 dd ff ff
0x27526: 48 89 c1 8a 85 0f db ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d c9 dd ff ff 08 c8
0x27546: 88 85 27 db ff ff e8 2f 14 00 00 48 8b bd 10 db ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 ea dd ff
0x27566: ff e8 14 14 00 00 48 8b bd 18 db ff ff 8a 95 ea dd ff ff 48 89 c1 8a 85 27 db ff ff 48 81 f9 b5
0x27586: 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d ca dd ff ff 08 c8 88 85 3f db ff ff e8 dc 13 00 00 48 8b
0x275a6: bd 28 db ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 eb dd ff ff e8 c1 13 00 00 48 8b bd 30 db ff ff
0x275c6: 8a 95 eb dd ff ff 48 89 c1 8a 85 3f db ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d
0x275e6: cb dd ff ff 08 c8 88 85 57 db ff ff e8 89 13 00 00 48 8b bd 40 db ff ff 48 3d b5 00 00 00 0f 92
0x27606: c0 88 85 ec dd ff ff e8 6e 13 00 00 48 8b bd 48 db ff ff 8a 95 ec dd ff ff 48 89 c1 8a 85 57 db
0x27626: ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d cc dd ff ff 08 c8 88 85 6f db ff ff e8
0x27646: 36 13 00 00 48 8b bd 58 db ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 ed dd ff ff e8 1b 13 00 00 48
0x27666: 8b bd 60 db ff ff 8a 95 ed dd ff ff 48 89 c1 8a 85 6f db ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30
0x27686: d1 80 f1 ff 88 8d cd dd ff ff 08 c8 88 85 87 db ff ff e8 e3 12 00 00 48 8b bd 70 db ff ff 48 3d
0x276a6: b5 00 00 00 0f 92 c0 88 85 ee dd ff ff e8 c8 12 00 00 48 8b bd 78 db ff ff 8a 95 ee dd ff ff 48
0x276c6: 89 c1 8a 85 87 db ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d ce dd ff ff 08 c8 88
0x276e6: 85 9f db ff ff e8 90 12 00 00 48 8b bd 88 db ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 ef dd ff ff
0x27706: e8 75 12 00 00 48 8b bd 90 db ff ff 8a 95 ef dd ff ff 48 89 c1 8a 85 9f db ff ff 48 81 f9 b5 00
0x27726: 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d cf dd ff ff 08 c8 88 85 b7 db ff ff e8 3d 12 00 00 48 8b bd
0x27746: a0 db ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 f0 dd ff ff e8 22 12 00 00 48 8b bd a8 db ff ff
[... 2499 bytes of F0 omitted ...]
0x28128: 8a 85 e0 dd ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 e1 dd ff ff 24 01 c0 e0 02 08 c1 8a 85 e2 dd
0x28148: ff ff 24 01 c0 e0 03 08 c1 8a 85 e3 dd ff ff 24 01 c0 e0 04 08 c1 8a 85 e4 dd ff ff 24 01 c0 e0
0x28168: 05 08 c1 8a 85 e5 dd ff ff 24 01 c0 e0 06 08 c1 8a 85 e6 dd ff ff 24 01 c0 e0 07 08 c1 48 8b 85
0x28188: a0 de ff ff 88 48 03 8a 8d e7 dd ff ff c6 40 04 00 c6 40 05 00 c6 40 06 00 c6 40 07 00 c6 40 08
0x281a8: 00 c6 40 09 00 c6 40 0a 00 c6 40 0b 00 c6 40 0c 00 c6 40 0d 00 c6 40 0e 00 c6 40 0f 00 c6 40 10
0x281c8: 00 c6 40 11 00 c6 40 12 00 c6 40 13 00 8a 85 e8 dd ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 e9 dd
0x281e8: ff ff 24 01 c0 e0 02 08 c1 8a 85 ea dd ff ff 24 01 c0 e0 03 08 c1 8a 85 eb dd ff ff 24 01 c0 e0
0x28208: 04 08 c1 8a 85 ec dd ff ff 24 01 c0 e0 05 08 c1 8a 85 ed dd ff ff 24 01 c0 e0 06 08 c1 8a 85 ee
0x28228: dd ff ff 24 01 c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 08 8a 8d ef dd ff ff 8a 85 f0 dd ff ff 80
0x28248: e1 01 24 01 d0 e0 08 c1 8a 85 f1 dd ff ff 24 01 c0 e0 02 08 c1 8a 85 f2 dd ff ff 24 01 c0 e0 03
0x28268: 08 c1 8a 85 f3 dd ff ff 24 01 c0 e0 04 08 c1 8a 85 f4 dd ff ff 24 01 c0 e0 05 08 c1 8a 85 f5 dd
0x28288: ff ff 24 01 c0 e0 06 08 c1 8a 85 f6 dd ff ff 24 01 c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 01
0x282a8: 8a 8d f7 dd ff ff 8a 85 f8 dd ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 f9 dd ff ff 24 01 c0 e0 02
0x282c8: 08 c1 8a 85 fa dd ff ff 24 01 c0 e0 03 08 c1 8a 85 fb dd ff ff 24 01 c0 e0 04 08 c1 8a 85 fc dd
0x282e8: ff ff 24 01 c0 e0 05 08 c1 8a 85 fd dd ff ff 24 01 c0 e0 06 08 c1 8a 85 fe dd ff ff 24 01 c0 e0
0x28308: 07 08 c1 48 8b 85 98 de ff ff 88 48 02 8a 8d ff dd ff ff 8a 85 00 de ff ff 80 e1 01 24 01 d0 e0
0x28328: 08 c1 8a 85 01 de ff ff 24 01 c0 e0 02 08 c1 8a 85 02 de ff ff 24 01 c0 e0 03 08 c1 8a 85 03 de
0x28348: ff ff 24 01 c0 e0 04 08 c1 8a 85 04 de ff ff 24 01 c0 e0 05 08 c1 8a 85 05 de ff ff 24 01 c0 e0
0x28368: 06 08 c1 8a 85 06 de ff ff 24 01 c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 03 8a 8d 07 de ff ff
0x28388: 8a 85 08 de ff ff d0 e0 08 c1 8a 85 09 de ff ff c0 e0 02 08 c1 8a 85 0a de ff ff c0 e0 03 08 c1
0x283a8: 8a 85 0b de ff ff c0 e0 04 08 c1 8a 85 0c de ff ff c0 e0 05 08 c1 8a 85 0d de ff ff c0 e0 06 08
0x283c8: c1 8a 85 0e de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 04 8a 8d 0f de ff ff 8a 85 10 de
0x283e8: ff ff d0 e0 08 c1 8a 85 11 de ff ff c0 e0 02 08 c1 8a 85 12 de ff ff c0 e0 03 08 c1 8a 85 13 de
0x28408: ff ff c0 e0 04 08 c1 8a 85 14 de ff ff c0 e0 05 08 c1 8a 85 15 de ff ff c0 e0 06 08 c1 8a 85 16
0x28428: de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 05 8a 8d 17 de ff ff 8a 85 18 de ff ff d0 e0
0x28448: 08 c1 8a 85 19 de ff ff c0 e0 02 08 c1 8a 85 1a de ff ff c0 e0 03 08 c1 8a 85 1b de ff ff c0 e0
0x28468: 04 08 c1 8a 85 1c de ff ff c0 e0 05 08 c1 8a 85 1d de ff ff c0 e0 06 08 c1 8a 85 1e de ff ff c0
0x28488: e0 07 08 c1 48 8b 85 98 de ff ff 88 48 06 8a 8d 1f de ff ff 8a 85 20 de ff ff d0 e0 08 c1 8a 85
0x284a8: 21 de ff ff c0 e0 02 08 c1 8a 85 22 de ff ff c0 e0 03 08 c1 8a 85 23 de ff ff c0 e0 04 08 c1 8a
0x284c8: 85 24 de ff ff c0 e0 05 08 c1 8a 85 25 de ff ff c0 e0 06 08 c1 8a 85 26 de ff ff c0 e0 07 08 c1
0x284e8: 48 8b 85 98 de ff ff 88 48 07 8a 8d 27 de ff ff 8a 85 28 de ff ff d0 e0 08 c1 8a 85 29 de ff ff
0x28508: c0 e0 02 08 c1 8a 85 2a de ff ff c0 e0 03 08 c1 8a 85 2b de ff ff c0 e0 04 08 c1 8a 85 2c de ff
0x28528: ff c0 e0 05 08 c1 8a 85 2d de ff ff c0 e0 06 08 c1 8a 85 2e de ff ff c0 e0 07 08 c1 48 8b 85 98
0x28548: de ff ff 88 48 08 8a 8d 2f de ff ff 8a 85 30 de ff ff d0 e0 08 c1 8a 85 31 de ff ff c0 e0 02 08
0x28568: c1 8a 85 32 de ff ff c0 e0 03 08 c1 8a 85 33 de ff ff c0 e0 04 08 c1 8a 85 34 de ff ff c0 e0 05
0x28588: 08 c1 8a 85 35 de ff ff c0 e0 06 08 c1 8a 85 36 de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88
0x285a8: 48 09 8a 8d 37 de ff ff 8a 85 38 de ff ff d0 e0 08 c1 8a 85 39 de ff ff c0 e0 02 08 c1 8a 85 3a
0x285c8: de ff ff c0 e0 03 08 c1 8a 85 3b de ff ff c0 e0 04 08 c1 8a 85 3c de ff ff c0 e0 05 08 c1 8a 85
0x285e8: 3d de ff ff c0 e0 06 08 c1 8a 85 3e de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 0a 8a 8d
0x28608: 3f de ff ff 8a 85 40 de ff ff d0 e0 08 c1 8a 85 41 de ff ff c0 e0 02 08 c1 8a 85 42 de ff ff c0
0x28628: e0 03 08 c1 8a 85 43 de ff ff c0 e0 04 08 c1 8a 85 44 de ff ff c0 e0 05 08 c1 8a 85 45 de ff ff
0x28648: c0 e0 06 08 c1 8a 85 46 de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 0b 8a 8d 47 de ff ff
0x28668: 8a 85 48 de ff ff d0 e0 08 c1 8a 85 49 de ff ff c0 e0 02 08 c1 8a 85 4a de ff ff c0 e0 03 08 c1
0x28688: 8a 85 4b de ff ff c0 e0 04 08 c1 8a 85 4c de ff ff c0 e0 05 08 c1 8a 85 4d de ff ff c0 e0 06 08
0x286a8: c1 8a 85 4e de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 0c 8a 8d 4f de ff ff 8a 85 50 de
0x286c8: ff ff d0 e0 08 c1 8a 85 51 de ff ff c0 e0 02 08 c1 8a 85 52 de ff ff c0 e0 03 08 c1 8a 85 53 de
0x286e8: ff ff c0 e0 04 08 c1 8a 85 54 de ff ff c0 e0 05 08 c1 8a 85 55 de ff ff c0 e0 06 08 c1 8a 85 56
0x28708: de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88 48 0d 8a 8d 57 de ff ff 8a 85 58 de ff ff d0 e0
0x28728: 08 c1 8a 85 59 de ff ff c0 e0 02 08 c1 8a 85 5a de ff ff c0 e0 03 08 c1 8a 85 5b de ff ff c0 e0
0x28748: 04 08 c1 8a 85 5c de ff ff c0 e0 05 08 c1 8a 85 5d de ff ff c0 e0 06 08 c1 8a 85 5e de ff ff c0
0x28768: e0 07 08 c1 48 8b 85 98 de ff ff 88 48 0e 8a 8d 5f de ff ff 8a 85 60 de ff ff d0 e0 08 c1 8a 85
0x28788: 61 de ff ff c0 e0 02 08 c1 8a 85 62 de ff ff c0 e0 03 08 c1 8a 85 63 de ff ff c0 e0 04 08 c1 8a
0x287a8: 85 64 de ff ff c0 e0 05 08 c1 8a 85 65 de ff ff c0 e0 06 08 c1 8a 85 66 de ff ff c0 e0 07 08 c1
0x287c8: 48 8b 85 98 de ff ff 88 48 0f 8a 8d 67 de ff ff 8a 85 68 de ff ff d0 e0 08 c1 8a 85 69 de ff ff
0x287e8: c0 e0 02 08 c1 8a 85 6a de ff ff c0 e0 03 08 c1 8a 85 6b de ff ff c0 e0 04 08 c1 8a 85 6c de ff
0x28808: ff c0 e0 05 08 c1 8a 85 6d de ff ff c0 e0 06 08 c1 8a 85 6e de ff ff c0 e0 07 08 c1 48 8b 85 98
0x28828: de ff ff 88 48 10 8a 8d 6f de ff ff 8a 85 70 de ff ff d0 e0 08 c1 8a 85 71 de ff ff c0 e0 02 08
0x28848: c1 8a 85 72 de ff ff c0 e0 03 08 c1 8a 85 73 de ff ff c0 e0 04 08 c1 8a 85 74 de ff ff c0 e0 05
0x28868: 08 c1 8a 85 75 de ff ff c0 e0 06 08 c1 8a 85 76 de ff ff c0 e0 07 08 c1 48 8b 85 98 de ff ff 88
0x28888: 48 11 8a 8d 77 de ff ff 8a 85 78 de ff ff d0 e0 41 08 c6 8a 85 79 de ff ff c0 e0 02 41 08 c6 8a
0x288a8: 85 7a de ff ff c0 e0 03 41 08 c6 8a 85 7b de ff ff c0 e1 04 41 08 ce 48 8b 8d 98 de ff ff 41 c0
0x288c8: e5 05 45 08 ee 41 c0 e4 06 45 08 e6 41 c0 e7 07 45 08 fe 44 88 71 12 d0 e3 08 da 41 c0 e3 02 44
0x288e8: 08 da 41 c0 e2 03 44 08 d2 41 c0 e1 04 44 08 ca 41 c0 e0 05 44 08 c2 40 c0 e7 06 40 08 fa 40 c0
0x28908: e6 07 40 08 f2 88 51 13 24 01 0f b6 c0 48 8d 65 d8 5b 41 5c 41 5d 41 5e 41 5f 5d c3

== F1  start 0x28940  length 48 bytes ==
0x28940: 48 c7 c1 99 3a 00 00 48 c7 c0 36 e2 00 00 48 c7 c2 a6 0e 00 00 66 f7 f1 66 f7 f1 66 f7 f1 48 01
0x28960: 14 24 c3 66 66 66 66 2e 0f 1f 84 00 00 00 00 00

== F2  start 0x28980  length 40 bytes ==
0x28980: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0x289a0: 24 f8 48 8b 44 24 f8 c3

== F3  start 0x289c0  length 596 bytes ==
0x289c0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 6e ff ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x289e0: b6 09 4c 8d 14 3b 47 8a 94 0a 00 01 00 00 4c 8d 14 33 47 8a 94 02 00 01 00 00 4d 8d 14 3b 47 8a
0x28a00: 94 02 00 01 00 00 4d 8d 14 33 47 8a 94 0a 00 01 00 00
0x28a12: [byte 90 repeated 512 times]
0x28c12: 5b c3

== F4  start 0x28c30  length 622 bytes ==
0x28c30: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 f0 fc ff ff
0x28c50: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 47 8a 94 1a
0x28c70: 00 01 00 00 4d 8d 14 37 47 8a 94 02 00 01 00 00 4d 8d 14 3e 45 8a 94 1a 00 01 00 00 4d 8d 14 36
0x28c90: 47 8a 94 0a 00 01 00 00
0x28c98: [byte 90 repeated 512 times]
0x28e98: 5b 41 5e 41 5f c3

== F5  start 0x28eb0  length 694 bytes ==
0x28eb0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 70 fa ff ff
0x28ed0: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 4d 01 da 47
0x28ef0: 8a 94 02 00 01 00 00 4d 8d 14 3f 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 37 49 01 da 47 8a 94
0x28f10: 02 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 49 01 da 47 8a 94 02 00
0x28f30: 01 00 00 4d 8d 14 3e 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 4d 01 da 47 8a 94 02 00 01 00
0x28f50: 00 4d 8d 14 36 49 01 da 47 8a 94 0a 00 01 00 00
0x28f60: [byte 90 repeated 512 times]
0x29160: 5b 41 5e 41 5f c3

== F6  start 0x29180  length 646 bytes ==
0x29180: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 a0 f7 ff ff
0x291a0: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4f 8d 14 07 47 8a 94 1a
0x291c0: 00 01 00 00 4d 8d 14 3f 47 8a 94 1a 00 01 00 00 4d 8d 14 3f 47 8a 94 02 00 01 00 00 4f 8d 14 0e
0x291e0: 45 8a 94 1a 00 01 00 00 4d 8d 14 36 45 8a 94 1a 00 01 00 00 4d 8d 14 36 47 8a 94 0a 00 01 00 00
0x29200: [byte 90 repeated 512 times]
0x29400: 5b 41 5e 41 5f c3

== F7  start 0x29420  length 576 bytes ==
0x29420: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 0e f5 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x29440: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 47 8a 94 0b 00 01 00 00 45 8a 94 33 00 01 00 00
0x2945e: [byte 90 repeated 512 times]
0x2965e: 5b c3

== F8  start 0x29670  length 606 bytes ==
0x29670: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 b0 f2 ff ff
0x29690: 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00
0x296b0: 45 8a 94 3b 00 01 00 00 45 8a 94 37 00 01 00 00 45 8a 94 3e 00 01 00 00
0x296c8: [byte 90 repeated 512 times]
0x298c8: 5b 41 5e 41 5f c3

== F9  start 0x298e0  length 572 bytes ==
0x298e0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 4e f0 ff ff 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01
0x29900: 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00 45 8a 94 3b 00 01 00 00
0x2991a: [byte 90 repeated 512 times]
0x29b1a: 5b c3

== F10  start 0x29b30  length 694 bytes ==
0x29b30: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 f0 ed ff ff
0x29b50: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 49 01 da 47
0x29b70: 8a 94 02 00 01 00 00 4d 8d 14 3f 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94
0x29b90: 02 00 01 00 00 4d 8d 14 37 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 4d 01 da 47 8a 94 02 00
0x29bb0: 01 00 00 4d 8d 14 3e 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 49 01 da 47 8a 94 02 00 01 00
0x29bd0: 00 4d 8d 14 36 4d 01 da 47 8a 94 0a 00 01 00 00
0x29be0: [byte 90 repeated 512 times]
0x29de0: 5b 41 5e 41 5f c3

== F11  start 0x29e00  length 705 bytes ==
0x29e00: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x29e20: 8b 7c 24 38 4c 8b 74 24 30 e8 12 eb ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x29e40: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 05 00 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d
0x29e60: 54 35 00 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 1c 47
0x29e80: 8a 94 32 00 01 00 00 4f 8d 14 0c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d
0x29ea0: 8d 14 3c 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 0a 00 01 00 00
0x29eb7: [byte 90 repeated 512 times]
0x2a0b7: 5b 41 5c 41 5d 41 5e 41 5f c3

== F12  start 0x2a0e0  length 798 bytes ==
0x2a0e0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2a100: 8b 7c 24 38 4c 8b 74 24 30 e8 32 e8 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2a120: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x2a140: 00 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00
0x2a160: 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 02 00 01 00
0x2a180: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 02 00
0x2a1a0: 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 0a
0x2a1c0: 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94
0x2a1e0: 0a 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 0a 00 01 00 00
0x2a1f4: [byte 90 repeated 512 times]
0x2a3f4: 5b 41 5c 41 5d 41 5e 41 5f c3

== F13  start 0x2a410  length 896 bytes ==
0x2a410: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2a430: 8b 7c 24 38 4c 8b 74 24 30 e8 02 e5 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2a450: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x2a470: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47
0x2a490: 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d
0x2a4b0: 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00
0x2a4d0: 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a
0x2a4f0: 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d
0x2a510: 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c
0x2a530: 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00
0x2a550: 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 0a
0x2a570: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0x2a586: [byte 90 repeated 512 times]
0x2a786: 5b 41 5c 41 5d 41 5e 41 5f c3

== F14  start 0x2a7a0  length 646 bytes ==
0x2a7a0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 80 e1 ff ff
0x2a7c0: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4f 8d 14 0f 45 8a 94 1a
0x2a7e0: 00 01 00 00 4d 8d 14 37 45 8a 94 1a 00 01 00 00 4d 8d 14 37 47 8a 94 0a 00 01 00 00 4f 8d 14 06
0x2a800: 47 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 02 00 01 00 00
0x2a820: [byte 90 repeated 512 times]
0x2aa20: 5b 41 5e 41 5f c3

== F15  start 0x2aa40  length 749 bytes ==
0x2aa40: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2aa60: 8b 7c 24 38 4c 8b 74 24 30 e8 d2 de ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2aa80: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4d 8d 54 3d 00
0x2aaa0: 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00
0x2aac0: 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 1c 47
0x2aae0: 8a 94 32 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94
0x2ab00: 02 00 01 00 00 4d 8d 14 34 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 0a 00
0x2ab20: 01 00 00
0x2ab23: [byte 90 repeated 512 times]
0x2ad23: 5b 41 5c 41 5d 41 5e 41 5f c3

== F16  start 0x2ad40  length 596 bytes ==
0x2ad40: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 ee db ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x2ad60: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 4c 8d 14 33 47 8a 94 0a 00 01 00 00 4d 8d 14 3b 47 8a
0x2ad80: 94 0a 00 01 00 00 4d 8d 14 33 47 8a 94 02 00 01 00 00
0x2ad92: [byte 90 repeated 512 times]
0x2af92: 5b c3

== F17  start 0x2afb0  length 613 bytes ==
0x2afb0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 70 d9 ff ff
0x2afd0: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 37 4d 01 da 47
0x2aff0: 8a 94 02 00 01 00 00 45 8a 94 1e 00 01 00 00 47 8a 94 0e 00 01 00 00 45 8a 94 3e 00 01 00 00
0x2b00f: [byte 90 repeated 512 times]
0x2b20f: 5b 41 5e 41 5f c3

== F18  start 0x2b230  length 678 bytes ==
0x2b230: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2b250: 8b 7c 24 38 4c 8b 74 24 30 e8 e2 d6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2b270: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x2b290: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 47 8a 94 3c 00 01 00 00 45 8a 94 1c
0x2b2b0: 00 01 00 00 4d 8d 14 3c 47 8a 94 0a 00 01 00 00 4d 8d 14 34 47 8a 94 02 00 01 00 00
0x2b2cc: [byte 90 repeated 512 times]
0x2b4cc: 5b 41 5c 41 5d 41 5e 41 5f c3

== F19  start 0x2b4f0  length 896 bytes ==
0x2b4f0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2b510: 8b 7c 24 38 4c 8b 74 24 30 e8 22 d4 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2b530: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x2b550: 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47
0x2b570: 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d
0x2b590: 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0x2b5b0: 4d 8d 54 35 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a
0x2b5d0: 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d
0x2b5f0: 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c
0x2b610: 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0x2b630: 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 0a
0x2b650: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00
0x2b666: [byte 90 repeated 512 times]
0x2b866: 5b 41 5c 41 5d 41 5e 41 5f c3

== F20  start 0x2b880  length 749 bytes ==
0x2b880: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2b8a0: 8b 7c 24 38 4c 8b 74 24 30 e8 92 d0 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2b8c0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4d 8d 54 3d 00
0x2b8e0: 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00
0x2b900: 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 02 00 01 00 00 4f 8d 14 1c 47
0x2b920: 8a 94 32 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 47 8a 94
0x2b940: 02 00 01 00 00 4d 8d 14 34 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 0a 00
0x2b960: 01 00 00
0x2b963: [byte 90 repeated 512 times]
0x2bb63: 5b 41 5c 41 5d 41 5e 41 5f c3

== F21  start 0x2bb80  length 798 bytes ==
0x2bb80: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2bba0: 8b 7c 24 38 4c 8b 74 24 30 e8 92 cd ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2bbc0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d
0x2bbe0: 54 3d 00 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00
0x2bc00: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 0a
0x2bc20: 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a
0x2bc40: 94 02 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 0a
0x2bc60: 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 02 00 01
0x2bc80: 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0x2bc94: [byte 90 repeated 512 times]
0x2be94: 5b 41 5c 41 5d 41 5e 41 5f c3

== F22  start 0x2beb0  length 786 bytes ==
0x2beb0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2bed0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 ca ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2bef0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d
0x2bf10: 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d
0x2bf30: 54 35 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d
0x2bf50: 54 35 00 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14
0x2bf70: 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d
0x2bf90: 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da
0x2bfb0: 47 8a 94 0a 00 01 00 00
0x2bfb8: [byte 90 repeated 512 times]
0x2c1b8: 5b 41 5c 41 5d 41 5e 41 5f c3

== F23  start 0x2c1e0  length 652 bytes ==
0x2c1e0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 40 c7 ff ff
0x2c200: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 4d 01 da 47
0x2c220: 8a 94 02 00 01 00 00 4d 8d 14 37 45 8a 94 1a 00 01 00 00 4d 8d 14 37 47 8a 94 0a 00 01 00 00 4d
0x2c240: 8d 14 3e 45 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 0a 00 01 00 00 4d 8d 14 36 4d 01 da 47 8a
0x2c260: 94 02 00 01 00 00
0x2c266: [byte 90 repeated 512 times]
0x2c466: 5b 41 5e 41 5f c3

== F24  start 0x2c480  length 692 bytes ==
0x2c480: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2c4a0: 8b 7c 24 38 4c 8b 74 24 30 e8 92 c4 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2c4c0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 32 00 01 00 00 4f 8d 54 0d 00
0x2c4e0: 47 8a 94 32 00 01 00 00 4f 8d 54 0d 00 45 8a 94 1a 00 01 00 00 45 8a 94 35 00 01 00 00 4d 8d 14
0x2c500: 3c 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d
0x2c520: 01 da 47 8a 94 02 00 01 00 00
0x2c52a: [byte 90 repeated 512 times]
0x2c72a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F25  start 0x2c750  length 707 bytes ==
0x2c750: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2c770: 8b 7c 24 38 4c 8b 74 24 30 e8 c2 c1 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2c790: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00
0x2c7b0: 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 47 8a 94 3a 00 01
0x2c7d0: 00 00 4d 8d 54 35 00 45 8a 94 1a 00 01 00 00 4f 8d 14 1c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 4d
0x2c7f0: 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 47 8a 94 02 00 01 00 00
0x2c809: [byte 90 repeated 512 times]
0x2ca09: 5b 41 5c 41 5d 41 5e 41 5f c3

== F26  start 0x2ca30  length 724 bytes ==
0x2ca30: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2ca50: 8b 7c 24 38 4c 8b 74 24 30 e8 e2 be ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2ca70: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x2ca90: 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47
0x2cab0: 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 04 47 8a
0x2cad0: 94 1a 00 01 00 00 4f 8d 14 0c 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d
0x2caf0: 14 34 47 8a 94 3a 00 01 00 00
0x2cafa: [byte 90 repeated 512 times]
0x2ccfa: 5b 41 5c 41 5d 41 5e 41 5f c3

== F27  start 0x2cd20  length 636 bytes ==
0x2cd20: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 00 bc ff ff
0x2cd40: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 4d 01 da 47
0x2cd60: 8a 94 02 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94 0a 00 01 00 00 45 8a 94 1e 00 01 00 00 4d 8d
0x2cd80: 14 3e 47 8a 94 0a 00 01 00 00 4d 8d 14 36 47 8a 94 02 00 01 00 00
0x2cd96: [byte 90 repeated 512 times]
0x2cf96: 5b 41 5e 41 5f c3

== F28  start 0x2cfb0  length 692 bytes ==
0x2cfb0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2cfd0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 b9 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2cff0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00
0x2d010: 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00 45 8a 94 1a 00 01 00 00 45 8a 94 35 00 01 00 00 4d 8d 14
0x2d030: 3c 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d
0x2d050: 01 da 47 8a 94 02 00 01 00 00
0x2d05a: [byte 90 repeated 512 times]
0x2d25a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F29  start 0x2d280  length 786 bytes ==
0x2d280: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2d2a0: 8b 7c 24 38 4c 8b 74 24 30 e8 92 b6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2d2c0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d
0x2d2e0: 54 3d 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d
0x2d300: 54 35 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d
0x2d320: 54 35 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14
0x2d340: 3c 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d
0x2d360: 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da
0x2d380: 47 8a 94 02 00 01 00 00
0x2d388: [byte 90 repeated 512 times]
0x2d588: 5b 41 5c 41 5d 41 5e 41 5f c3

== F30  start 0x2d5b0  length 662 bytes ==
0x2d5b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2d5d0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 b3 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2d5f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 35 00 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00
0x2d610: 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 47 8a 94 02 00 01 00 00 4f 8d 14 0c 4d 01 f2 47 8a 94 1a
0x2d630: 00 01 00 00 45 8a 94 3c 00 01 00 00
0x2d63c: [byte 90 repeated 512 times]
0x2d83c: 5b 41 5c 41 5d 41 5e 41 5f c3

== F31  start 0x2d860  length 662 bytes ==
0x2d860: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2d880: 8b 7c 24 38 4c 8b 74 24 30 e8 b2 b0 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2d8a0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 35 00 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00
0x2d8c0: 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 f2 47 8a 94 1a
0x2d8e0: 00 01 00 00 45 8a 94 3c 00 01 00 00
0x2d8ec: [byte 90 repeated 512 times]
0x2daec: 5b 41 5c 41 5d 41 5e 41 5f c3

== F32  start 0x2db10  length 651 bytes ==
0x2db10: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2db30: 8b 7c 24 38 4c 8b 74 24 30 e8 02 ae ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2db50: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x2db70: 00 47 8a 94 3c 00 01 00 00 45 8a 94 1c 00 01 00 00 47 8a 94 0c 00 01 00 00 45 8a 94 34 00 01 00
0x2db90: 00
0x2db91: [byte 90 repeated 512 times]
0x2dd91: 5b 41 5c 41 5d 41 5e 41 5f c3

== F33  start 0x2ddb0  length 618 bytes ==
0x2ddb0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 70 ab ff ff
0x2ddd0: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 37 47 8a 94 1a
0x2ddf0: 00 01 00 00 4d 8d 14 37 47 8a 94 0a 00 01 00 00 4f 8d 14 06 45 8a 94 1a 00 01 00 00 45 8a 94 3e
0x2de10: 00 01 00 00
0x2de14: [byte 90 repeated 512 times]
0x2e014: 5b 41 5e 41 5f c3

== F34  start 0x2e030  length 651 bytes ==
0x2e030: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2e050: 8b 7c 24 38 4c 8b 74 24 30 e8 e2 a8 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2e070: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00
0x2e090: 00 47 8a 94 34 00 01 00 00 47 8a 94 1c 00 01 00 00 47 8a 94 04 00 01 00 00 45 8a 94 3c 00 01 00
0x2e0b0: 00
0x2e0b1: [byte 90 repeated 512 times]
0x2e2b1: 5b 41 5c 41 5d 41 5e 41 5f c3

== F35  start 0x2e2d0  length 786 bytes ==
0x2e2d0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2e2f0: 8b 7c 24 38 4c 8b 74 24 30 e8 42 a6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2e310: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d
0x2e330: 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d
0x2e350: 54 35 00 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d
0x2e370: 54 35 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 14
0x2e390: 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d
0x2e3b0: 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 49 01 da
0x2e3d0: 47 8a 94 0a 00 01 00 00
0x2e3d8: [byte 90 repeated 512 times]
0x2e5d8: 5b 41 5c 41 5d 41 5e 41 5f c3

== F36  start 0x2e600  length 662 bytes ==
0x2e600: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2e620: 8b 7c 24 38 4c 8b 74 24 30 e8 12 a3 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2e640: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 35 00 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00
0x2e660: 47 8a 94 1a 00 01 00 00 4d 8d 54 35 00 47 8a 94 02 00 01 00 00 4f 8d 14 0c 4d 01 f2 45 8a 94 1a
0x2e680: 00 01 00 00 45 8a 94 3c 00 01 00 00
0x2e68c: [byte 90 repeated 512 times]
0x2e88c: 5b 41 5c 41 5d 41 5e 41 5f c3

== F37  start 0x2e8b0  length 661 bytes ==
0x2e8b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2e8d0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 a0 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2e8f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 35 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d
0x2e910: 54 35 00 47 8a 94 02 00 01 00 00 4f 8d 14 0c 47 8a 94 3a 00 01 00 00 4f 8d 14 0c 47 8a 94 1a 00
0x2e930: 01 00 00 45 8a 94 3c 00 01 00 00
0x2e93b: [byte 90 repeated 512 times]
0x2eb3b: 5b 41 5c 41 5d 41 5e 41 5f c3

== F38  start 0x2eb60  length 618 bytes ==
0x2eb60: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 c0 9d ff ff
0x2eb80: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 37 45 8a 94 1a
0x2eba0: 00 01 00 00 4d 8d 14 37 47 8a 94 02 00 01 00 00 4f 8d 14 0e 47 8a 94 1a 00 01 00 00 45 8a 94 3e
0x2ebc0: 00 01 00 00
0x2ebc4: [byte 90 repeated 512 times]
0x2edc4: 5b 41 5e 41 5f c3

== F39  start 0x2ede0  length 576 bytes ==
0x2ede0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 4e 9b ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x2ee00: b6 09 4c 8d 14 33 47 8a 94 02 00 01 00 00 47 8a 94 0b 00 01 00 00 45 8a 94 3b 00 01 00 00
0x2ee1e: [byte 90 repeated 512 times]
0x2f01e: 5b c3

== F40  start 0x2f030  length 646 bytes ==
0x2f030: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 f0 98 ff ff
0x2f050: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4f 8d 14 07 45 8a 94 1a
0x2f070: 00 01 00 00 4d 8d 14 37 45 8a 94 1a 00 01 00 00 4d 8d 14 37 47 8a 94 02 00 01 00 00 4f 8d 14 0e
0x2f090: 47 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 0a 00 01 00 00
0x2f0b0: [byte 90 repeated 512 times]
0x2f2b0: 5b 41 5e 41 5f c3

== F41  start 0x2f2d0  length 718 bytes ==
0x2f2d0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2f2f0: 8b 7c 24 38 4c 8b 74 24 30 e8 42 96 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2f310: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d
0x2f330: 54 3d 00 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d
0x2f350: 54 35 00 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a
0x2f370: 94 02 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 0a
0x2f390: 00 01 00 00
0x2f394: [byte 90 repeated 512 times]
0x2f594: 5b 41 5c 41 5d 41 5e 41 5f c3

== F42  start 0x2f5b0  length 661 bytes ==
0x2f5b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2f5d0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 93 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2f5f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d
0x2f610: 54 3d 00 47 8a 94 02 00 01 00 00 4f 8d 14 0c 47 8a 94 3a 00 01 00 00 4f 8d 14 0c 47 8a 94 1a 00
0x2f630: 01 00 00 45 8a 94 34 00 01 00 00
0x2f63b: [byte 90 repeated 512 times]
0x2f83b: 5b 41 5c 41 5d 41 5e 41 5f c3

== F43  start 0x2f860  length 718 bytes ==
0x2f860: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x2f880: 8b 7c 24 38 4c 8b 74 24 30 e8 b2 90 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x2f8a0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d
0x2f8c0: 54 3d 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d
0x2f8e0: 54 35 00 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a
0x2f900: 94 0a 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 02
0x2f920: 00 01 00 00
0x2f924: [byte 90 repeated 512 times]
0x2fb24: 5b 41 5c 41 5d 41 5e 41 5f c3
```

### disassembly.txt

```
== F0  start 0x1000  length 162084 bytes ==
0x1000: push rbp
0x1001: mov rbp, rsp
0x1004: push r15
0x1006: push r14
0x1008: push r13
0x100a: push r12
0x100c: push rbx
0x100d: sub rsp, 0x6fe8
0x1014: mov qword ptr [rbp - 0x2178], rdi
0x101b: mov dword ptr [rbp - 0x216c], esi
0x1021: mov qword ptr [rbp - 0x2168], rdx
0x1028: mov qword ptr [rbp - 0x2160], rcx
0x102f: call import:rand
0x1034: mov dword ptr [rbp - 0x2154], eax
0x103a: xor eax, eax
0x103c: mov dword ptr [rbp - 0x2158], eax
0x1042: mov ecx, dword ptr [rbp - 0x2158]
0x1048: movsxd rax, ecx
0x104b: mov dword ptr [rbp + rax*4 - 0x2150], ecx
0x1052: add ecx, 1
0x1055: xor eax, eax
0x1057: cmp ecx, 0x84a
0x105d: mov dword ptr [rbp - 0x2158], ecx
0x1063: mov dword ptr [rbp - 0x217c], eax
0x1069: jne 0x1042
0x106f: mov edx, dword ptr [rbp - 0x217c]
0x1075: mov dword ptr [rbp - 0x2184], edx
0x107b: mov eax, dword ptr [rbp - 0x2154]
0x1081: mov dword ptr [rbp - 0x2180], eax
0x1087: mov ecx, 0x84a
0x108c: sub ecx, edx
0x108e: xor edx, edx
0x1090: div ecx
0x1092: mov eax, dword ptr [rbp - 0x2184]
0x1098: mov esi, edx
0x109a: mov edx, dword ptr [rbp - 0x2180]
0x10a0: mov ecx, eax
0x10a2: add ecx, esi
0x10a4: imul edx, edx, 0x19660d
0x10aa: add edx, 0x3c6ef35f
0x10b0: mov dword ptr [rbp - 0x2154], edx
0x10b6: movsxd rdx, eax
0x10b9: mov esi, dword ptr [rbp + rdx*4 - 0x2150]
0x10c0: movsxd rdx, ecx
0x10c3: mov edx, dword ptr [rbp + rdx*4 - 0x2150]
0x10ca: movsxd rcx, ecx
0x10cd: mov dword ptr [rbp + rcx*4 - 0x2150], esi
0x10d4: movsxd rcx, eax
0x10d7: mov dword ptr [rbp + rcx*4 - 0x2150], edx
0x10de: add eax, 1
0x10e1: cmp eax, 0x849
0x10e6: mov dword ptr [rbp - 0x217c], eax
0x10ec: jne 0x106f
0x10f2: mov rax, qword ptr [rbp - 0x2178]
0x10f9: mov r9, rsp
0x10fc: add r9, -0xa5dc0
0x1103: mov qword ptr [rbp - 0x2550], r9
0x110a: mov rsp, r9
0x110d: mov cl, byte ptr [rax + 0x10]
0x1110: and cl, 1
0x1113: mov byte ptr [rbp - 0x6389], cl
0x1119: mov edx, dword ptr [rbp - 0x1d40]
0x111f: add rdx, 1
0x1123: imul r10, rdx, 0x140
0x112a: mov qword ptr [rbp - 0x6388], r10
0x1131: mov rdi, r9
0x1134: add rdi, r10
0x1137: mov qword ptr [rbp - 0x6368], rdi
0x113e: mov edx, dword ptr [rbp - 0x1d3c]
0x1144: add rdx, 1
0x1148: imul r8, rdx, 0x140
0x114f: mov qword ptr [rbp - 0x6348], r8
0x1156: mov rsi, r9
0x1159: add rsi, r8
0x115c: mov qword ptr [rbp - 0x6360], rsi
0x1163: mov r11, r8
0x1166: sub r11, r10
0x1169: movzx ecx, cl
0x116c: mov edx, ecx
0x116e: mov rcx, rdx
0x1171: imul rcx, r11
0x1175: add rcx, r10
0x1178: sub r10, r8
0x117b: imul rdx, r10
0x117f: add rdx, r8
0x1182: mov byte ptr [r9 + rcx], 0
0x1187: mov rcx, r9
0x118a: add rcx, rdx
0x118d: clflush byte ptr [rcx]
0x1190: mov al, byte ptr [rax + 3]
0x1193: shr al, 3
0x1196: and al, 1
0x1198: mov byte ptr [rbp - 0x21de], al
0x119e: mov ecx, dword ptr [rbp - 0x2068]
0x11a4: add rcx, 1
0x11a8: imul r11, rcx, 0x140
0x11af: mov qword ptr [rbp - 0x6340], r11
0x11b6: mov rdx, r9
0x11b9: add rdx, r11
0x11bc: mov qword ptr [rbp - 0x6318], rdx
0x11c3: mov ecx, dword ptr [rbp - 0x2064]
0x11c9: add rcx, 1
0x11cd: imul r10, rcx, 0x140
0x11d4: mov qword ptr [rbp - 0x6330], r10
0x11db: mov rcx, r9
0x11de: add rcx, r10
0x11e1: mov qword ptr [rbp - 0x6358], rcx
0x11e8: mov rbx, r10
0x11eb: sub rbx, r11
0x11ee: movzx eax, al
0x11f1: mov r8d, eax
0x11f4: mov rax, r8
0x11f7: imul rax, rbx
0x11fb: add rax, r11
0x11fe: sub r11, r10
0x1201: imul r8, r11
0x1205: add r8, r10
0x1208: mov byte ptr [r9 + rax], 0
0x120d: mov rax, r9
0x1210: add rax, r8
0x1213: clflush byte ptr [rax]
0x1216: mov eax, dword ptr [rbp - 0x1a38]
0x121c: add rax, 1
0x1220: imul r8, rax, 0x140
0x1227: mov r10, r8
0x122a: sub r10, 0x100
0x1231: mov rax, r9
0x1234: add rax, r8
0x1237: mov qword ptr [rbp - 0x6870], rax
0x123e: mov r8, r9
0x1241: add r8, r10
0x1244: clflush byte ptr [rax]
0x1247: mov eax, dword ptr [rbp - 0x1a34]
0x124d: add rax, 1
0x1251: imul r11, rax, 0x140
0x1258: mov r10, r11
0x125b: sub r10, 0x100
0x1262: mov rax, r9
0x1265: add rax, r11
0x1268: mov qword ptr [rbp - 0x6868], rax
0x126f: add r9, r10
0x1272: clflush byte ptr [rax]
0x1275: mfence
0x1278: call F3
0x127d: mov r8, qword ptr [rbp - 0x2178]
0x1284: mov rax, qword ptr [rbp - 0x2550]
0x128b: mfence
0x128e: mov cl, byte ptr [r8 + 4]
0x1292: and cl, 1
0x1295: mov byte ptr [rbp - 0x21bb], cl
0x129b: mov edx, dword ptr [rbp - 0x2040]
0x12a1: add rdx, 1
0x12a5: imul r10, rdx, 0x140
0x12ac: mov rdi, rax
0x12af: add rdi, r10
0x12b2: mov edx, dword ptr [rbp - 0x203c]
0x12b8: add rdx, 1
0x12bc: imul r9, rdx, 0x140
0x12c3: mov rsi, rax
0x12c6: add rsi, r9
0x12c9: mov r11, r9
0x12cc: sub r11, r10
0x12cf: movzx ecx, cl
0x12d2: mov edx, ecx
0x12d4: mov rcx, rdx
0x12d7: imul rcx, r11
0x12db: add rcx, r10
0x12de: sub r10, r9
0x12e1: imul rdx, r10
0x12e5: add rdx, r9
0x12e8: mov byte ptr [rax + rcx], 0
0x12ec: mov rcx, rax
0x12ef: add rcx, rdx
0x12f2: clflush byte ptr [rcx]
0x12f5: mov r9b, byte ptr [r8 + 8]
0x12f9: and r9b, 1
0x12fd: mov byte ptr [rbp - 0x21b9], r9b
0x1304: mov ecx, dword ptr [rbp - 0x1f40]
0x130a: add rcx, 1
0x130e: imul rbx, rcx, 0x140
0x1315: mov rdx, rax
0x1318: add rdx, rbx
0x131b: mov ecx, dword ptr [rbp - 0x1f3c]
0x1321: add rcx, 1
0x1325: imul r11, rcx, 0x140
0x132c: mov rcx, rax
0x132f: add rcx, r11
0x1332: mov r14, r11
0x1335: sub r14, rbx
0x1338: movzx r9d, r9b
0x133c: mov r10d, r9d
0x133f: mov r9, r10
0x1342: imul r9, r14
0x1346: add r9, rbx
0x1349: sub rbx, r11
0x134c: imul r10, rbx
0x1350: add r10, r11
0x1353: mov byte ptr [rax + r9], 0
0x1358: mov r9, rax
0x135b: add r9, r10
0x135e: clflush byte ptr [r9]
0x1362: mov r10b, byte ptr [r8 + 0xc]
0x1366: and r10b, 1
0x136a: mov byte ptr [rbp - 0x2199], r10b
0x1371: mov r8d, dword ptr [rbp - 0x1e40]
0x1378: add r8, 1
0x137c: imul r14, r8, 0x140
0x1383: mov r8, rax
0x1386: add r8, r14
0x1389: mov r9d, dword ptr [rbp - 0x1e3c]
0x1390: add r9, 1
0x1394: imul rbx, r9, 0x140
0x139b: mov r9, rax
0x139e: add r9, rbx
0x13a1: mov r15, rbx
0x13a4: sub r15, r14
0x13a7: movzx r10d, r10b
0x13ab: mov r11d, r10d
0x13ae: mov r10, r11
0x13b1: imul r10, r15
0x13b5: add r10, r14
0x13b8: sub r14, rbx
0x13bb: imul r11, r14
0x13bf: add r11, rbx
0x13c2: mov byte ptr [rax + r10], 0
0x13c7: mov r10, rax
0x13ca: add r10, r11
0x13cd: clflush byte ptr [r10]
0x13d1: mov r10d, dword ptr [rbp - 0x1a40]
0x13d8: add r10, 1
0x13dc: imul r10, r10, 0x140
0x13e3: mov rbx, r10
0x13e6: sub rbx, 0x100
0x13ed: mov r11, rax
0x13f0: add r11, r10
0x13f3: mov qword ptr [rbp - 0x6888], r11
0x13fa: mov r10, rax
0x13fd: add r10, rbx
0x1400: clflush byte ptr [r11]
0x1404: mov r11d, dword ptr [rbp - 0x1a3c]
0x140b: add r11, 1
0x140f: imul r14, r11, 0x140
0x1416: mov rbx, r14
0x1419: sub rbx, 0x100
0x1420: mov r11, rax
0x1423: add r11, r14
0x1426: mov qword ptr [rbp - 0x6880], r11
0x142d: add rax, rbx
0x1430: clflush byte ptr [r11]
0x1434: mfence
0x1437: sub rsp, 0x10
0x143b: mov qword ptr [rsp], r10
0x143f: mov qword ptr [rsp + 8], rax
0x1444: call F4
0x1449: mov eax, dword ptr [rbp - 0x216c]
0x144f: mov rcx, qword ptr [rbp - 0x2178]
0x1456: mov r11, qword ptr [rbp - 0x2550]
0x145d: add rsp, 0x10
0x1461: mfence
0x1464: mov dl, byte ptr [rcx + 0x10]
0x1467: shr dl, 2
0x146a: and dl, 1
0x146d: mov byte ptr [rbp - 0x6f71], dl
0x1473: mov esi, dword ptr [rbp - 0x1d30]
0x1479: add rsi, 1
0x147d: imul r10, rsi, 0x140
0x1484: mov qword ptr [rbp - 0x6f70], r10
0x148b: mov rdi, r11
0x148e: add rdi, r10
0x1491: mov qword ptr [rbp - 0x6f60], rdi
0x1498: mov esi, dword ptr [rbp - 0x1d2c]
0x149e: add rsi, 1
0x14a2: imul r9, rsi, 0x140
0x14a9: mov qword ptr [rbp - 0x6f30], r9
0x14b0: mov rsi, r11
0x14b3: add rsi, r9
0x14b6: mov qword ptr [rbp - 0x6f58], rsi
0x14bd: mov rbx, r9
0x14c0: sub rbx, r10
0x14c3: movzx edx, dl
0x14c6: mov r8d, edx
0x14c9: mov rdx, r8
0x14cc: imul rdx, rbx
0x14d0: add rdx, r10
0x14d3: sub r10, r9
0x14d6: imul r8, r10
0x14da: add r8, r9
0x14dd: mov byte ptr [r11 + rdx], 0
0x14e2: mov rdx, r11
0x14e5: add rdx, r8
0x14e8: clflush byte ptr [rdx]
0x14eb: mov r8b, byte ptr [rcx + 3]
0x14ef: shr r8b, 5
0x14f3: and r8b, 1
0x14f7: mov byte ptr [rbp - 0x21dc], r8b
0x14fe: mov ecx, dword ptr [rbp - 0x2058]
0x1504: add rcx, 1
0x1508: imul r13, rcx, 0x140
0x150f: mov rdx, r11
0x1512: add rdx, r13
0x1515: mov qword ptr [rbp - 0x6f50], rdx
0x151c: mov ecx, dword ptr [rbp - 0x2054]
0x1522: add rcx, 1
0x1526: imul r12, rcx, 0x140
0x152d: mov rcx, r11
0x1530: add rcx, r12
0x1533: mov qword ptr [rbp - 0x6f38], rcx
0x153a: mov r10, r12
0x153d: sub r10, r13
0x1540: movzx r8d, r8b
0x1544: mov r9d, r8d
0x1547: mov r8, r9
0x154a: imul r8, r10
0x154e: add r8, r13
0x1551: mov r10, r13
0x1554: sub r10, r12
0x1557: imul r9, r10
0x155b: add r9, r12
0x155e: mov byte ptr [r11 + r8], 0
0x1563: mov r8, r11
0x1566: add r8, r9
0x1569: clflush byte ptr [r8]
0x156d: shr eax, 2
0x1570: and al, 1
0x1572: mov byte ptr [rbp - 0x6f61], al
0x1578: mov r8d, dword ptr [rbp - 0x1c30]
0x157f: add r8, 1
0x1583: imul r14, r8, 0x140
0x158a: mov r8, r11
0x158d: add r8, r14
0x1590: mov qword ptr [rbp - 0x6f48], r8
0x1597: mov r9d, dword ptr [rbp - 0x1c2c]
0x159e: add r9, 1
0x15a2: imul rbx, r9, 0x140
0x15a9: mov r9, r11
0x15ac: add r9, rbx
0x15af: mov qword ptr [rbp - 0x6f40], r9
0x15b6: mov r15, rbx
0x15b9: sub r15, r14
0x15bc: movzx eax, al
0x15bf: mov r10d, eax
0x15c2: mov rax, r10
0x15c5: imul rax, r15
0x15c9: add rax, r14
0x15cc: mov r15, r14
0x15cf: sub r15, rbx
0x15d2: imul r10, r15
0x15d6: add r10, rbx
0x15d9: mov byte ptr [r11 + rax], 0
0x15de: mov rax, r11
0x15e1: add rax, r10
0x15e4: clflush byte ptr [rax]
0x15e7: mov eax, dword ptr [rbp - 0x19f0]
0x15ed: add rax, 1
0x15f1: imul r10, rax, 0x140
0x15f8: mov r15, r10
0x15fb: sub r15, 0x100
0x1602: mov rax, r11
0x1605: add rax, r10
0x1608: mov qword ptr [rbp - 0x6828], rax
0x160f: mov r10, r11
0x1612: add r10, r15
0x1615: clflush byte ptr [rax]
0x1618: mov eax, dword ptr [rbp - 0x19ec]
0x161e: add rax, 1
0x1622: imul rax, rax, 0x140
0x1629: mov r15, rax
0x162c: sub r15, 0x100
0x1633: add r11, rax
0x1636: mov rax, qword ptr [rbp - 0x2550]
0x163d: mov qword ptr [rbp - 0x6820], r11
0x1644: add rax, r15
0x1647: clflush byte ptr [r11]
0x164b: mfence
0x164e: sub rsp, 0x10
0x1652: mov qword ptr [rsp], r10
0x1656: mov qword ptr [rsp + 8], rax
0x165b: call F5
0x1660: mov eax, dword ptr [rbp - 0x216c]
0x1666: mov rcx, qword ptr [rbp - 0x2178]
0x166d: mov r11, qword ptr [rbp - 0x2550]
0x1674: add rsp, 0x10
0x1678: mfence
0x167b: mov dl, byte ptr [rcx + 0x10]
0x167e: shr dl, 1
0x1680: and dl, 1
0x1683: mov byte ptr [rbp - 0x6ff1], dl
0x1689: mov esi, dword ptr [rbp - 0x1d38]
0x168f: add rsi, 1
0x1693: imul r10, rsi, 0x140
0x169a: mov qword ptr [rbp - 0x6ff0], r10
0x16a1: mov rdi, r11
0x16a4: add rdi, r10
0x16a7: mov qword ptr [rbp - 0x6fe0], rdi
0x16ae: mov esi, dword ptr [rbp - 0x1d34]
0x16b4: add rsi, 1
0x16b8: imul r9, rsi, 0x140
0x16bf: mov qword ptr [rbp - 0x6fb0], r9
0x16c6: mov rsi, r11
0x16c9: add rsi, r9
0x16cc: mov qword ptr [rbp - 0x6fd8], rsi
0x16d3: mov r15, r9
0x16d6: sub r15, r10
0x16d9: movzx edx, dl
0x16dc: mov r8d, edx
0x16df: mov rdx, r8
0x16e2: imul rdx, r15
0x16e6: add rdx, r10
0x16e9: sub r10, r9
0x16ec: imul r8, r10
0x16f0: add r8, r9
0x16f3: mov byte ptr [r11 + rdx], 0
0x16f8: mov rdx, r11
0x16fb: add rdx, r8
0x16fe: clflush byte ptr [rdx]
0x1701: mov cl, byte ptr [rcx + 3]
0x1704: shr cl, 4
0x1707: and cl, 1
0x170a: mov byte ptr [rbp - 0x21dd], cl
0x1710: mov edx, dword ptr [rbp - 0x2060]
0x1716: add rdx, 1
0x171a: imul r9, rdx, 0x140
0x1721: mov qword ptr [rbp - 0x6fa0], r9
0x1728: mov rdx, r11
0x172b: add rdx, r9
0x172e: mov qword ptr [rbp - 0x6fd0], rdx
0x1735: mov edx, dword ptr [rbp - 0x205c]
0x173b: add rdx, 1
0x173f: imul r8, rdx, 0x140
0x1746: mov qword ptr [rbp - 0x6fa8], r8
0x174d: mov rdx, r11
0x1750: add rdx, r8
0x1753: mov qword ptr [rbp - 0x6f88], rdx
0x175a: mov r10, r8
0x175d: sub r10, r9
0x1760: movzx ecx, cl
0x1763: mov edx, ecx
0x1765: mov rcx, rdx
0x1768: imul rcx, r10
0x176c: add rcx, r9
0x176f: sub r9, r8
0x1772: imul rdx, r9
0x1776: add rdx, r8
0x1779: mov byte ptr [r11 + rcx], 0
0x177e: mov rcx, r11
0x1781: add rcx, rdx
0x1784: clflush byte ptr [rcx]
0x1787: shr eax, 1
0x1789: and al, 1
0x178b: mov byte ptr [rbp - 0x6f89], al
0x1791: mov ecx, dword ptr [rbp - 0x1c38]
0x1797: add rcx, 1
0x179b: imul r10, rcx, 0x140
0x17a2: mov qword ptr [rbp - 0x6fe8], r10
0x17a9: mov r8, r11
0x17ac: add r8, r10
0x17af: mov qword ptr [rbp - 0x6fc8], r8
0x17b6: mov ecx, dword ptr [rbp - 0x1c34]
0x17bc: add rcx, 1
0x17c0: imul r15, rcx, 0x140
0x17c7: mov r9, r11
0x17ca: add r9, r15
0x17cd: mov qword ptr [rbp - 0x6fc0], r9
0x17d4: mov rdx, r15
0x17d7: sub rdx, r10
0x17da: movzx eax, al
0x17dd: mov ecx, eax
0x17df: mov rax, rcx
0x17e2: imul rax, rdx
0x17e6: mov rdx, qword ptr [rbp - 0x6fd0]
0x17ed: add rax, r10
0x17f0: sub r10, r15
0x17f3: imul rcx, r10
0x17f7: add rcx, r15
0x17fa: mov byte ptr [r11 + rax], 0
0x17ff: mov rax, r11
0x1802: add rax, rcx
0x1805: clflush byte ptr [rax]
0x1808: mov eax, dword ptr [rbp - 0x19f8]
0x180e: add rax, 1
0x1812: imul r10, rax, 0x140
0x1819: mov rcx, r10
0x181c: sub rcx, 0x100
0x1823: mov rax, r11
0x1826: add rax, r10
0x1829: mov qword ptr [rbp - 0x6838], rax
0x1830: mov r10, r11
0x1833: add r10, rcx
0x1836: clflush byte ptr [rax]
0x1839: mov eax, dword ptr [rbp - 0x19f4]
0x183f: add rax, 1
0x1843: imul rax, rax, 0x140
0x184a: mov rcx, rax
0x184d: sub rcx, 0x100
0x1854: add r11, rax
0x1857: mov rax, qword ptr [rbp - 0x2550]
0x185e: mov qword ptr [rbp - 0x6830], r11
0x1865: add rax, rcx
0x1868: mov rcx, qword ptr [rbp - 0x6f88]
0x186f: clflush byte ptr [r11]
0x1873: mfence
0x1876: sub rsp, 0x10
0x187a: mov qword ptr [rsp], r10
0x187e: mov qword ptr [rsp + 8], rax
0x1883: call F6
0x1888: mov rax, qword ptr [rbp - 0x2178]
0x188f: mov r9, qword ptr [rbp - 0x2550]
0x1896: add rsp, 0x10
0x189a: mfence
0x189d: mov cl, byte ptr [rax + 4]
0x18a0: shr cl, 2
0x18a3: and cl, 1
0x18a6: mov byte ptr [rbp - 0x21d9], cl
0x18ac: mov edx, dword ptr [rbp - 0x2030]
0x18b2: add rdx, 1
0x18b6: imul r10, rdx, 0x140
0x18bd: mov rdi, r9
0x18c0: add rdi, r10
0x18c3: mov edx, dword ptr [rbp - 0x202c]
0x18c9: add rdx, 1
0x18cd: imul r8, rdx, 0x140
0x18d4: mov rsi, r9
0x18d7: add rsi, r8
0x18da: mov r11, r8
0x18dd: sub r11, r10
0x18e0: movzx ecx, cl
0x18e3: mov edx, ecx
0x18e5: mov rcx, rdx
0x18e8: imul rcx, r11
0x18ec: add rcx, r10
0x18ef: sub r10, r8
0x18f2: imul rdx, r10
0x18f6: add rdx, r8
0x18f9: mov byte ptr [r9 + rcx], 0
0x18fe: mov rcx, r9
0x1901: add rcx, rdx
0x1904: clflush byte ptr [rcx]
0x1907: mov cl, byte ptr [rax + 8]
0x190a: shr cl, 2
0x190d: and cl, 1
0x1910: mov byte ptr [rbp - 0x21b7], cl
0x1916: mov eax, dword ptr [rbp - 0x1f30]
0x191c: add rax, 1
0x1920: imul r11, rax, 0x140
0x1927: mov rdx, r9
0x192a: add rdx, r11
0x192d: mov eax, dword ptr [rbp - 0x1f2c]
0x1933: add rax, 1
0x1937: imul r10, rax, 0x140
0x193e: mov rax, r9
0x1941: add rax, r10
0x1944: mov qword ptr [rbp - 0x7000], rax
0x194b: mov rax, r10
0x194e: sub rax, r11
0x1951: movzx ecx, cl
0x1954: mov r8d, ecx
0x1957: mov rcx, r8
0x195a: imul rcx, rax
0x195e: mov rax, qword ptr [rbp - 0x2178]
0x1965: add rcx, r11
0x1968: sub r11, r10
0x196b: imul r8, r11
0x196f: add r8, r10
0x1972: mov byte ptr [r9 + rcx], 0
0x1977: mov rcx, r9
0x197a: add rcx, r8
0x197d: clflush byte ptr [rcx]
0x1980: mov cl, byte ptr [rax + 0xc]
0x1983: shr cl, 2
0x1986: and cl, 1
0x1989: mov byte ptr [rbp - 0x2197], cl
0x198f: mov eax, dword ptr [rbp - 0x1e30]
0x1995: add rax, 1
0x1999: imul r10, rax, 0x140
0x19a0: mov qword ptr [rbp - 0x7008], r10
0x19a7: mov r8, r9
0x19aa: add r8, r10
0x19ad: mov eax, dword ptr [rbp - 0x1e2c]
0x19b3: add rax, 1
0x19b7: imul r11, rax, 0x140
0x19be: add r9, r11
0x19c1: mov rax, r11
0x19c4: sub rax, r10
0x19c7: movzx ecx, cl
0x19ca: mov r10d, ecx
0x19cd: mov rcx, r10
0x19d0: imul rcx, rax
0x19d4: mov rax, qword ptr [rbp - 0x7008]
0x19db: add rcx, rax
0x19de: sub rax, r11
0x19e1: imul r10, rax
0x19e5: mov rax, qword ptr [rbp - 0x2550]
0x19ec: add r10, r11
0x19ef: mov byte ptr [rax + rcx], 0
0x19f3: mov rcx, rax
0x19f6: add rcx, r10
0x19f9: clflush byte ptr [rcx]
0x19fc: mov ecx, dword ptr [rbp - 0x1a00]
0x1a02: add rcx, 1
0x1a06: imul r10, rcx, 0x140
0x1a0d: mov r11, r10
0x1a10: sub r11, 0x100
0x1a17: mov rcx, rax
0x1a1a: add rcx, r10
0x1a1d: mov qword ptr [rbp - 0x6848], rcx
0x1a24: mov r10, rax
0x1a27: add r10, r11
0x1a2a: clflush byte ptr [rcx]
0x1a2d: mov ecx, dword ptr [rbp - 0x19fc]
0x1a33: add rcx, 1
0x1a37: imul rcx, rcx, 0x140
0x1a3e: mov r11, rcx
0x1a41: sub r11, 0x100
0x1a48: add rax, rcx
0x1a4b: mov rcx, qword ptr [rbp - 0x7000]
0x1a52: mov qword ptr [rbp - 0x6840], rax
0x1a59: mov rax, qword ptr [rbp - 0x2550]
0x1a60: add rax, r11
0x1a63: mov r11, qword ptr [rbp - 0x6840]
0x1a6a: clflush byte ptr [r11]
0x1a6e: mfence
0x1a71: sub rsp, 0x10
0x1a75: mov qword ptr [rsp], r10
0x1a79: mov qword ptr [rsp + 8], rax
0x1a7e: call F4
0x1a83: mov r10b, byte ptr [rbp - 0x6ff1]
0x1a8a: mov rax, qword ptr [rbp - 0x6ff0]
0x1a91: mov rcx, qword ptr [rbp - 0x6fb0]
0x1a98: mov r11, qword ptr [rbp - 0x6fe8]
0x1a9f: mov rdi, qword ptr [rbp - 0x6fe0]
0x1aa6: mov rsi, qword ptr [rbp - 0x6fd8]
0x1aad: mov rdx, qword ptr [rbp - 0x6fd0]
0x1ab4: mov r8, qword ptr [rbp - 0x6fc8]
0x1abb: mov r9, qword ptr [rbp - 0x6fc0]
0x1ac2: add rsp, 0x10
0x1ac6: mfence
0x1ac9: sub rcx, rax
0x1acc: movzx r10d, r10b
0x1ad0: mov qword ptr [rbp - 0x6fb8], r10
0x1ad7: imul r10, rcx
0x1adb: mov rcx, qword ptr [rbp - 0x6fb0]
0x1ae2: add r10, rax
0x1ae5: sub rax, rcx
0x1ae8: mov rcx, qword ptr [rbp - 0x6fb8]
0x1aef: imul rcx, rax
0x1af3: mov rax, qword ptr [rbp - 0x6fb0]
0x1afa: add rcx, rax
0x1afd: mov rax, qword ptr [rbp - 0x2550]
0x1b04: mov byte ptr [rax + r10], 0
0x1b09: mov r10, qword ptr [rbp - 0x6fa0]
0x1b10: add rax, rcx
0x1b13: mov rcx, qword ptr [rbp - 0x6fa8]
0x1b1a: clflush byte ptr [rax]
0x1b1d: mov al, byte ptr [rbp - 0x21dd]
0x1b23: sub rcx, r10
0x1b26: movzx eax, al
0x1b29: mov r10d, eax
0x1b2c: mov rax, r10
0x1b2f: imul rax, rcx
0x1b33: mov rcx, qword ptr [rbp - 0x6fa0]
0x1b3a: add rax, rcx
0x1b3d: mov rcx, qword ptr [rbp - 0x6fa8]
0x1b44: mov qword ptr [rbp - 0x6f98], rax
0x1b4b: mov rax, qword ptr [rbp - 0x6fa0]
0x1b52: sub rax, rcx
0x1b55: imul r10, rax
0x1b59: mov rax, qword ptr [rbp - 0x6f98]
0x1b60: add r10, rcx
0x1b63: mov rcx, qword ptr [rbp - 0x2550]
0x1b6a: mov byte ptr [rcx + rax], 0
0x1b6e: mov al, byte ptr [rbp - 0x6f89]
0x1b74: add rcx, r10
0x1b77: clflush byte ptr [rcx]
0x1b7a: mov rcx, r15
0x1b7d: sub rcx, r11
0x1b80: movzx eax, al
0x1b83: mov r10d, eax
0x1b86: mov rax, r10
0x1b89: imul rax, rcx
0x1b8d: mov rcx, qword ptr [rbp - 0x6f88]
0x1b94: add rax, r11
0x1b97: sub r11, r15
0x1b9a: imul r10, r11
0x1b9e: mov r11, qword ptr [rbp - 0x2550]
0x1ba5: add r10, r15
0x1ba8: mov byte ptr [r11 + rax], 0
0x1bad: mov rax, r11
0x1bb0: add rax, r10
0x1bb3: clflush byte ptr [rax]
0x1bb6: mov eax, dword ptr [rbp - 0x19e0]
0x1bbc: add rax, 1
0x1bc0: imul r10, rax, 0x140
0x1bc7: mov r15, r10
0x1bca: sub r15, 0x100
0x1bd1: mov rax, r11
0x1bd4: add rax, r10
0x1bd7: mov qword ptr [rbp - 0x6808], rax
0x1bde: mov r10, r11
0x1be1: add r10, r15
0x1be4: clflush byte ptr [rax]
0x1be7: mov eax, dword ptr [rbp - 0x19dc]
0x1bed: add rax, 1
0x1bf1: imul rax, rax, 0x140
0x1bf8: mov r15, rax
0x1bfb: sub r15, 0x100
0x1c02: add r11, rax
0x1c05: mov rax, qword ptr [rbp - 0x2550]
0x1c0c: mov qword ptr [rbp - 0x6800], r11
0x1c13: add rax, r15
0x1c16: clflush byte ptr [r11]
0x1c1a: mfence
0x1c1d: sub rsp, 0x10
0x1c21: mov qword ptr [rsp], r10
0x1c25: mov qword ptr [rsp + 8], rax
0x1c2a: call F5
0x1c2f: mov rax, qword ptr [rbp - 0x2178]
0x1c36: mov r9, qword ptr [rbp - 0x2550]
0x1c3d: add rsp, 0x10
0x1c41: mfence
0x1c44: mov cl, byte ptr [rax + 4]
0x1c47: shr cl, 1
0x1c49: and cl, 1
0x1c4c: mov byte ptr [rbp - 0x21ba], cl
0x1c52: mov edx, dword ptr [rbp - 0x2038]
0x1c58: add rdx, 1
0x1c5c: imul r10, rdx, 0x140
0x1c63: mov rdi, r9
0x1c66: add rdi, r10
0x1c69: mov edx, dword ptr [rbp - 0x2034]
0x1c6f: add rdx, 1
0x1c73: imul r8, rdx, 0x140
0x1c7a: mov rsi, r9
0x1c7d: add rsi, r8
0x1c80: mov r11, r8
0x1c83: sub r11, r10
0x1c86: movzx ecx, cl
0x1c89: mov edx, ecx
0x1c8b: mov rcx, rdx
0x1c8e: imul rcx, r11
0x1c92: add rcx, r10
0x1c95: sub r10, r8
0x1c98: imul rdx, r10
0x1c9c: add rdx, r8
0x1c9f: mov byte ptr [r9 + rcx], 0
0x1ca4: mov rcx, r9
0x1ca7: add rcx, rdx
0x1caa: clflush byte ptr [rcx]
0x1cad: mov cl, byte ptr [rax + 8]
0x1cb0: shr cl, 1
0x1cb2: and cl, 1
0x1cb5: mov byte ptr [rbp - 0x21b8], cl
0x1cbb: mov edx, dword ptr [rbp - 0x1f38]
0x1cc1: add rdx, 1
0x1cc5: imul r11, rdx, 0x140
0x1ccc: mov rdx, r9
0x1ccf: add rdx, r11
0x1cd2: mov r8d, dword ptr [rbp - 0x1f34]
0x1cd9: add r8, 1
0x1cdd: imul r10, r8, 0x140
0x1ce4: mov r8, r9
0x1ce7: add r8, r10
0x1cea: mov qword ptr [rbp - 0x6f80], r8
0x1cf1: mov r15, r10
0x1cf4: sub r15, r11
0x1cf7: movzx ecx, cl
0x1cfa: mov r8d, ecx
0x1cfd: mov rcx, r8
0x1d00: imul rcx, r15
0x1d04: add rcx, r11
0x1d07: sub r11, r10
0x1d0a: imul r8, r11
0x1d0e: add r8, r10
0x1d11: mov byte ptr [r9 + rcx], 0
0x1d16: mov rcx, r9
0x1d19: add rcx, r8
0x1d1c: clflush byte ptr [rcx]
0x1d1f: mov al, byte ptr [rax + 0xc]
0x1d22: shr al, 1
0x1d24: and al, 1
0x1d26: mov byte ptr [rbp - 0x2198], al
0x1d2c: mov ecx, dword ptr [rbp - 0x1e38]
0x1d32: add rcx, 1
0x1d36: imul r11, rcx, 0x140
0x1d3d: mov r8, r9
0x1d40: add r8, r11
0x1d43: mov ecx, dword ptr [rbp - 0x1e34]
0x1d49: add rcx, 1
0x1d4d: imul r15, rcx, 0x140
0x1d54: add r9, r15
0x1d57: mov rcx, r15
0x1d5a: sub rcx, r11
0x1d5d: movzx eax, al
0x1d60: mov r10d, eax
0x1d63: mov rax, r10
0x1d66: imul rax, rcx
0x1d6a: mov rcx, qword ptr [rbp - 0x6f80]
0x1d71: add rax, r11
0x1d74: sub r11, r15
0x1d77: imul r10, r11
0x1d7b: mov r11, qword ptr [rbp - 0x2550]
0x1d82: add r10, r15
0x1d85: mov byte ptr [r11 + rax], 0
0x1d8a: mov rax, r11
0x1d8d: add rax, r10
0x1d90: clflush byte ptr [rax]
0x1d93: mov eax, dword ptr [rbp - 0x19e8]
0x1d99: add rax, 1
0x1d9d: imul r10, rax, 0x140
0x1da4: mov r15, r10
0x1da7: sub r15, 0x100
0x1dae: mov rax, r11
0x1db1: add rax, r10
0x1db4: mov qword ptr [rbp - 0x6818], rax
0x1dbb: mov r10, r11
0x1dbe: add r10, r15
0x1dc1: clflush byte ptr [rax]
0x1dc4: mov eax, dword ptr [rbp - 0x19e4]
0x1dca: add rax, 1
0x1dce: imul rax, rax, 0x140
0x1dd5: mov r15, rax
0x1dd8: sub r15, 0x100
0x1ddf: add r11, rax
0x1de2: mov rax, qword ptr [rbp - 0x2550]
0x1de9: mov qword ptr [rbp - 0x6810], r11
0x1df0: add rax, r15
0x1df3: clflush byte ptr [r11]
0x1df7: mfence
0x1dfa: sub rsp, 0x10
0x1dfe: mov qword ptr [rsp], r10
0x1e02: mov qword ptr [rsp + 8], rax
0x1e07: call F4
0x1e0c: mov r11b, byte ptr [rbp - 0x6f71]
0x1e13: mov rax, qword ptr [rbp - 0x6f70]
0x1e1a: mov rcx, qword ptr [rbp - 0x6f30]
0x1e21: mov r10b, byte ptr [rbp - 0x6f61]
0x1e28: mov rdi, qword ptr [rbp - 0x6f60]
0x1e2f: mov rsi, qword ptr [rbp - 0x6f58]
0x1e36: mov rdx, qword ptr [rbp - 0x6f50]
0x1e3d: mov r8, qword ptr [rbp - 0x6f48]
0x1e44: mov r9, qword ptr [rbp - 0x6f40]
0x1e4b: add rsp, 0x10
0x1e4f: mfence
0x1e52: sub rcx, rax
0x1e55: movzx r11d, r11b
0x1e59: mov r15d, r11d
0x1e5c: mov r11, r15
0x1e5f: imul r11, rcx
0x1e63: mov rcx, qword ptr [rbp - 0x6f30]
0x1e6a: add r11, rax
0x1e6d: sub rax, rcx
0x1e70: mov rcx, qword ptr [rbp - 0x6f38]
0x1e77: imul r15, rax
0x1e7b: mov rax, qword ptr [rbp - 0x6f30]
0x1e82: add r15, rax
0x1e85: mov rax, qword ptr [rbp - 0x2550]
0x1e8c: mov byte ptr [rax + r11], 0
0x1e91: mov r11b, byte ptr [rbp - 0x21dc]
0x1e98: add rax, r15
0x1e9b: clflush byte ptr [rax]
0x1e9e: mov rax, r12
0x1ea1: sub rax, r13
0x1ea4: movzx r11d, r11b
0x1ea8: mov r15d, r11d
0x1eab: mov r11, r15
0x1eae: imul r11, rax
0x1eb2: mov rax, qword ptr [rbp - 0x2550]
0x1eb9: add r11, r13
0x1ebc: sub r13, r12
0x1ebf: imul r15, r13
0x1ec3: add r15, r12
0x1ec6: mov byte ptr [rax + r11], 0
0x1ecb: mov r11, rax
0x1ece: add r11, r15
0x1ed1: clflush byte ptr [r11]
0x1ed5: mov r15, rbx
0x1ed8: sub r15, r14
0x1edb: movzx r10d, r10b
0x1edf: mov r11d, r10d
0x1ee2: mov r10, r11
0x1ee5: imul r10, r15
0x1ee9: add r10, r14
0x1eec: sub r14, rbx
0x1eef: imul r11, r14
0x1ef3: add r11, rbx
0x1ef6: mov byte ptr [rax + r10], 0
0x1efb: mov r10, rax
0x1efe: add r10, r11
0x1f01: clflush byte ptr [r10]
0x1f05: mov r10d, dword ptr [rbp - 0x19a8]
0x1f0c: add r10, 1
0x1f10: imul r10, r10, 0x140
0x1f17: mov rbx, r10
0x1f1a: sub rbx, 0x100
0x1f21: mov r11, rax
0x1f24: add r11, r10
0x1f27: mov qword ptr [rbp - 0x67e8], r11
0x1f2e: mov r10, rax
0x1f31: add r10, rbx
0x1f34: clflush byte ptr [r11]
0x1f38: mov r11d, dword ptr [rbp - 0x19a4]
0x1f3f: add r11, 1
0x1f43: imul r14, r11, 0x140
0x1f4a: mov rbx, r14
0x1f4d: sub rbx, 0x100
0x1f54: mov r11, rax
0x1f57: add r11, r14
0x1f5a: mov qword ptr [rbp - 0x67e0], r11
0x1f61: add rax, rbx
0x1f64: clflush byte ptr [r11]
0x1f68: mfence
0x1f6b: sub rsp, 0x10
0x1f6f: mov qword ptr [rsp], r10
0x1f73: mov qword ptr [rsp + 8], rax
0x1f78: call F6
0x1f7d: mov r8, qword ptr [rbp - 0x2178]
0x1f84: mov rax, qword ptr [rbp - 0x2550]
0x1f8b: add rsp, 0x10
0x1f8f: mfence
0x1f92: mov cl, byte ptr [r8 + 4]
0x1f96: shr cl, 3
0x1f99: and cl, 1
0x1f9c: mov byte ptr [rbp - 0x21d8], cl
0x1fa2: mov edx, dword ptr [rbp - 0x2028]
0x1fa8: add rdx, 1
0x1fac: imul r10, rdx, 0x140
0x1fb3: mov rdi, rax
0x1fb6: add rdi, r10
0x1fb9: mov edx, dword ptr [rbp - 0x2024]
0x1fbf: add rdx, 1
0x1fc3: imul r9, rdx, 0x140
0x1fca: mov rsi, rax
0x1fcd: add rsi, r9
0x1fd0: mov r11, r9
0x1fd3: sub r11, r10
0x1fd6: movzx ecx, cl
0x1fd9: mov edx, ecx
0x1fdb: mov rcx, rdx
0x1fde: imul rcx, r11
0x1fe2: add rcx, r10
0x1fe5: sub r10, r9
0x1fe8: imul rdx, r10
0x1fec: add rdx, r9
0x1fef: mov byte ptr [rax + rcx], 0
0x1ff3: mov rcx, rax
0x1ff6: add rcx, rdx
0x1ff9: clflush byte ptr [rcx]
0x1ffc: mov r9b, byte ptr [r8 + 8]
0x2000: shr r9b, 3
0x2004: and r9b, 1
0x2008: mov byte ptr [rbp - 0x21b6], r9b
0x200f: mov ecx, dword ptr [rbp - 0x1f28]
0x2015: add rcx, 1
0x2019: imul rbx, rcx, 0x140
0x2020: mov rdx, rax
0x2023: add rdx, rbx
0x2026: mov ecx, dword ptr [rbp - 0x1f24]
0x202c: add rcx, 1
0x2030: imul r11, rcx, 0x140
0x2037: mov rcx, rax
0x203a: add rcx, r11
0x203d: mov r14, r11
0x2040: sub r14, rbx
0x2043: movzx r9d, r9b
0x2047: mov r10d, r9d
0x204a: mov r9, r10
0x204d: imul r9, r14
0x2051: add r9, rbx
0x2054: sub rbx, r11
0x2057: imul r10, rbx
0x205b: add r10, r11
0x205e: mov byte ptr [rax + r9], 0
0x2063: mov r9, rax
0x2066: add r9, r10
0x2069: clflush byte ptr [r9]
0x206d: mov r10b, byte ptr [r8 + 0xc]
0x2071: shr r10b, 3
0x2075: and r10b, 1
0x2079: mov byte ptr [rbp - 0x2196], r10b
0x2080: mov r8d, dword ptr [rbp - 0x1e28]
0x2087: add r8, 1
0x208b: imul r14, r8, 0x140
0x2092: mov r8, rax
0x2095: add r8, r14
0x2098: mov r9d, dword ptr [rbp - 0x1e24]
0x209f: add r9, 1
0x20a3: imul rbx, r9, 0x140
0x20aa: mov r9, rax
0x20ad: add r9, rbx
0x20b0: mov r15, rbx
0x20b3: sub r15, r14
0x20b6: movzx r10d, r10b
0x20ba: mov r11d, r10d
0x20bd: mov r10, r11
0x20c0: imul r10, r15
0x20c4: add r10, r14
0x20c7: sub r14, rbx
0x20ca: imul r11, r14
0x20ce: add r11, rbx
0x20d1: mov byte ptr [rax + r10], 0
0x20d6: mov r10, rax
0x20d9: add r10, r11
0x20dc: clflush byte ptr [r10]
0x20e0: mov r10d, dword ptr [rbp - 0x19c0]
0x20e7: add r10, 1
0x20eb: imul r10, r10, 0x140
0x20f2: mov rbx, r10
0x20f5: sub rbx, 0x100
0x20fc: mov r11, rax
0x20ff: add r11, r10
0x2102: mov qword ptr [rbp - 0x67f8], r11
0x2109: mov r10, rax
0x210c: add r10, rbx
0x210f: clflush byte ptr [r11]
0x2113: mov r11d, dword ptr [rbp - 0x19bc]
0x211a: add r11, 1
0x211e: imul r14, r11, 0x140
0x2125: mov rbx, r14
0x2128: sub rbx, 0x100
0x212f: mov r11, rax
0x2132: add r11, r14
0x2135: mov qword ptr [rbp - 0x67f0], r11
0x213c: add rax, rbx
0x213f: clflush byte ptr [r11]
0x2143: mfence
0x2146: sub rsp, 0x10
0x214a: mov qword ptr [rsp], r10
0x214e: mov qword ptr [rsp + 8], rax
0x2153: call F4
0x2158: mov rax, qword ptr [rbp - 0x2178]
0x215f: mov r9, qword ptr [rbp - 0x2550]
0x2166: add rsp, 0x10
0x216a: mfence
0x216d: mov cl, byte ptr [rax + 0x10]
0x2170: shr cl, 3
0x2173: and cl, 1
0x2176: mov byte ptr [rbp - 0x62a9], cl
0x217c: mov edx, dword ptr [rbp - 0x1d28]
0x2182: add rdx, 1
0x2186: imul r10, rdx, 0x140
0x218d: mov qword ptr [rbp - 0x62a8], r10
0x2194: mov rdi, r9
0x2197: add rdi, r10
0x219a: mov qword ptr [rbp - 0x62a0], rdi
0x21a1: mov edx, dword ptr [rbp - 0x1d24]
0x21a7: add rdx, 1
0x21ab: imul r8, rdx, 0x140
0x21b2: mov qword ptr [rbp - 0x6268], r8
0x21b9: mov rsi, r9
0x21bc: add rsi, r8
0x21bf: mov qword ptr [rbp - 0x6298], rsi
0x21c6: mov r11, r8
0x21c9: sub r11, r10
0x21cc: movzx ecx, cl
0x21cf: mov edx, ecx
0x21d1: mov rcx, rdx
0x21d4: imul rcx, r11
0x21d8: add rcx, r10
0x21db: sub r10, r8
0x21de: imul rdx, r10
0x21e2: add rdx, r8
0x21e5: mov byte ptr [r9 + rcx], 0
0x21ea: mov rcx, r9
0x21ed: add rcx, rdx
0x21f0: clflush byte ptr [rcx]
0x21f3: mov al, byte ptr [rax + 3]
0x21f6: shr al, 6
0x21f9: and al, 1
0x21fb: mov byte ptr [rbp - 0x21db], al
0x2201: mov ecx, dword ptr [rbp - 0x2050]
0x2207: add rcx, 1
0x220b: imul r11, rcx, 0x140
0x2212: mov qword ptr [rbp - 0x6260], r11
0x2219: mov rdx, r9
0x221c: add rdx, r11
0x221f: mov qword ptr [rbp - 0x6290], rdx
0x2226: mov ecx, dword ptr [rbp - 0x204c]
0x222c: add rcx, 1
0x2230: imul r10, rcx, 0x140
0x2237: mov qword ptr [rbp - 0x6250], r10
0x223e: mov rcx, r9
0x2241: add rcx, r10
0x2244: mov qword ptr [rbp - 0x6220], rcx
0x224b: mov rbx, r10
0x224e: sub rbx, r11
0x2251: movzx eax, al
0x2254: mov r8d, eax
0x2257: mov rax, r8
0x225a: imul rax, rbx
0x225e: add rax, r11
0x2261: sub r11, r10
0x2264: imul r8, r11
0x2268: add r8, r10
0x226b: mov byte ptr [r9 + rax], 0
0x2270: mov rax, r9
0x2273: add rax, r8
0x2276: clflush byte ptr [rax]
0x2279: mov eax, dword ptr [rbp - 0x1960]
0x227f: add rax, 1
0x2283: imul r8, rax, 0x140
0x228a: mov r10, r8
0x228d: sub r10, 0x100
0x2294: mov rax, r9
0x2297: add rax, r8
0x229a: mov qword ptr [rbp - 0x67c8], rax
0x22a1: mov r8, r9
0x22a4: add r8, r10
0x22a7: clflush byte ptr [rax]
0x22aa: mov eax, dword ptr [rbp - 0x195c]
0x22b0: add rax, 1
0x22b4: imul r11, rax, 0x140
0x22bb: mov r10, r11
0x22be: sub r10, 0x100
0x22c5: mov rax, r9
0x22c8: add rax, r11
0x22cb: mov qword ptr [rbp - 0x67c0], rax
0x22d2: add r9, r10
0x22d5: clflush byte ptr [rax]
0x22d8: mfence
0x22db: call F7
0x22e0: mov r8, qword ptr [rbp - 0x2178]
0x22e7: mov rax, qword ptr [rbp - 0x2550]
0x22ee: mfence
0x22f1: mov cl, byte ptr [r8 + 4]
0x22f5: shr cl, 4
0x22f8: and cl, 1
0x22fb: mov byte ptr [rbp - 0x21d7], cl
0x2301: mov edx, dword ptr [rbp - 0x2020]
0x2307: add rdx, 1
0x230b: imul r10, rdx, 0x140
0x2312: mov rdi, rax
0x2315: add rdi, r10
0x2318: mov edx, dword ptr [rbp - 0x201c]
0x231e: add rdx, 1
0x2322: imul r9, rdx, 0x140
0x2329: mov rsi, rax
0x232c: add rsi, r9
0x232f: mov r11, r9
0x2332: sub r11, r10
0x2335: movzx ecx, cl
0x2338: mov edx, ecx
0x233a: mov rcx, rdx
0x233d: imul rcx, r11
0x2341: add rcx, r10
0x2344: sub r10, r9
0x2347: imul rdx, r10
0x234b: add rdx, r9
0x234e: mov byte ptr [rax + rcx], 0
0x2352: mov rcx, rax
0x2355: add rcx, rdx
0x2358: clflush byte ptr [rcx]
0x235b: mov r9b, byte ptr [r8 + 8]
0x235f: shr r9b, 4
0x2363: and r9b, 1
0x2367: mov byte ptr [rbp - 0x21b5], r9b
0x236e: mov ecx, dword ptr [rbp - 0x1f20]
0x2374: add rcx, 1
0x2378: imul rbx, rcx, 0x140
0x237f: mov rdx, rax
0x2382: add rdx, rbx
0x2385: mov ecx, dword ptr [rbp - 0x1f1c]
0x238b: add rcx, 1
0x238f: imul r11, rcx, 0x140
0x2396: mov rcx, rax
0x2399: add rcx, r11
0x239c: mov r14, r11
0x239f: sub r14, rbx
0x23a2: movzx r9d, r9b
0x23a6: mov r10d, r9d
0x23a9: mov r9, r10
0x23ac: imul r9, r14
0x23b0: add r9, rbx
0x23b3: sub rbx, r11
0x23b6: imul r10, rbx
0x23ba: add r10, r11
0x23bd: mov byte ptr [rax + r9], 0
0x23c2: mov r9, rax
0x23c5: add r9, r10
0x23c8: clflush byte ptr [r9]
0x23cc: mov r10b, byte ptr [r8 + 0xc]
0x23d0: shr r10b, 4
0x23d4: and r10b, 1
0x23d8: mov byte ptr [rbp - 0x2195], r10b
0x23df: mov r8d, dword ptr [rbp - 0x1e20]
0x23e6: add r8, 1
0x23ea: imul r14, r8, 0x140
0x23f1: mov r8, rax
0x23f4: add r8, r14
0x23f7: mov r9d, dword ptr [rbp - 0x1e1c]
0x23fe: add r9, 1
0x2402: imul rbx, r9, 0x140
0x2409: mov r9, rax
0x240c: add r9, rbx
0x240f: mov r15, rbx
0x2412: sub r15, r14
0x2415: movzx r10d, r10b
0x2419: mov r11d, r10d
0x241c: mov r10, r11
0x241f: imul r10, r15
0x2423: add r10, r14
0x2426: sub r14, rbx
0x2429: imul r11, r14
0x242d: add r11, rbx
0x2430: mov byte ptr [rax + r10], 0
0x2435: mov r10, rax
0x2438: add r10, r11
0x243b: clflush byte ptr [r10]
0x243f: mov r10d, dword ptr [rbp - 0x1978]
0x2446: add r10, 1
0x244a: imul r10, r10, 0x140
0x2451: mov rbx, r10
0x2454: sub rbx, 0x100
0x245b: mov r11, rax
0x245e: add r11, r10
0x2461: mov qword ptr [rbp - 0x67d8], r11
0x2468: mov r10, rax
0x246b: add r10, rbx
0x246e: clflush byte ptr [r11]
0x2472: mov r11d, dword ptr [rbp - 0x1974]
0x2479: add r11, 1
0x247d: imul r14, r11, 0x140
0x2484: mov rbx, r14
0x2487: sub rbx, 0x100
0x248e: mov r11, rax
0x2491: add r11, r14
0x2494: mov qword ptr [rbp - 0x67d0], r11
0x249b: add rax, rbx
0x249e: clflush byte ptr [r11]
0x24a2: mfence
0x24a5: sub rsp, 0x10
0x24a9: mov qword ptr [rsp], r10
0x24ad: mov qword ptr [rsp + 8], rax
0x24b2: call F4
0x24b7: mov r8d, dword ptr [rbp - 0x216c]
0x24be: mov rcx, qword ptr [rbp - 0x2178]
0x24c5: mov rax, qword ptr [rbp - 0x2550]
0x24cc: add rsp, 0x10
0x24d0: mfence
0x24d3: mov dl, byte ptr [rcx + 0x10]
0x24d6: shr dl, 5
0x24d9: and dl, 1
0x24dc: mov byte ptr [rbp - 0x6f21], dl
0x24e2: mov esi, dword ptr [rbp - 0x1d18]
0x24e8: add rsi, 1
0x24ec: imul r11, rsi, 0x140
0x24f3: mov qword ptr [rbp - 0x6f20], r11
0x24fa: mov rdi, rax
0x24fd: add rdi, r11
0x2500: mov qword ptr [rbp - 0x6f10], rdi
0x2507: mov esi, dword ptr [rbp - 0x1d14]
0x250d: add rsi, 1
0x2511: imul r10, rsi, 0x140
0x2518: mov qword ptr [rbp - 0x6ee0], r10
0x251f: mov rsi, rax
0x2522: add rsi, r10
0x2525: mov qword ptr [rbp - 0x6f08], rsi
0x252c: mov rbx, r10
0x252f: sub rbx, r11
0x2532: movzx edx, dl
0x2535: mov r9d, edx
0x2538: mov rdx, r9
0x253b: imul rdx, rbx
0x253f: add rdx, r11
0x2542: sub r11, r10
0x2545: imul r9, r11
0x2549: add r9, r10
0x254c: mov byte ptr [rax + rdx], 0
0x2550: mov rdx, rax
0x2553: add rdx, r9
0x2556: clflush byte ptr [rdx]
0x2559: mov r9b, byte ptr [rcx]
0x255c: and r9b, 1
0x2560: mov byte ptr [rbp - 0x21f9], r9b
0x2567: mov ecx, dword ptr [rbp - 0x2140]
0x256d: add rcx, 1
0x2571: imul rbx, rcx, 0x140
0x2578: mov qword ptr [rbp - 0x6ed0], rbx
0x257f: mov rdx, rax
0x2582: add rdx, rbx
0x2585: mov qword ptr [rbp - 0x6f00], rdx
0x258c: mov ecx, dword ptr [rbp - 0x213c]
0x2592: add rcx, 1
0x2596: imul r11, rcx, 0x140
0x259d: mov qword ptr [rbp - 0x6ed8], r11
0x25a4: mov rcx, rax
0x25a7: add rcx, r11
0x25aa: mov qword ptr [rbp - 0x6eb8], rcx
0x25b1: mov r14, r11
0x25b4: sub r14, rbx
0x25b7: movzx r9d, r9b
0x25bb: mov r10d, r9d
0x25be: mov r9, r10
0x25c1: imul r9, r14
0x25c5: add r9, rbx
0x25c8: sub rbx, r11
0x25cb: imul r10, rbx
0x25cf: add r10, r11
0x25d2: mov byte ptr [rax + r9], 0
0x25d7: mov r9, rax
0x25da: add r9, r10
0x25dd: clflush byte ptr [r9]
0x25e1: shr r8d, 5
0x25e5: mov r10b, r8b
0x25e8: and r10b, 1
0x25ec: mov byte ptr [rbp - 0x6eb9], r10b
0x25f3: mov r8d, dword ptr [rbp - 0x1c18]
0x25fa: add r8, 1
0x25fe: imul rbx, r8, 0x140
0x2605: mov qword ptr [rbp - 0x6f18], rbx
0x260c: mov r8, rax
0x260f: add r8, rbx
0x2612: mov qword ptr [rbp - 0x6ef8], r8
0x2619: mov r9d, dword ptr [rbp - 0x1c14]
0x2620: add r9, 1
0x2624: imul r15, r9, 0x140
0x262b: mov r9, rax
0x262e: add r9, r15
0x2631: mov qword ptr [rbp - 0x6ef0], r9
0x2638: mov r14, r15
0x263b: sub r14, rbx
0x263e: movzx r10d, r10b
0x2642: mov r11d, r10d
0x2645: mov r10, r11
0x2648: imul r10, r14
0x264c: add r10, rbx
0x264f: sub rbx, r15
0x2652: imul r11, rbx
0x2656: add r11, r15
0x2659: mov byte ptr [rax + r10], 0
0x265e: mov r10, rax
0x2661: add r10, r11
0x2664: clflush byte ptr [r10]
0x2668: mov r10d, dword ptr [rbp - 0x1928]
0x266f: add r10, 1
0x2673: imul r10, r10, 0x140
0x267a: mov rbx, r10
0x267d: sub rbx, 0x100
0x2684: mov r11, rax
0x2687: add r11, r10
0x268a: mov qword ptr [rbp - 0x67a8], r11
0x2691: mov r10, rax
0x2694: add r10, rbx
0x2697: clflush byte ptr [r11]
0x269b: mov r11d, dword ptr [rbp - 0x1924]
0x26a2: add r11, 1
0x26a6: imul r14, r11, 0x140
0x26ad: mov rbx, r14
0x26b0: sub rbx, 0x100
0x26b7: mov r11, rax
0x26ba: add r11, r14
0x26bd: mov qword ptr [rbp - 0x67a0], r11
0x26c4: add rax, rbx
0x26c7: clflush byte ptr [r11]
0x26cb: mfence
0x26ce: sub rsp, 0x10
0x26d2: mov qword ptr [rsp], r10
0x26d6: mov qword ptr [rsp + 8], rax
0x26db: call F5
0x26e0: mov r8, qword ptr [rbp - 0x2178]
0x26e7: mov rax, qword ptr [rbp - 0x2550]
0x26ee: add rsp, 0x10
0x26f2: mfence
0x26f5: mov cl, byte ptr [r8 + 4]
0x26f9: shr cl, 5
0x26fc: and cl, 1
0x26ff: mov byte ptr [rbp - 0x21d6], cl
0x2705: mov edx, dword ptr [rbp - 0x2018]
0x270b: add rdx, 1
0x270f: imul r10, rdx, 0x140
0x2716: mov rdi, rax
0x2719: add rdi, r10
0x271c: mov edx, dword ptr [rbp - 0x2014]
0x2722: add rdx, 1
0x2726: imul r9, rdx, 0x140
0x272d: mov rsi, rax
0x2730: add rsi, r9
0x2733: mov r11, r9
0x2736: sub r11, r10
0x2739: movzx ecx, cl
0x273c: mov edx, ecx
0x273e: mov rcx, rdx
0x2741: imul rcx, r11
0x2745: add rcx, r10
0x2748: sub r10, r9
0x274b: imul rdx, r10
0x274f: add rdx, r9
0x2752: mov byte ptr [rax + rcx], 0
0x2756: mov rcx, rax
0x2759: add rcx, rdx
0x275c: clflush byte ptr [rcx]
0x275f: mov r9b, byte ptr [r8 + 8]
0x2763: shr r9b, 5
0x2767: and r9b, 1
0x276b: mov byte ptr [rbp - 0x21b4], r9b
0x2772: mov ecx, dword ptr [rbp - 0x1f18]
0x2778: add rcx, 1
0x277c: imul rbx, rcx, 0x140
0x2783: mov rdx, rax
0x2786: add rdx, rbx
0x2789: mov ecx, dword ptr [rbp - 0x1f14]
0x278f: add rcx, 1
0x2793: imul r11, rcx, 0x140
0x279a: mov rcx, rax
0x279d: add rcx, r11
0x27a0: mov r14, r11
0x27a3: sub r14, rbx
0x27a6: movzx r9d, r9b
0x27aa: mov r10d, r9d
0x27ad: mov r9, r10
0x27b0: imul r9, r14
0x27b4: add r9, rbx
0x27b7: sub rbx, r11
0x27ba: imul r10, rbx
0x27be: add r10, r11
0x27c1: mov byte ptr [rax + r9], 0
0x27c6: mov r9, rax
0x27c9: add r9, r10
0x27cc: clflush byte ptr [r9]
0x27d0: mov r10b, byte ptr [r8 + 0xc]
0x27d4: shr r10b, 5
0x27d8: and r10b, 1
0x27dc: mov byte ptr [rbp - 0x2194], r10b
0x27e3: mov r8d, dword ptr [rbp - 0x1e18]
0x27ea: add r8, 1
0x27ee: imul r14, r8, 0x140
0x27f5: mov r8, rax
0x27f8: add r8, r14
[... 149867 bytes of F0 omitted ...]
0x27166: mov ecx, dword ptr [rbp - 0x1ac4]
0x2716c: add rcx, 1
0x27170: imul rcx, rcx, 0x140
0x27177: mov r11, rcx
0x2717a: sub r11, 0x100
0x27181: add rax, rcx
0x27184: mov rcx, qword ptr [rbp - 0x2610]
0x2718b: mov qword ptr [rbp - 0x23e0], rax
0x27192: mov rax, qword ptr [rbp - 0x2550]
0x27199: add rax, r11
0x2719c: mov r11, qword ptr [rbp - 0x23e0]
0x271a3: clflush byte ptr [r11]
0x271a7: mfence
0x271aa: sub rsp, 0x10
0x271ae: mov qword ptr [rsp], r10
0x271b2: mov qword ptr [rsp + 8], rax
0x271b7: call F5
0x271bc: mov rdi, qword ptr [rbp - 0x2608]
0x271c3: mov rsi, qword ptr [rbp - 0x2600]
0x271ca: mov rdx, qword ptr [rbp - 0x25f8]
0x271d1: mov r8, qword ptr [rbp - 0x25f0]
0x271d8: mov r9, qword ptr [rbp - 0x25e8]
0x271df: mov r11, qword ptr [rbp - 0x25e0]
0x271e6: mov rax, qword ptr [rbp - 0x2550]
0x271ed: add rsp, 0x10
0x271f1: mfence
0x271f4: mov ecx, dword ptr [rbp - 0x1a88]
0x271fa: add rcx, 1
0x271fe: imul r10, rcx, 0x140
0x27205: mov rcx, r10
0x27208: sub rcx, 0x100
0x2720f: add rax, r10
0x27212: mov r10, qword ptr [rbp - 0x2550]
0x27219: mov qword ptr [rbp - 0x2310], rax
0x27220: add r10, rcx
0x27223: clflush byte ptr [rax]
0x27226: mov eax, dword ptr [rbp - 0x1a84]
0x2722c: add rax, 1
0x27230: imul rcx, rax, 0x140
0x27237: mov rax, rcx
0x2723a: sub rax, 0x100
0x27240: mov qword ptr [rbp - 0x25d8], rax
0x27247: mov rax, qword ptr [rbp - 0x2550]
0x2724e: add rax, rcx
0x27251: mov rcx, qword ptr [rbp - 0x25d8]
0x27258: mov qword ptr [rbp - 0x2320], rax
0x2725f: mov rax, qword ptr [rbp - 0x2550]
0x27266: add rax, rcx
0x27269: mov rcx, qword ptr [rbp - 0x25d0]
0x27270: mov qword ptr [rbp - 0x25c0], rax
0x27277: mov rax, qword ptr [rbp - 0x2320]
0x2727e: clflush byte ptr [rax]
0x27281: mov rax, qword ptr [rbp - 0x25c8]
0x27288: mfence
0x2728b: sub rsp, 0x20
0x2728f: mov qword ptr [rsp], rax
0x27293: mov rax, qword ptr [rbp - 0x25c0]
0x2729a: mov qword ptr [rsp + 8], r11
0x2729f: mov qword ptr [rsp + 0x10], r10
0x272a4: mov qword ptr [rsp + 0x18], rax
0x272a9: call F43
0x272ae: mov rdi, qword ptr [rbp - 0x25b8]
0x272b5: mov rsi, qword ptr [rbp - 0x25b0]
0x272bc: mov rdx, qword ptr [rbp - 0x25a8]
0x272c3: mov r8, qword ptr [rbp - 0x25a0]
0x272ca: mov r9, qword ptr [rbp - 0x2598]
0x272d1: mov rax, qword ptr [rbp - 0x2550]
0x272d8: add rsp, 0x20
0x272dc: mfence
0x272df: mov ecx, dword ptr [rbp - 0x1a50]
0x272e5: add rcx, 1
0x272e9: imul r10, rcx, 0x140
0x272f0: mov r11, r10
0x272f3: sub r11, 0x100
0x272fa: mov rcx, rax
0x272fd: add rcx, r10
0x27300: mov qword ptr [rbp - 0x2268], rcx
0x27307: mov r10, rax
0x2730a: add r10, r11
0x2730d: clflush byte ptr [rcx]
0x27310: mov ecx, dword ptr [rbp - 0x1a4c]
0x27316: add rcx, 1
0x2731a: imul rcx, rcx, 0x140
0x27321: mov r11, rcx
0x27324: sub r11, 0x100
0x2732b: add rax, rcx
0x2732e: mov rcx, qword ptr [rbp - 0x2590]
0x27335: mov qword ptr [rbp - 0x2278], rax
0x2733c: mov rax, qword ptr [rbp - 0x2550]
0x27343: add rax, r11
0x27346: mov r11, qword ptr [rbp - 0x2278]
0x2734d: clflush byte ptr [r11]
0x27351: mfence
0x27354: sub rsp, 0x10
0x27358: mov qword ptr [rsp], r10
0x2735c: mov qword ptr [rsp + 8], rax
0x27361: call F10
0x27366: mov rax, qword ptr [rbp - 0x2550]
0x2736d: mov rdi, qword ptr [rbp - 0x2588]
0x27374: mov rsi, qword ptr [rbp - 0x2580]
0x2737b: mov rdx, qword ptr [rbp - 0x2578]
0x27382: mov r8, qword ptr [rbp - 0x2570]
0x27389: mov r9, qword ptr [rbp - 0x2568]
0x27390: mov r11, qword ptr [rbp - 0x2560]
0x27397: add rsp, 0x10
0x2739b: mfence
0x2739e: mov ecx, dword ptr [rbp - 0x1a48]
0x273a4: add rcx, 1
0x273a8: imul r10, rcx, 0x140
0x273af: mov rcx, r10
0x273b2: sub rcx, 0x100
0x273b9: add rax, r10
0x273bc: mov r10, qword ptr [rbp - 0x2550]
0x273c3: mov qword ptr [rbp - 0x2250], rax
0x273ca: add r10, rcx
0x273cd: clflush byte ptr [rax]
0x273d0: mov eax, dword ptr [rbp - 0x1a44]
0x273d6: add rax, 1
0x273da: imul rcx, rax, 0x140
0x273e1: mov rax, rcx
0x273e4: sub rax, 0x100
0x273ea: mov qword ptr [rbp - 0x2558], rax
0x273f1: mov rax, qword ptr [rbp - 0x2550]
0x273f8: add rax, rcx
0x273fb: mov rcx, qword ptr [rbp - 0x2558]
0x27402: mov qword ptr [rbp - 0x2260], rax
0x27409: mov rax, qword ptr [rbp - 0x2550]
0x27410: add rax, rcx
0x27413: mov rcx, qword ptr [rbp - 0x2548]
0x2741a: mov qword ptr [rbp - 0x2538], rax
0x27421: mov rax, qword ptr [rbp - 0x2260]
0x27428: clflush byte ptr [rax]
0x2742b: mov rax, qword ptr [rbp - 0x2540]
0x27432: mfence
0x27435: sub rsp, 0x20
0x27439: mov qword ptr [rsp], rax
0x2743d: mov rax, qword ptr [rbp - 0x2538]
0x27444: mov qword ptr [rsp + 8], r11
0x27449: mov qword ptr [rsp + 0x10], r10
0x2744e: mov qword ptr [rsp + 0x18], rax
0x27453: call F22
0x27458: mov rdi, qword ptr [rbp - 0x2530]
0x2745f: add rsp, 0x20
0x27463: mfence
0x27466: call F2
0x2746b: mov rdi, qword ptr [rbp - 0x2528]
0x27472: cmp rax, 0xb5
0x27478: setb al
0x2747b: mov byte ptr [rbp - 0x2219], al
0x27481: call F2
0x27486: mov rdi, qword ptr [rbp - 0x2520]
0x2748d: mov cl, byte ptr [rbp - 0x2219]
0x27493: cmp rax, 0xb5
0x27499: setb al
0x2749c: xor al, cl
0x2749e: xor al, 0xff
0x274a0: mov byte ptr [rbp - 0x2239], al
0x274a6: call F2
0x274ab: mov rdi, qword ptr [rbp - 0x2518]
0x274b2: cmp rax, 0xb5
0x274b8: setb al
0x274bb: mov byte ptr [rbp - 0x2218], al
0x274c1: call F2
0x274c6: mov rdi, qword ptr [rbp - 0x2510]
0x274cd: mov dl, byte ptr [rbp - 0x2218]
0x274d3: mov rcx, rax
0x274d6: mov al, byte ptr [rbp - 0x2239]
0x274dc: cmp rcx, 0xb5
0x274e3: setb cl
0x274e6: xor cl, dl
0x274e8: xor cl, 0xff
0x274eb: mov byte ptr [rbp - 0x2238], cl
0x274f1: or al, cl
0x274f3: mov byte ptr [rbp - 0x24f1], al
0x274f9: call F2
0x274fe: mov rdi, qword ptr [rbp - 0x2508]
0x27505: cmp rax, 0xb5
0x2750b: setb al
0x2750e: mov byte ptr [rbp - 0x2217], al
0x27514: call F2
0x27519: mov rdi, qword ptr [rbp - 0x2500]
0x27520: mov dl, byte ptr [rbp - 0x2217]
0x27526: mov rcx, rax
0x27529: mov al, byte ptr [rbp - 0x24f1]
0x2752f: cmp rcx, 0xb5
0x27536: setb cl
0x27539: xor cl, dl
0x2753b: xor cl, 0xff
0x2753e: mov byte ptr [rbp - 0x2237], cl
0x27544: or al, cl
0x27546: mov byte ptr [rbp - 0x24d9], al
0x2754c: call F2
0x27551: mov rdi, qword ptr [rbp - 0x24f0]
0x27558: cmp rax, 0xb5
0x2755e: setb al
0x27561: mov byte ptr [rbp - 0x2216], al
0x27567: call F2
0x2756c: mov rdi, qword ptr [rbp - 0x24e8]
0x27573: mov dl, byte ptr [rbp - 0x2216]
0x27579: mov rcx, rax
0x2757c: mov al, byte ptr [rbp - 0x24d9]
0x27582: cmp rcx, 0xb5
0x27589: setb cl
0x2758c: xor cl, dl
0x2758e: xor cl, 0xff
0x27591: mov byte ptr [rbp - 0x2236], cl
0x27597: or al, cl
0x27599: mov byte ptr [rbp - 0x24c1], al
0x2759f: call F2
0x275a4: mov rdi, qword ptr [rbp - 0x24d8]
0x275ab: cmp rax, 0xb5
0x275b1: setb al
0x275b4: mov byte ptr [rbp - 0x2215], al
0x275ba: call F2
0x275bf: mov rdi, qword ptr [rbp - 0x24d0]
0x275c6: mov dl, byte ptr [rbp - 0x2215]
0x275cc: mov rcx, rax
0x275cf: mov al, byte ptr [rbp - 0x24c1]
0x275d5: cmp rcx, 0xb5
0x275dc: setb cl
0x275df: xor cl, dl
0x275e1: xor cl, 0xff
0x275e4: mov byte ptr [rbp - 0x2235], cl
0x275ea: or al, cl
0x275ec: mov byte ptr [rbp - 0x24a9], al
0x275f2: call F2
0x275f7: mov rdi, qword ptr [rbp - 0x24c0]
0x275fe: cmp rax, 0xb5
0x27604: setb al
0x27607: mov byte ptr [rbp - 0x2214], al
0x2760d: call F2
0x27612: mov rdi, qword ptr [rbp - 0x24b8]
0x27619: mov dl, byte ptr [rbp - 0x2214]
0x2761f: mov rcx, rax
0x27622: mov al, byte ptr [rbp - 0x24a9]
0x27628: cmp rcx, 0xb5
0x2762f: setb cl
0x27632: xor cl, dl
0x27634: xor cl, 0xff
0x27637: mov byte ptr [rbp - 0x2234], cl
0x2763d: or al, cl
0x2763f: mov byte ptr [rbp - 0x2491], al
0x27645: call F2
0x2764a: mov rdi, qword ptr [rbp - 0x24a8]
0x27651: cmp rax, 0xb5
0x27657: setb al
0x2765a: mov byte ptr [rbp - 0x2213], al
0x27660: call F2
0x27665: mov rdi, qword ptr [rbp - 0x24a0]
0x2766c: mov dl, byte ptr [rbp - 0x2213]
0x27672: mov rcx, rax
0x27675: mov al, byte ptr [rbp - 0x2491]
0x2767b: cmp rcx, 0xb5
0x27682: setb cl
0x27685: xor cl, dl
0x27687: xor cl, 0xff
0x2768a: mov byte ptr [rbp - 0x2233], cl
0x27690: or al, cl
0x27692: mov byte ptr [rbp - 0x2479], al
0x27698: call F2
0x2769d: mov rdi, qword ptr [rbp - 0x2490]
0x276a4: cmp rax, 0xb5
0x276aa: setb al
0x276ad: mov byte ptr [rbp - 0x2212], al
0x276b3: call F2
0x276b8: mov rdi, qword ptr [rbp - 0x2488]
0x276bf: mov dl, byte ptr [rbp - 0x2212]
0x276c5: mov rcx, rax
0x276c8: mov al, byte ptr [rbp - 0x2479]
0x276ce: cmp rcx, 0xb5
0x276d5: setb cl
0x276d8: xor cl, dl
0x276da: xor cl, 0xff
0x276dd: mov byte ptr [rbp - 0x2232], cl
0x276e3: or al, cl
0x276e5: mov byte ptr [rbp - 0x2461], al
0x276eb: call F2
0x276f0: mov rdi, qword ptr [rbp - 0x2478]
0x276f7: cmp rax, 0xb5
0x276fd: setb al
0x27700: mov byte ptr [rbp - 0x2211], al
0x27706: call F2
0x2770b: mov rdi, qword ptr [rbp - 0x2470]
0x27712: mov dl, byte ptr [rbp - 0x2211]
0x27718: mov rcx, rax
0x2771b: mov al, byte ptr [rbp - 0x2461]
0x27721: cmp rcx, 0xb5
0x27728: setb cl
0x2772b: xor cl, dl
0x2772d: xor cl, 0xff
0x27730: mov byte ptr [rbp - 0x2231], cl
0x27736: or al, cl
0x27738: mov byte ptr [rbp - 0x2449], al
0x2773e: call F2
0x27743: mov rdi, qword ptr [rbp - 0x2460]
0x2774a: cmp rax, 0xb5
0x27750: setb al
0x27753: mov byte ptr [rbp - 0x2210], al
0x27759: call F2
0x2775e: mov rdi, qword ptr [rbp - 0x2458]
[... 2499 bytes of F0 omitted ...]
0x28128: mov al, byte ptr [rbp - 0x2220]
0x2812e: and cl, 1
0x28131: and al, 1
0x28133: shl al, 1
0x28135: or cl, al
0x28137: mov al, byte ptr [rbp - 0x221f]
0x2813d: and al, 1
0x2813f: shl al, 2
0x28142: or cl, al
0x28144: mov al, byte ptr [rbp - 0x221e]
0x2814a: and al, 1
0x2814c: shl al, 3
0x2814f: or cl, al
0x28151: mov al, byte ptr [rbp - 0x221d]
0x28157: and al, 1
0x28159: shl al, 4
0x2815c: or cl, al
0x2815e: mov al, byte ptr [rbp - 0x221c]
0x28164: and al, 1
0x28166: shl al, 5
0x28169: or cl, al
0x2816b: mov al, byte ptr [rbp - 0x221b]
0x28171: and al, 1
0x28173: shl al, 6
0x28176: or cl, al
0x28178: mov al, byte ptr [rbp - 0x221a]
0x2817e: and al, 1
0x28180: shl al, 7
0x28183: or cl, al
0x28185: mov rax, qword ptr [rbp - 0x2160]
0x2818c: mov byte ptr [rax + 3], cl
0x2818f: mov cl, byte ptr [rbp - 0x2219]
0x28195: mov byte ptr [rax + 4], 0
0x28199: mov byte ptr [rax + 5], 0
0x2819d: mov byte ptr [rax + 6], 0
0x281a1: mov byte ptr [rax + 7], 0
0x281a5: mov byte ptr [rax + 8], 0
0x281a9: mov byte ptr [rax + 9], 0
0x281ad: mov byte ptr [rax + 0xa], 0
0x281b1: mov byte ptr [rax + 0xb], 0
0x281b5: mov byte ptr [rax + 0xc], 0
0x281b9: mov byte ptr [rax + 0xd], 0
0x281bd: mov byte ptr [rax + 0xe], 0
0x281c1: mov byte ptr [rax + 0xf], 0
0x281c5: mov byte ptr [rax + 0x10], 0
0x281c9: mov byte ptr [rax + 0x11], 0
0x281cd: mov byte ptr [rax + 0x12], 0
0x281d1: mov byte ptr [rax + 0x13], 0
0x281d5: mov al, byte ptr [rbp - 0x2218]
0x281db: and cl, 1
0x281de: and al, 1
0x281e0: shl al, 1
0x281e2: or cl, al
0x281e4: mov al, byte ptr [rbp - 0x2217]
0x281ea: and al, 1
0x281ec: shl al, 2
0x281ef: or cl, al
0x281f1: mov al, byte ptr [rbp - 0x2216]
0x281f7: and al, 1
0x281f9: shl al, 3
0x281fc: or cl, al
0x281fe: mov al, byte ptr [rbp - 0x2215]
0x28204: and al, 1
0x28206: shl al, 4
0x28209: or cl, al
0x2820b: mov al, byte ptr [rbp - 0x2214]
0x28211: and al, 1
0x28213: shl al, 5
0x28216: or cl, al
0x28218: mov al, byte ptr [rbp - 0x2213]
0x2821e: and al, 1
0x28220: shl al, 6
0x28223: or cl, al
0x28225: mov al, byte ptr [rbp - 0x2212]
0x2822b: and al, 1
0x2822d: shl al, 7
0x28230: or cl, al
0x28232: mov rax, qword ptr [rbp - 0x2168]
0x28239: mov byte ptr [rax], cl
0x2823b: mov cl, byte ptr [rbp - 0x2211]
0x28241: mov al, byte ptr [rbp - 0x2210]
0x28247: and cl, 1
0x2824a: and al, 1
0x2824c: shl al, 1
0x2824e: or cl, al
0x28250: mov al, byte ptr [rbp - 0x220f]
0x28256: and al, 1
0x28258: shl al, 2
0x2825b: or cl, al
0x2825d: mov al, byte ptr [rbp - 0x220e]
0x28263: and al, 1
0x28265: shl al, 3
0x28268: or cl, al
0x2826a: mov al, byte ptr [rbp - 0x220d]
0x28270: and al, 1
0x28272: shl al, 4
0x28275: or cl, al
0x28277: mov al, byte ptr [rbp - 0x220c]
0x2827d: and al, 1
0x2827f: shl al, 5
0x28282: or cl, al
0x28284: mov al, byte ptr [rbp - 0x220b]
0x2828a: and al, 1
0x2828c: shl al, 6
0x2828f: or cl, al
0x28291: mov al, byte ptr [rbp - 0x220a]
0x28297: and al, 1
0x28299: shl al, 7
0x2829c: or cl, al
0x2829e: mov rax, qword ptr [rbp - 0x2168]
0x282a5: mov byte ptr [rax + 1], cl
0x282a8: mov cl, byte ptr [rbp - 0x2209]
0x282ae: mov al, byte ptr [rbp - 0x2208]
0x282b4: and cl, 1
0x282b7: and al, 1
0x282b9: shl al, 1
0x282bb: or cl, al
0x282bd: mov al, byte ptr [rbp - 0x2207]
0x282c3: and al, 1
0x282c5: shl al, 2
0x282c8: or cl, al
0x282ca: mov al, byte ptr [rbp - 0x2206]
0x282d0: and al, 1
0x282d2: shl al, 3
0x282d5: or cl, al
0x282d7: mov al, byte ptr [rbp - 0x2205]
0x282dd: and al, 1
0x282df: shl al, 4
0x282e2: or cl, al
0x282e4: mov al, byte ptr [rbp - 0x2204]
0x282ea: and al, 1
0x282ec: shl al, 5
0x282ef: or cl, al
0x282f1: mov al, byte ptr [rbp - 0x2203]
0x282f7: and al, 1
0x282f9: shl al, 6
0x282fc: or cl, al
0x282fe: mov al, byte ptr [rbp - 0x2202]
0x28304: and al, 1
0x28306: shl al, 7
0x28309: or cl, al
0x2830b: mov rax, qword ptr [rbp - 0x2168]
0x28312: mov byte ptr [rax + 2], cl
0x28315: mov cl, byte ptr [rbp - 0x2201]
0x2831b: mov al, byte ptr [rbp - 0x2200]
0x28321: and cl, 1
0x28324: and al, 1
0x28326: shl al, 1
0x28328: or cl, al
0x2832a: mov al, byte ptr [rbp - 0x21ff]
0x28330: and al, 1
0x28332: shl al, 2
0x28335: or cl, al
0x28337: mov al, byte ptr [rbp - 0x21fe]
0x2833d: and al, 1
0x2833f: shl al, 3
0x28342: or cl, al
0x28344: mov al, byte ptr [rbp - 0x21fd]
0x2834a: and al, 1
0x2834c: shl al, 4
0x2834f: or cl, al
0x28351: mov al, byte ptr [rbp - 0x21fc]
0x28357: and al, 1
0x28359: shl al, 5
0x2835c: or cl, al
0x2835e: mov al, byte ptr [rbp - 0x21fb]
0x28364: and al, 1
0x28366: shl al, 6
0x28369: or cl, al
0x2836b: mov al, byte ptr [rbp - 0x21fa]
0x28371: and al, 1
0x28373: shl al, 7
0x28376: or cl, al
0x28378: mov rax, qword ptr [rbp - 0x2168]
0x2837f: mov byte ptr [rax + 3], cl
0x28382: mov cl, byte ptr [rbp - 0x21f9]
0x28388: mov al, byte ptr [rbp - 0x21f8]
0x2838e: shl al, 1
0x28390: or cl, al
0x28392: mov al, byte ptr [rbp - 0x21f7]
0x28398: shl al, 2
0x2839b: or cl, al
0x2839d: mov al, byte ptr [rbp - 0x21f6]
0x283a3: shl al, 3
0x283a6: or cl, al
0x283a8: mov al, byte ptr [rbp - 0x21f5]
0x283ae: shl al, 4
0x283b1: or cl, al
0x283b3: mov al, byte ptr [rbp - 0x21f4]
0x283b9: shl al, 5
0x283bc: or cl, al
0x283be: mov al, byte ptr [rbp - 0x21f3]
0x283c4: shl al, 6
0x283c7: or cl, al
0x283c9: mov al, byte ptr [rbp - 0x21f2]
0x283cf: shl al, 7
0x283d2: or cl, al
0x283d4: mov rax, qword ptr [rbp - 0x2168]
0x283db: mov byte ptr [rax + 4], cl
0x283de: mov cl, byte ptr [rbp - 0x21f1]
0x283e4: mov al, byte ptr [rbp - 0x21f0]
0x283ea: shl al, 1
0x283ec: or cl, al
0x283ee: mov al, byte ptr [rbp - 0x21ef]
0x283f4: shl al, 2
0x283f7: or cl, al
0x283f9: mov al, byte ptr [rbp - 0x21ee]
0x283ff: shl al, 3
0x28402: or cl, al
0x28404: mov al, byte ptr [rbp - 0x21ed]
0x2840a: shl al, 4
0x2840d: or cl, al
0x2840f: mov al, byte ptr [rbp - 0x21ec]
0x28415: shl al, 5
0x28418: or cl, al
0x2841a: mov al, byte ptr [rbp - 0x21eb]
0x28420: shl al, 6
0x28423: or cl, al
0x28425: mov al, byte ptr [rbp - 0x21ea]
0x2842b: shl al, 7
0x2842e: or cl, al
0x28430: mov rax, qword ptr [rbp - 0x2168]
0x28437: mov byte ptr [rax + 5], cl
0x2843a: mov cl, byte ptr [rbp - 0x21e9]
0x28440: mov al, byte ptr [rbp - 0x21e8]
0x28446: shl al, 1
0x28448: or cl, al
0x2844a: mov al, byte ptr [rbp - 0x21e7]
0x28450: shl al, 2
0x28453: or cl, al
0x28455: mov al, byte ptr [rbp - 0x21e6]
0x2845b: shl al, 3
0x2845e: or cl, al
0x28460: mov al, byte ptr [rbp - 0x21e5]
0x28466: shl al, 4
0x28469: or cl, al
0x2846b: mov al, byte ptr [rbp - 0x21e4]
0x28471: shl al, 5
0x28474: or cl, al
0x28476: mov al, byte ptr [rbp - 0x21e3]
0x2847c: shl al, 6
0x2847f: or cl, al
0x28481: mov al, byte ptr [rbp - 0x21e2]
0x28487: shl al, 7
0x2848a: or cl, al
0x2848c: mov rax, qword ptr [rbp - 0x2168]
0x28493: mov byte ptr [rax + 6], cl
0x28496: mov cl, byte ptr [rbp - 0x21e1]
0x2849c: mov al, byte ptr [rbp - 0x21e0]
0x284a2: shl al, 1
0x284a4: or cl, al
0x284a6: mov al, byte ptr [rbp - 0x21df]
0x284ac: shl al, 2
0x284af: or cl, al
0x284b1: mov al, byte ptr [rbp - 0x21de]
0x284b7: shl al, 3
0x284ba: or cl, al
0x284bc: mov al, byte ptr [rbp - 0x21dd]
0x284c2: shl al, 4
0x284c5: or cl, al
0x284c7: mov al, byte ptr [rbp - 0x21dc]
0x284cd: shl al, 5
0x284d0: or cl, al
0x284d2: mov al, byte ptr [rbp - 0x21db]
0x284d8: shl al, 6
0x284db: or cl, al
0x284dd: mov al, byte ptr [rbp - 0x21da]
0x284e3: shl al, 7
0x284e6: or cl, al
0x284e8: mov rax, qword ptr [rbp - 0x2168]
0x284ef: mov byte ptr [rax + 7], cl
0x284f2: mov cl, byte ptr [rbp - 0x21d9]
0x284f8: mov al, byte ptr [rbp - 0x21d8]
0x284fe: shl al, 1
0x28500: or cl, al
0x28502: mov al, byte ptr [rbp - 0x21d7]
0x28508: shl al, 2
0x2850b: or cl, al
0x2850d: mov al, byte ptr [rbp - 0x21d6]
0x28513: shl al, 3
0x28516: or cl, al
0x28518: mov al, byte ptr [rbp - 0x21d5]
0x2851e: shl al, 4
0x28521: or cl, al
0x28523: mov al, byte ptr [rbp - 0x21d4]
0x28529: shl al, 5
0x2852c: or cl, al
0x2852e: mov al, byte ptr [rbp - 0x21d3]
0x28534: shl al, 6
0x28537: or cl, al
0x28539: mov al, byte ptr [rbp - 0x21d2]
0x2853f: shl al, 7
0x28542: or cl, al
0x28544: mov rax, qword ptr [rbp - 0x2168]
0x2854b: mov byte ptr [rax + 8], cl
0x2854e: mov cl, byte ptr [rbp - 0x21d1]
0x28554: mov al, byte ptr [rbp - 0x21d0]
0x2855a: shl al, 1
0x2855c: or cl, al
0x2855e: mov al, byte ptr [rbp - 0x21cf]
0x28564: shl al, 2
0x28567: or cl, al
0x28569: mov al, byte ptr [rbp - 0x21ce]
0x2856f: shl al, 3
0x28572: or cl, al
0x28574: mov al, byte ptr [rbp - 0x21cd]
0x2857a: shl al, 4
0x2857d: or cl, al
0x2857f: mov al, byte ptr [rbp - 0x21cc]
0x28585: shl al, 5
0x28588: or cl, al
0x2858a: mov al, byte ptr [rbp - 0x21cb]
0x28590: shl al, 6
0x28593: or cl, al
0x28595: mov al, byte ptr [rbp - 0x21ca]
0x2859b: shl al, 7
0x2859e: or cl, al
0x285a0: mov rax, qword ptr [rbp - 0x2168]
0x285a7: mov byte ptr [rax + 9], cl
0x285aa: mov cl, byte ptr [rbp - 0x21c9]
0x285b0: mov al, byte ptr [rbp - 0x21c8]
0x285b6: shl al, 1
0x285b8: or cl, al
0x285ba: mov al, byte ptr [rbp - 0x21c7]
0x285c0: shl al, 2
0x285c3: or cl, al
0x285c5: mov al, byte ptr [rbp - 0x21c6]
0x285cb: shl al, 3
0x285ce: or cl, al
0x285d0: mov al, byte ptr [rbp - 0x21c5]
0x285d6: shl al, 4
0x285d9: or cl, al
0x285db: mov al, byte ptr [rbp - 0x21c4]
0x285e1: shl al, 5
0x285e4: or cl, al
0x285e6: mov al, byte ptr [rbp - 0x21c3]
0x285ec: shl al, 6
0x285ef: or cl, al
0x285f1: mov al, byte ptr [rbp - 0x21c2]
0x285f7: shl al, 7
0x285fa: or cl, al
0x285fc: mov rax, qword ptr [rbp - 0x2168]
0x28603: mov byte ptr [rax + 0xa], cl
0x28606: mov cl, byte ptr [rbp - 0x21c1]
0x2860c: mov al, byte ptr [rbp - 0x21c0]
0x28612: shl al, 1
0x28614: or cl, al
0x28616: mov al, byte ptr [rbp - 0x21bf]
0x2861c: shl al, 2
0x2861f: or cl, al
0x28621: mov al, byte ptr [rbp - 0x21be]
0x28627: shl al, 3
0x2862a: or cl, al
0x2862c: mov al, byte ptr [rbp - 0x21bd]
0x28632: shl al, 4
0x28635: or cl, al
0x28637: mov al, byte ptr [rbp - 0x21bc]
0x2863d: shl al, 5
0x28640: or cl, al
0x28642: mov al, byte ptr [rbp - 0x21bb]
0x28648: shl al, 6
0x2864b: or cl, al
0x2864d: mov al, byte ptr [rbp - 0x21ba]
0x28653: shl al, 7
0x28656: or cl, al
0x28658: mov rax, qword ptr [rbp - 0x2168]
0x2865f: mov byte ptr [rax + 0xb], cl
0x28662: mov cl, byte ptr [rbp - 0x21b9]
0x28668: mov al, byte ptr [rbp - 0x21b8]
0x2866e: shl al, 1
0x28670: or cl, al
0x28672: mov al, byte ptr [rbp - 0x21b7]
0x28678: shl al, 2
0x2867b: or cl, al
0x2867d: mov al, byte ptr [rbp - 0x21b6]
0x28683: shl al, 3
0x28686: or cl, al
0x28688: mov al, byte ptr [rbp - 0x21b5]
0x2868e: shl al, 4
0x28691: or cl, al
0x28693: mov al, byte ptr [rbp - 0x21b4]
0x28699: shl al, 5
0x2869c: or cl, al
0x2869e: mov al, byte ptr [rbp - 0x21b3]
0x286a4: shl al, 6
0x286a7: or cl, al
0x286a9: mov al, byte ptr [rbp - 0x21b2]
0x286af: shl al, 7
0x286b2: or cl, al
0x286b4: mov rax, qword ptr [rbp - 0x2168]
0x286bb: mov byte ptr [rax + 0xc], cl
0x286be: mov cl, byte ptr [rbp - 0x21b1]
0x286c4: mov al, byte ptr [rbp - 0x21b0]
0x286ca: shl al, 1
0x286cc: or cl, al
0x286ce: mov al, byte ptr [rbp - 0x21af]
0x286d4: shl al, 2
0x286d7: or cl, al
0x286d9: mov al, byte ptr [rbp - 0x21ae]
0x286df: shl al, 3
0x286e2: or cl, al
0x286e4: mov al, byte ptr [rbp - 0x21ad]
0x286ea: shl al, 4
0x286ed: or cl, al
0x286ef: mov al, byte ptr [rbp - 0x21ac]
0x286f5: shl al, 5
0x286f8: or cl, al
0x286fa: mov al, byte ptr [rbp - 0x21ab]
0x28700: shl al, 6
0x28703: or cl, al
0x28705: mov al, byte ptr [rbp - 0x21aa]
0x2870b: shl al, 7
0x2870e: or cl, al
0x28710: mov rax, qword ptr [rbp - 0x2168]
0x28717: mov byte ptr [rax + 0xd], cl
0x2871a: mov cl, byte ptr [rbp - 0x21a9]
0x28720: mov al, byte ptr [rbp - 0x21a8]
0x28726: shl al, 1
0x28728: or cl, al
0x2872a: mov al, byte ptr [rbp - 0x21a7]
0x28730: shl al, 2
0x28733: or cl, al
0x28735: mov al, byte ptr [rbp - 0x21a6]
0x2873b: shl al, 3
0x2873e: or cl, al
0x28740: mov al, byte ptr [rbp - 0x21a5]
0x28746: shl al, 4
0x28749: or cl, al
0x2874b: mov al, byte ptr [rbp - 0x21a4]
0x28751: shl al, 5
0x28754: or cl, al
0x28756: mov al, byte ptr [rbp - 0x21a3]
0x2875c: shl al, 6
0x2875f: or cl, al
0x28761: mov al, byte ptr [rbp - 0x21a2]
0x28767: shl al, 7
0x2876a: or cl, al
0x2876c: mov rax, qword ptr [rbp - 0x2168]
0x28773: mov byte ptr [rax + 0xe], cl
0x28776: mov cl, byte ptr [rbp - 0x21a1]
0x2877c: mov al, byte ptr [rbp - 0x21a0]
0x28782: shl al, 1
0x28784: or cl, al
0x28786: mov al, byte ptr [rbp - 0x219f]
0x2878c: shl al, 2
0x2878f: or cl, al
0x28791: mov al, byte ptr [rbp - 0x219e]
0x28797: shl al, 3
0x2879a: or cl, al
0x2879c: mov al, byte ptr [rbp - 0x219d]
0x287a2: shl al, 4
0x287a5: or cl, al
0x287a7: mov al, byte ptr [rbp - 0x219c]
0x287ad: shl al, 5
0x287b0: or cl, al
0x287b2: mov al, byte ptr [rbp - 0x219b]
0x287b8: shl al, 6
0x287bb: or cl, al
0x287bd: mov al, byte ptr [rbp - 0x219a]
0x287c3: shl al, 7
0x287c6: or cl, al
0x287c8: mov rax, qword ptr [rbp - 0x2168]
0x287cf: mov byte ptr [rax + 0xf], cl
0x287d2: mov cl, byte ptr [rbp - 0x2199]
0x287d8: mov al, byte ptr [rbp - 0x2198]
0x287de: shl al, 1
0x287e0: or cl, al
0x287e2: mov al, byte ptr [rbp - 0x2197]
0x287e8: shl al, 2
0x287eb: or cl, al
0x287ed: mov al, byte ptr [rbp - 0x2196]
0x287f3: shl al, 3
0x287f6: or cl, al
0x287f8: mov al, byte ptr [rbp - 0x2195]
0x287fe: shl al, 4
0x28801: or cl, al
0x28803: mov al, byte ptr [rbp - 0x2194]
0x28809: shl al, 5
0x2880c: or cl, al
0x2880e: mov al, byte ptr [rbp - 0x2193]
0x28814: shl al, 6
0x28817: or cl, al
0x28819: mov al, byte ptr [rbp - 0x2192]
0x2881f: shl al, 7
0x28822: or cl, al
0x28824: mov rax, qword ptr [rbp - 0x2168]
0x2882b: mov byte ptr [rax + 0x10], cl
0x2882e: mov cl, byte ptr [rbp - 0x2191]
0x28834: mov al, byte ptr [rbp - 0x2190]
0x2883a: shl al, 1
0x2883c: or cl, al
0x2883e: mov al, byte ptr [rbp - 0x218f]
0x28844: shl al, 2
0x28847: or cl, al
0x28849: mov al, byte ptr [rbp - 0x218e]
0x2884f: shl al, 3
0x28852: or cl, al
0x28854: mov al, byte ptr [rbp - 0x218d]
0x2885a: shl al, 4
0x2885d: or cl, al
0x2885f: mov al, byte ptr [rbp - 0x218c]
0x28865: shl al, 5
0x28868: or cl, al
0x2886a: mov al, byte ptr [rbp - 0x218b]
0x28870: shl al, 6
0x28873: or cl, al
0x28875: mov al, byte ptr [rbp - 0x218a]
0x2887b: shl al, 7
0x2887e: or cl, al
0x28880: mov rax, qword ptr [rbp - 0x2168]
0x28887: mov byte ptr [rax + 0x11], cl
0x2888a: mov cl, byte ptr [rbp - 0x2189]
0x28890: mov al, byte ptr [rbp - 0x2188]
0x28896: shl al, 1
0x28898: or r14b, al
0x2889b: mov al, byte ptr [rbp - 0x2187]
0x288a1: shl al, 2
0x288a4: or r14b, al
0x288a7: mov al, byte ptr [rbp - 0x2186]
0x288ad: shl al, 3
0x288b0: or r14b, al
0x288b3: mov al, byte ptr [rbp - 0x2185]
0x288b9: shl cl, 4
0x288bc: or r14b, cl
0x288bf: mov rcx, qword ptr [rbp - 0x2168]
0x288c6: shl r13b, 5
0x288ca: or r14b, r13b
0x288cd: shl r12b, 6
0x288d1: or r14b, r12b
0x288d4: shl r15b, 7
0x288d8: or r14b, r15b
0x288db: mov byte ptr [rcx + 0x12], r14b
0x288df: shl bl, 1
0x288e1: or dl, bl
0x288e3: shl r11b, 2
0x288e7: or dl, r11b
0x288ea: shl r10b, 3
0x288ee: or dl, r10b
0x288f1: shl r9b, 4
0x288f5: or dl, r9b
0x288f8: shl r8b, 5
0x288fc: or dl, r8b
0x288ff: shl dil, 6
0x28903: or dl, dil
0x28906: shl sil, 7
0x2890a: or dl, sil
0x2890d: mov byte ptr [rcx + 0x13], dl
0x28910: and al, 1
0x28912: movzx eax, al
0x28915: lea rsp, [rbp - 0x28]
0x28919: pop rbx
0x2891a: pop r12
0x2891c: pop r13
0x2891e: pop r14
0x28920: pop r15
0x28922: pop rbp
0x28923: ret

== F1  start 0x28940  length 48 bytes ==
0x28940: mov rcx, 0x3a99
0x28947: mov rax, 0xe236
0x2894e: mov rdx, 0xea6
0x28955: div cx
0x28958: div cx
0x2895b: div cx
0x2895e: add qword ptr [rsp], rdx
0x28962: ret
0x28963: nop word ptr cs:[rax + rax]

== F2  start 0x28980  length 40 bytes ==
0x28980: rdtscp
0x28983: shl rdx, 0x20
0x28987: mov rsi, rdx
0x2898a: or esi, eax
0x2898c: mov al, byte ptr [rdi]
0x2898e: rdtscp
0x28991: shl rdx, 0x20
0x28995: or edx, eax
0x28997: sub rdx, rsi
0x2899a: mov rdi, rdx
0x2899d: mov qword ptr [rsp - 8], rdi
0x289a2: mov rax, qword ptr [rsp - 8]
0x289a7: ret

== F3  start 0x289c0  length 596 bytes ==
0x289c0: push rbx
0x289c1: mov rbx, r9
0x289c4: mov r11, r8
0x289c7: mov r9, rcx
0x289ca: mov r8, rdx
0x289cd: call F1
0x289d2: movzx rdi, byte ptr [rdi]
0x289d6: movzx rsi, byte ptr [rsi]
0x289da: movzx r8, byte ptr [r8]
0x289de: movzx r9, byte ptr [r9]
0x289e2: lea r10, [rbx + rdi]
0x289e6: mov r10b, byte ptr [r10 + r9 + 0x100]
0x289ee: lea r10, [rbx + rsi]
0x289f2: mov r10b, byte ptr [r10 + r8 + 0x100]
0x289fa: lea r10, [r11 + rdi]
0x289fe: mov r10b, byte ptr [r10 + r8 + 0x100]
0x28a06: lea r10, [r11 + rsi]
0x28a0a: mov r10b, byte ptr [r10 + r9 + 0x100]
0x28a12: nop   [repeated 512 times]
0x28c12: pop rbx
0x28c13: ret

== F4  start 0x28c30  length 622 bytes ==
0x28c30: push r15
0x28c32: push r14
0x28c34: push rbx
0x28c35: mov rbx, r9
0x28c38: mov r11, r8
0x28c3b: mov r9, rcx
0x28c3e: mov r8, rdx
0x28c41: mov r15, qword ptr [rsp + 0x28]
0x28c46: mov r14, qword ptr [rsp + 0x20]
0x28c4b: call F1
0x28c50: movzx rdi, byte ptr [rdi]
0x28c54: movzx rsi, byte ptr [rsi]
0x28c58: movzx r8, byte ptr [r8]
0x28c5c: movzx r9, byte ptr [r9]
0x28c60: movzx r11, byte ptr [r11]
0x28c64: movzx rbx, byte ptr [rbx]
0x28c68: lea r10, [r15 + rdi]
0x28c6c: mov r10b, byte ptr [r10 + r11 + 0x100]
0x28c74: lea r10, [r15 + rsi]
0x28c78: mov r10b, byte ptr [r10 + r8 + 0x100]
0x28c80: lea r10, [r14 + rdi]
0x28c84: mov r10b, byte ptr [r10 + rbx + 0x100]
0x28c8c: lea r10, [r14 + rsi]
0x28c90: mov r10b, byte ptr [r10 + r9 + 0x100]
0x28c98: nop   [repeated 512 times]
0x28e98: pop rbx
0x28e99: pop r14
0x28e9b: pop r15
0x28e9d: ret

== F5  start 0x28eb0  length 694 bytes ==
0x28eb0: push r15
0x28eb2: push r14
0x28eb4: push rbx
0x28eb5: mov rbx, r9
0x28eb8: mov r11, r8
0x28ebb: mov r9, rcx
0x28ebe: mov r8, rdx
0x28ec1: mov r15, qword ptr [rsp + 0x28]
0x28ec6: mov r14, qword ptr [rsp + 0x20]
0x28ecb: call F1
0x28ed0: movzx rdi, byte ptr [rdi]
0x28ed4: movzx rsi, byte ptr [rsi]
0x28ed8: movzx r8, byte ptr [r8]
0x28edc: movzx r9, byte ptr [r9]
0x28ee0: movzx r11, byte ptr [r11]
0x28ee4: movzx rbx, byte ptr [rbx]
0x28ee8: lea r10, [r15 + rdi]
0x28eec: add r10, r11
0x28eef: mov r10b, byte ptr [r10 + r8 + 0x100]
0x28ef7: lea r10, [r15 + rdi]
0x28efb: add r10, rbx
0x28efe: mov r10b, byte ptr [r10 + r9 + 0x100]
0x28f06: lea r10, [r15 + rsi]
0x28f0a: add r10, rbx
0x28f0d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x28f15: lea r10, [r15 + rsi]
0x28f19: add r10, r11
0x28f1c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x28f24: lea r10, [r14 + rdi]
0x28f28: add r10, rbx
0x28f2b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x28f33: lea r10, [r14 + rdi]
0x28f37: add r10, r11
0x28f3a: mov r10b, byte ptr [r10 + r9 + 0x100]
0x28f42: lea r10, [r14 + rsi]
0x28f46: add r10, r11
0x28f49: mov r10b, byte ptr [r10 + r8 + 0x100]
0x28f51: lea r10, [r14 + rsi]
0x28f55: add r10, rbx
0x28f58: mov r10b, byte ptr [r10 + r9 + 0x100]
0x28f60: nop   [repeated 512 times]
0x29160: pop rbx
0x29161: pop r14
0x29163: pop r15
0x29165: ret

== F6  start 0x29180  length 646 bytes ==
0x29180: push r15
0x29182: push r14
0x29184: push rbx
0x29185: mov rbx, r9
0x29188: mov r11, r8
0x2918b: mov r9, rcx
0x2918e: mov r8, rdx
0x29191: mov r15, qword ptr [rsp + 0x28]
0x29196: mov r14, qword ptr [rsp + 0x20]
0x2919b: call F1
0x291a0: movzx rdi, byte ptr [rdi]
0x291a4: movzx rsi, byte ptr [rsi]
0x291a8: movzx r8, byte ptr [r8]
0x291ac: movzx r9, byte ptr [r9]
0x291b0: movzx r11, byte ptr [r11]
0x291b4: movzx rbx, byte ptr [rbx]
0x291b8: lea r10, [r15 + r8]
0x291bc: mov r10b, byte ptr [r10 + r11 + 0x100]
0x291c4: lea r10, [r15 + rdi]
0x291c8: mov r10b, byte ptr [r10 + r11 + 0x100]
0x291d0: lea r10, [r15 + rdi]
0x291d4: mov r10b, byte ptr [r10 + r8 + 0x100]
0x291dc: lea r10, [r14 + r9]
0x291e0: mov r10b, byte ptr [r10 + rbx + 0x100]
0x291e8: lea r10, [r14 + rsi]
0x291ec: mov r10b, byte ptr [r10 + rbx + 0x100]
0x291f4: lea r10, [r14 + rsi]
0x291f8: mov r10b, byte ptr [r10 + r9 + 0x100]
0x29200: nop   [repeated 512 times]
0x29400: pop rbx
0x29401: pop r14
0x29403: pop r15
0x29405: ret

== F7  start 0x29420  length 576 bytes ==
0x29420: push rbx
0x29421: mov rbx, r9
0x29424: mov r11, r8
0x29427: mov r9, rcx
0x2942a: mov r8, rdx
0x2942d: call F1
0x29432: movzx rdi, byte ptr [rdi]
0x29436: movzx rsi, byte ptr [rsi]
0x2943a: movzx r8, byte ptr [r8]
0x2943e: movzx r9, byte ptr [r9]
0x29442: lea r10, [rbx + rdi]
0x29446: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2944e: mov r10b, byte ptr [r11 + r9 + 0x100]
0x29456: mov r10b, byte ptr [r11 + rsi + 0x100]
0x2945e: nop   [repeated 512 times]
0x2965e: pop rbx
0x2965f: ret

== F8  start 0x29670  length 606 bytes ==
0x29670: push r15
0x29672: push r14
0x29674: push rbx
0x29675: mov rbx, r9
0x29678: mov r11, r8
0x2967b: mov r9, rcx
0x2967e: mov r8, rdx
0x29681: mov r15, qword ptr [rsp + 0x28]
0x29686: mov r14, qword ptr [rsp + 0x20]
0x2968b: call F1
0x29690: movzx rdi, byte ptr [rdi]
0x29694: movzx rsi, byte ptr [rsi]
0x29698: mov r10b, byte ptr [r9 + rsi + 0x100]
0x296a0: mov r10b, byte ptr [r8 + rdi + 0x100]
0x296a8: mov r10b, byte ptr [rbx + rsi + 0x100]
0x296b0: mov r10b, byte ptr [r11 + rdi + 0x100]
0x296b8: mov r10b, byte ptr [r15 + rsi + 0x100]
0x296c0: mov r10b, byte ptr [r14 + rdi + 0x100]
0x296c8: nop   [repeated 512 times]
0x298c8: pop rbx
0x298c9: pop r14
0x298cb: pop r15
0x298cd: ret

== F9  start 0x298e0  length 572 bytes ==
0x298e0: push rbx
0x298e1: mov rbx, r9
0x298e4: mov r11, r8
0x298e7: mov r9, rcx
0x298ea: mov r8, rdx
0x298ed: call F1
0x298f2: movzx rdi, byte ptr [rdi]
0x298f6: movzx rsi, byte ptr [rsi]
0x298fa: mov r10b, byte ptr [r9 + rsi + 0x100]
0x29902: mov r10b, byte ptr [r8 + rdi + 0x100]
0x2990a: mov r10b, byte ptr [rbx + rsi + 0x100]
0x29912: mov r10b, byte ptr [r11 + rdi + 0x100]
0x2991a: nop   [repeated 512 times]
0x29b1a: pop rbx
0x29b1b: ret

== F10  start 0x29b30  length 694 bytes ==
0x29b30: push r15
0x29b32: push r14
0x29b34: push rbx
0x29b35: mov rbx, r9
0x29b38: mov r11, r8
0x29b3b: mov r9, rcx
0x29b3e: mov r8, rdx
0x29b41: mov r15, qword ptr [rsp + 0x28]
0x29b46: mov r14, qword ptr [rsp + 0x20]
0x29b4b: call F1
0x29b50: movzx rdi, byte ptr [rdi]
0x29b54: movzx rsi, byte ptr [rsi]
0x29b58: movzx r8, byte ptr [r8]
0x29b5c: movzx r9, byte ptr [r9]
0x29b60: movzx r11, byte ptr [r11]
0x29b64: movzx rbx, byte ptr [rbx]
0x29b68: lea r10, [r15 + rdi]
0x29b6c: add r10, rbx
0x29b6f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x29b77: lea r10, [r15 + rdi]
0x29b7b: add r10, r11
0x29b7e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x29b86: lea r10, [r15 + rsi]
0x29b8a: add r10, r11
0x29b8d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x29b95: lea r10, [r15 + rsi]
0x29b99: add r10, rbx
0x29b9c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x29ba4: lea r10, [r14 + rdi]
0x29ba8: add r10, r11
0x29bab: mov r10b, byte ptr [r10 + r8 + 0x100]
0x29bb3: lea r10, [r14 + rdi]
0x29bb7: add r10, rbx
0x29bba: mov r10b, byte ptr [r10 + r9 + 0x100]
0x29bc2: lea r10, [r14 + rsi]
0x29bc6: add r10, rbx
0x29bc9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x29bd1: lea r10, [r14 + rsi]
0x29bd5: add r10, r11
0x29bd8: mov r10b, byte ptr [r10 + r9 + 0x100]
0x29be0: nop   [repeated 512 times]
0x29de0: pop rbx
0x29de1: pop r14
0x29de3: pop r15
0x29de5: ret

== F11  start 0x29e00  length 705 bytes ==
0x29e00: push r15
0x29e02: push r14
0x29e04: push r13
0x29e06: push r12
0x29e08: push rbx
0x29e09: mov rbx, r9
0x29e0c: mov r11, r8
0x29e0f: mov r9, rcx
0x29e12: mov r8, rdx
0x29e15: mov r13, qword ptr [rsp + 0x48]
0x29e1a: mov r12, qword ptr [rsp + 0x40]
0x29e1f: mov r15, qword ptr [rsp + 0x38]
0x29e24: mov r14, qword ptr [rsp + 0x30]
0x29e29: call F1
0x29e2e: movzx rdi, byte ptr [rdi]
0x29e32: movzx rsi, byte ptr [rsi]
0x29e36: movzx r8, byte ptr [r8]
0x29e3a: movzx r9, byte ptr [r9]
0x29e3e: movzx r11, byte ptr [r11]
0x29e42: movzx rbx, byte ptr [rbx]
0x29e46: movzx r14, byte ptr [r14]
0x29e4a: movzx r15, byte ptr [r15]
0x29e4e: lea r10, [r13 + r8]
0x29e53: add r10, r15
0x29e56: mov r10b, byte ptr [r10 + r11 + 0x100]
0x29e5e: lea r10, [r13 + rsi]
0x29e63: mov r10b, byte ptr [r10 + r15 + 0x100]
0x29e6b: lea r10, [r13 + rsi]
0x29e70: add r10, r11
0x29e73: mov r10b, byte ptr [r10 + r8 + 0x100]
0x29e7b: lea r10, [r12 + rbx]
0x29e7f: mov r10b, byte ptr [r10 + r14 + 0x100]
0x29e87: lea r10, [r12 + r9]
0x29e8b: mov r10b, byte ptr [r10 + r14 + 0x100]
0x29e93: lea r10, [r12 + rdi]
0x29e97: mov r10b, byte ptr [r10 + r14 + 0x100]
0x29e9f: lea r10, [r12 + rdi]
0x29ea3: mov r10b, byte ptr [r10 + rbx + 0x100]
0x29eab: lea r10, [r12 + rdi]
0x29eaf: mov r10b, byte ptr [r10 + r9 + 0x100]
0x29eb7: nop   [repeated 512 times]
0x2a0b7: pop rbx
0x2a0b8: pop r12
0x2a0ba: pop r13
0x2a0bc: pop r14
0x2a0be: pop r15
0x2a0c0: ret

== F12  start 0x2a0e0  length 798 bytes ==
0x2a0e0: push r15
0x2a0e2: push r14
0x2a0e4: push r13
0x2a0e6: push r12
0x2a0e8: push rbx
0x2a0e9: mov rbx, r9
0x2a0ec: mov r11, r8
0x2a0ef: mov r9, rcx
0x2a0f2: mov r8, rdx
0x2a0f5: mov r13, qword ptr [rsp + 0x48]
0x2a0fa: mov r12, qword ptr [rsp + 0x40]
0x2a0ff: mov r15, qword ptr [rsp + 0x38]
0x2a104: mov r14, qword ptr [rsp + 0x30]
0x2a109: call F1
0x2a10e: movzx rdi, byte ptr [rdi]
0x2a112: movzx rsi, byte ptr [rsi]
0x2a116: movzx r8, byte ptr [r8]
0x2a11a: movzx r9, byte ptr [r9]
0x2a11e: movzx r11, byte ptr [r11]
0x2a122: movzx rbx, byte ptr [rbx]
0x2a126: movzx r14, byte ptr [r14]
0x2a12a: movzx r15, byte ptr [r15]
0x2a12e: lea r10, [r13 + rdi]
0x2a133: add r10, r11
0x2a136: add r10, r14
0x2a139: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a141: lea r10, [r13 + rdi]
0x2a146: add r10, r15
0x2a149: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a151: lea r10, [r13 + rdi]
0x2a156: add r10, rbx
0x2a159: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a161: lea r10, [r13 + rsi]
0x2a166: add r10, r15
0x2a169: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a171: lea r10, [r13 + rsi]
0x2a176: add r10, rbx
0x2a179: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a181: lea r10, [r13 + rsi]
0x2a186: add r10, r11
0x2a189: add r10, r14
0x2a18c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a194: lea r10, [r12 + rdi]
0x2a198: add r10, r15
0x2a19b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a1a3: lea r10, [r12 + rdi]
0x2a1a7: add r10, rbx
0x2a1aa: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a1b2: lea r10, [r12 + rdi]
0x2a1b6: add r10, r11
0x2a1b9: add r10, r14
0x2a1bc: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a1c4: lea r10, [r12 + rsi]
0x2a1c8: add r10, r11
0x2a1cb: add r10, r14
0x2a1ce: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a1d6: lea r10, [r12 + rsi]
0x2a1da: add r10, r15
0x2a1dd: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a1e5: lea r10, [r12 + rsi]
0x2a1e9: add r10, rbx
0x2a1ec: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a1f4: nop   [repeated 512 times]
0x2a3f4: pop rbx
0x2a3f5: pop r12
0x2a3f7: pop r13
0x2a3f9: pop r14
0x2a3fb: pop r15
0x2a3fd: ret

== F13  start 0x2a410  length 896 bytes ==
0x2a410: push r15
0x2a412: push r14
0x2a414: push r13
0x2a416: push r12
0x2a418: push rbx
0x2a419: mov rbx, r9
0x2a41c: mov r11, r8
0x2a41f: mov r9, rcx
0x2a422: mov r8, rdx
0x2a425: mov r13, qword ptr [rsp + 0x48]
0x2a42a: mov r12, qword ptr [rsp + 0x40]
0x2a42f: mov r15, qword ptr [rsp + 0x38]
0x2a434: mov r14, qword ptr [rsp + 0x30]
0x2a439: call F1
0x2a43e: movzx rdi, byte ptr [rdi]
0x2a442: movzx rsi, byte ptr [rsi]
0x2a446: movzx r8, byte ptr [r8]
0x2a44a: movzx r9, byte ptr [r9]
0x2a44e: movzx r11, byte ptr [r11]
0x2a452: movzx rbx, byte ptr [rbx]
0x2a456: movzx r14, byte ptr [r14]
0x2a45a: movzx r15, byte ptr [r15]
0x2a45e: lea r10, [r13 + rdi]
0x2a463: add r10, r11
0x2a466: add r10, r14
0x2a469: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a471: lea r10, [r13 + rdi]
0x2a476: add r10, rbx
0x2a479: add r10, r15
0x2a47c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a484: lea r10, [r13 + rdi]
0x2a489: add r10, r11
0x2a48c: add r10, r15
0x2a48f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a497: lea r10, [r13 + rdi]
0x2a49c: add r10, rbx
0x2a49f: add r10, r14
0x2a4a2: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a4aa: lea r10, [r13 + rsi]
0x2a4af: add r10, r11
0x2a4b2: add r10, r15
0x2a4b5: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a4bd: lea r10, [r13 + rsi]
0x2a4c2: add r10, rbx
0x2a4c5: add r10, r14
0x2a4c8: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a4d0: lea r10, [r13 + rsi]
0x2a4d5: add r10, r11
0x2a4d8: add r10, r14
0x2a4db: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a4e3: lea r10, [r13 + rsi]
0x2a4e8: add r10, rbx
0x2a4eb: add r10, r15
0x2a4ee: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a4f6: lea r10, [r12 + rdi]
0x2a4fa: add r10, r11
0x2a4fd: add r10, r15
0x2a500: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a508: lea r10, [r12 + rdi]
0x2a50c: add r10, rbx
0x2a50f: add r10, r14
0x2a512: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a51a: lea r10, [r12 + rdi]
0x2a51e: add r10, r11
0x2a521: add r10, r14
0x2a524: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a52c: lea r10, [r12 + rdi]
0x2a530: add r10, rbx
0x2a533: add r10, r15
0x2a536: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a53e: lea r10, [r12 + rsi]
0x2a542: add r10, r11
0x2a545: add r10, r14
0x2a548: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a550: lea r10, [r12 + rsi]
0x2a554: add r10, rbx
0x2a557: add r10, r15
0x2a55a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a562: lea r10, [r12 + rsi]
0x2a566: add r10, r11
0x2a569: add r10, r15
0x2a56c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a574: lea r10, [r12 + rsi]
0x2a578: add r10, rbx
0x2a57b: add r10, r14
0x2a57e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a586: nop   [repeated 512 times]
0x2a786: pop rbx
0x2a787: pop r12
0x2a789: pop r13
0x2a78b: pop r14
0x2a78d: pop r15
0x2a78f: ret

== F14  start 0x2a7a0  length 646 bytes ==
0x2a7a0: push r15
0x2a7a2: push r14
0x2a7a4: push rbx
0x2a7a5: mov rbx, r9
0x2a7a8: mov r11, r8
0x2a7ab: mov r9, rcx
0x2a7ae: mov r8, rdx
0x2a7b1: mov r15, qword ptr [rsp + 0x28]
0x2a7b6: mov r14, qword ptr [rsp + 0x20]
0x2a7bb: call F1
0x2a7c0: movzx rdi, byte ptr [rdi]
0x2a7c4: movzx rsi, byte ptr [rsi]
0x2a7c8: movzx r8, byte ptr [r8]
0x2a7cc: movzx r9, byte ptr [r9]
0x2a7d0: movzx r11, byte ptr [r11]
0x2a7d4: movzx rbx, byte ptr [rbx]
0x2a7d8: lea r10, [r15 + r9]
0x2a7dc: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2a7e4: lea r10, [r15 + rsi]
0x2a7e8: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2a7f0: lea r10, [r15 + rsi]
0x2a7f4: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2a7fc: lea r10, [r14 + r8]
0x2a800: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2a808: lea r10, [r14 + rdi]
0x2a80c: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2a814: lea r10, [r14 + rdi]
0x2a818: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2a820: nop   [repeated 512 times]
0x2aa20: pop rbx
0x2aa21: pop r14
0x2aa23: pop r15
0x2aa25: ret

== F15  start 0x2aa40  length 749 bytes ==
0x2aa40: push r15
0x2aa42: push r14
0x2aa44: push r13
0x2aa46: push r12
0x2aa48: push rbx
0x2aa49: mov rbx, r9
0x2aa4c: mov r11, r8
0x2aa4f: mov r9, rcx
0x2aa52: mov r8, rdx
0x2aa55: mov r13, qword ptr [rsp + 0x48]
0x2aa5a: mov r12, qword ptr [rsp + 0x40]
0x2aa5f: mov r15, qword ptr [rsp + 0x38]
0x2aa64: mov r14, qword ptr [rsp + 0x30]
0x2aa69: call F1
0x2aa6e: movzx rdi, byte ptr [rdi]
0x2aa72: movzx rsi, byte ptr [rsi]
0x2aa76: movzx r8, byte ptr [r8]
0x2aa7a: movzx r9, byte ptr [r9]
0x2aa7e: movzx r11, byte ptr [r11]
0x2aa82: movzx rbx, byte ptr [rbx]
0x2aa86: movzx r14, byte ptr [r14]
0x2aa8a: movzx r15, byte ptr [r15]
0x2aa8e: lea r10, [r13 + r11]
0x2aa93: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2aa9b: lea r10, [r13 + rdi]
0x2aaa0: add r10, r15
0x2aaa3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2aaab: lea r10, [r13 + rdi]
0x2aab0: add r10, r11
0x2aab3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2aabb: lea r10, [r13 + rsi]
0x2aac0: add r10, r15
0x2aac3: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2aacb: lea r10, [r13 + rsi]
0x2aad0: add r10, r11
0x2aad3: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2aadb: lea r10, [r12 + rbx]
0x2aadf: mov r10b, byte ptr [r10 + r14 + 0x100]
0x2aae7: lea r10, [r12 + rdi]
0x2aaeb: add r10, r14
0x2aaee: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2aaf6: lea r10, [r12 + rdi]
0x2aafa: add r10, rbx
0x2aafd: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2ab05: lea r10, [r12 + rsi]
0x2ab09: add r10, r14
0x2ab0c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2ab14: lea r10, [r12 + rsi]
0x2ab18: add r10, rbx
0x2ab1b: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2ab23: nop   [repeated 512 times]
0x2ad23: pop rbx
0x2ad24: pop r12
0x2ad26: pop r13
0x2ad28: pop r14
0x2ad2a: pop r15
0x2ad2c: ret

== F16  start 0x2ad40  length 596 bytes ==
0x2ad40: push rbx
0x2ad41: mov rbx, r9
0x2ad44: mov r11, r8
0x2ad47: mov r9, rcx
0x2ad4a: mov r8, rdx
0x2ad4d: call F1
0x2ad52: movzx rdi, byte ptr [rdi]
0x2ad56: movzx rsi, byte ptr [rsi]
0x2ad5a: movzx r8, byte ptr [r8]
0x2ad5e: movzx r9, byte ptr [r9]
0x2ad62: lea r10, [rbx + rdi]
0x2ad66: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2ad6e: lea r10, [rbx + rsi]
0x2ad72: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2ad7a: lea r10, [r11 + rdi]
0x2ad7e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2ad86: lea r10, [r11 + rsi]
0x2ad8a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2ad92: nop   [repeated 512 times]
0x2af92: pop rbx
0x2af93: ret

== F17  start 0x2afb0  length 613 bytes ==
0x2afb0: push r15
0x2afb2: push r14
0x2afb4: push rbx
0x2afb5: mov rbx, r9
0x2afb8: mov r11, r8
0x2afbb: mov r9, rcx
0x2afbe: mov r8, rdx
0x2afc1: mov r15, qword ptr [rsp + 0x28]
0x2afc6: mov r14, qword ptr [rsp + 0x20]
0x2afcb: call F1
0x2afd0: movzx rdi, byte ptr [rdi]
0x2afd4: movzx rsi, byte ptr [rsi]
0x2afd8: movzx r8, byte ptr [r8]
0x2afdc: movzx r9, byte ptr [r9]
0x2afe0: movzx r11, byte ptr [r11]
0x2afe4: movzx rbx, byte ptr [rbx]
0x2afe8: lea r10, [r15 + rsi]
0x2afec: add r10, r11
0x2afef: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2aff7: mov r10b, byte ptr [r14 + rbx + 0x100]
0x2afff: mov r10b, byte ptr [r14 + r9 + 0x100]
0x2b007: mov r10b, byte ptr [r14 + rdi + 0x100]
0x2b00f: nop   [repeated 512 times]
0x2b20f: pop rbx
0x2b210: pop r14
0x2b212: pop r15
0x2b214: ret

== F18  start 0x2b230  length 678 bytes ==
0x2b230: push r15
0x2b232: push r14
0x2b234: push r13
0x2b236: push r12
0x2b238: push rbx
0x2b239: mov rbx, r9
0x2b23c: mov r11, r8
0x2b23f: mov r9, rcx
0x2b242: mov r8, rdx
0x2b245: mov r13, qword ptr [rsp + 0x48]
0x2b24a: mov r12, qword ptr [rsp + 0x40]
0x2b24f: mov r15, qword ptr [rsp + 0x38]
0x2b254: mov r14, qword ptr [rsp + 0x30]
0x2b259: call F1
0x2b25e: movzx rdi, byte ptr [rdi]
0x2b262: movzx rsi, byte ptr [rsi]
0x2b266: movzx r8, byte ptr [r8]
0x2b26a: movzx r9, byte ptr [r9]
0x2b26e: movzx r11, byte ptr [r11]
0x2b272: movzx rbx, byte ptr [rbx]
0x2b276: movzx r14, byte ptr [r14]
0x2b27a: movzx r15, byte ptr [r15]
0x2b27e: lea r10, [r13 + rdi]
0x2b283: add r10, r11
0x2b286: add r10, r14
0x2b289: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b291: lea r10, [r13 + rsi]
0x2b296: add r10, r11
0x2b299: add r10, r14
0x2b29c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b2a4: mov r10b, byte ptr [r12 + r15 + 0x100]
0x2b2ac: mov r10b, byte ptr [r12 + rbx + 0x100]
0x2b2b4: lea r10, [r12 + rdi]
0x2b2b8: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b2c0: lea r10, [r12 + rsi]
0x2b2c4: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b2cc: nop   [repeated 512 times]
0x2b4cc: pop rbx
0x2b4cd: pop r12
0x2b4cf: pop r13
0x2b4d1: pop r14
0x2b4d3: pop r15
0x2b4d5: ret

== F19  start 0x2b4f0  length 896 bytes ==
0x2b4f0: push r15
0x2b4f2: push r14
0x2b4f4: push r13
0x2b4f6: push r12
0x2b4f8: push rbx
0x2b4f9: mov rbx, r9
0x2b4fc: mov r11, r8
0x2b4ff: mov r9, rcx
0x2b502: mov r8, rdx
0x2b505: mov r13, qword ptr [rsp + 0x48]
0x2b50a: mov r12, qword ptr [rsp + 0x40]
0x2b50f: mov r15, qword ptr [rsp + 0x38]
0x2b514: mov r14, qword ptr [rsp + 0x30]
0x2b519: call F1
0x2b51e: movzx rdi, byte ptr [rdi]
0x2b522: movzx rsi, byte ptr [rsi]
0x2b526: movzx r8, byte ptr [r8]
0x2b52a: movzx r9, byte ptr [r9]
0x2b52e: movzx r11, byte ptr [r11]
0x2b532: movzx rbx, byte ptr [rbx]
0x2b536: movzx r14, byte ptr [r14]
0x2b53a: movzx r15, byte ptr [r15]
0x2b53e: lea r10, [r13 + rdi]
0x2b543: add r10, r11
0x2b546: add r10, r15
0x2b549: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b551: lea r10, [r13 + rdi]
0x2b556: add r10, rbx
0x2b559: add r10, r14
0x2b55c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b564: lea r10, [r13 + rdi]
0x2b569: add r10, r11
0x2b56c: add r10, r14
0x2b56f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b577: lea r10, [r13 + rdi]
0x2b57c: add r10, rbx
0x2b57f: add r10, r15
0x2b582: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b58a: lea r10, [r13 + rsi]
0x2b58f: add r10, r11
0x2b592: add r10, r14
0x2b595: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b59d: lea r10, [r13 + rsi]
0x2b5a2: add r10, rbx
0x2b5a5: add r10, r15
0x2b5a8: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b5b0: lea r10, [r13 + rsi]
0x2b5b5: add r10, r11
0x2b5b8: add r10, r15
0x2b5bb: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b5c3: lea r10, [r13 + rsi]
0x2b5c8: add r10, rbx
0x2b5cb: add r10, r14
0x2b5ce: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b5d6: lea r10, [r12 + rdi]
0x2b5da: add r10, r11
0x2b5dd: add r10, r14
0x2b5e0: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b5e8: lea r10, [r12 + rdi]
0x2b5ec: add r10, rbx
0x2b5ef: add r10, r15
0x2b5f2: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b5fa: lea r10, [r12 + rdi]
0x2b5fe: add r10, r11
0x2b601: add r10, r15
0x2b604: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b60c: lea r10, [r12 + rdi]
0x2b610: add r10, rbx
0x2b613: add r10, r14
0x2b616: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b61e: lea r10, [r12 + rsi]
0x2b622: add r10, r11
0x2b625: add r10, r15
0x2b628: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b630: lea r10, [r12 + rsi]
0x2b634: add r10, rbx
0x2b637: add r10, r14
0x2b63a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b642: lea r10, [r12 + rsi]
0x2b646: add r10, r11
0x2b649: add r10, r14
0x2b64c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b654: lea r10, [r12 + rsi]
0x2b658: add r10, rbx
0x2b65b: add r10, r15
0x2b65e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b666: nop   [repeated 512 times]
0x2b866: pop rbx
0x2b867: pop r12
0x2b869: pop r13
0x2b86b: pop r14
0x2b86d: pop r15
0x2b86f: ret

== F20  start 0x2b880  length 749 bytes ==
0x2b880: push r15
0x2b882: push r14
0x2b884: push r13
0x2b886: push r12
0x2b888: push rbx
0x2b889: mov rbx, r9
0x2b88c: mov r11, r8
0x2b88f: mov r9, rcx
0x2b892: mov r8, rdx
0x2b895: mov r13, qword ptr [rsp + 0x48]
0x2b89a: mov r12, qword ptr [rsp + 0x40]
0x2b89f: mov r15, qword ptr [rsp + 0x38]
0x2b8a4: mov r14, qword ptr [rsp + 0x30]
0x2b8a9: call F1
0x2b8ae: movzx rdi, byte ptr [rdi]
0x2b8b2: movzx rsi, byte ptr [rsi]
0x2b8b6: movzx r8, byte ptr [r8]
0x2b8ba: movzx r9, byte ptr [r9]
0x2b8be: movzx r11, byte ptr [r11]
0x2b8c2: movzx rbx, byte ptr [rbx]
0x2b8c6: movzx r14, byte ptr [r14]
0x2b8ca: movzx r15, byte ptr [r15]
0x2b8ce: lea r10, [r13 + rbx]
0x2b8d3: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2b8db: lea r10, [r13 + rdi]
0x2b8e0: add r10, r15
0x2b8e3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b8eb: lea r10, [r13 + rdi]
0x2b8f0: add r10, rbx
0x2b8f3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b8fb: lea r10, [r13 + rsi]
0x2b900: add r10, r15
0x2b903: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b90b: lea r10, [r13 + rsi]
0x2b910: add r10, rbx
0x2b913: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b91b: lea r10, [r12 + r11]
0x2b91f: mov r10b, byte ptr [r10 + r14 + 0x100]
0x2b927: lea r10, [r12 + rdi]
0x2b92b: add r10, r14
0x2b92e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b936: lea r10, [r12 + rdi]
0x2b93a: add r10, r11
0x2b93d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2b945: lea r10, [r12 + rsi]
0x2b949: add r10, r14
0x2b94c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b954: lea r10, [r12 + rsi]
0x2b958: add r10, r11
0x2b95b: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2b963: nop   [repeated 512 times]
0x2bb63: pop rbx
0x2bb64: pop r12
0x2bb66: pop r13
0x2bb68: pop r14
0x2bb6a: pop r15
0x2bb6c: ret

== F21  start 0x2bb80  length 798 bytes ==
0x2bb80: push r15
0x2bb82: push r14
0x2bb84: push r13
0x2bb86: push r12
0x2bb88: push rbx
0x2bb89: mov rbx, r9
0x2bb8c: mov r11, r8
0x2bb8f: mov r9, rcx
0x2bb92: mov r8, rdx
0x2bb95: mov r13, qword ptr [rsp + 0x48]
0x2bb9a: mov r12, qword ptr [rsp + 0x40]
0x2bb9f: mov r15, qword ptr [rsp + 0x38]
0x2bba4: mov r14, qword ptr [rsp + 0x30]
0x2bba9: call F1
0x2bbae: movzx rdi, byte ptr [rdi]
0x2bbb2: movzx rsi, byte ptr [rsi]
0x2bbb6: movzx r8, byte ptr [r8]
0x2bbba: movzx r9, byte ptr [r9]
0x2bbbe: movzx r11, byte ptr [r11]
0x2bbc2: movzx rbx, byte ptr [rbx]
0x2bbc6: movzx r14, byte ptr [r14]
0x2bbca: movzx r15, byte ptr [r15]
0x2bbce: lea r10, [r13 + rdi]
0x2bbd3: add r10, r15
0x2bbd6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bbde: lea r10, [r13 + rdi]
0x2bbe3: add r10, rbx
0x2bbe6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bbee: lea r10, [r13 + rdi]
0x2bbf3: add r10, r11
0x2bbf6: add r10, r14
0x2bbf9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bc01: lea r10, [r13 + rsi]
0x2bc06: add r10, r11
0x2bc09: add r10, r14
0x2bc0c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bc14: lea r10, [r13 + rsi]
0x2bc19: add r10, r15
0x2bc1c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bc24: lea r10, [r13 + rsi]
0x2bc29: add r10, rbx
0x2bc2c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bc34: lea r10, [r12 + rdi]
0x2bc38: add r10, r11
0x2bc3b: add r10, r14
0x2bc3e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bc46: lea r10, [r12 + rdi]
0x2bc4a: add r10, r15
0x2bc4d: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bc55: lea r10, [r12 + rdi]
0x2bc59: add r10, rbx
0x2bc5c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bc64: lea r10, [r12 + rsi]
0x2bc68: add r10, r15
0x2bc6b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bc73: lea r10, [r12 + rsi]
0x2bc77: add r10, rbx
0x2bc7a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bc82: lea r10, [r12 + rsi]
0x2bc86: add r10, r11
0x2bc89: add r10, r14
0x2bc8c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bc94: nop   [repeated 512 times]
0x2be94: pop rbx
0x2be95: pop r12
0x2be97: pop r13
0x2be99: pop r14
0x2be9b: pop r15
0x2be9d: ret

== F22  start 0x2beb0  length 786 bytes ==
0x2beb0: push r15
0x2beb2: push r14
0x2beb4: push r13
0x2beb6: push r12
0x2beb8: push rbx
0x2beb9: mov rbx, r9
0x2bebc: mov r11, r8
0x2bebf: mov r9, rcx
0x2bec2: mov r8, rdx
0x2bec5: mov r13, qword ptr [rsp + 0x48]
0x2beca: mov r12, qword ptr [rsp + 0x40]
0x2becf: mov r15, qword ptr [rsp + 0x38]
0x2bed4: mov r14, qword ptr [rsp + 0x30]
0x2bed9: call F1
0x2bede: movzx rdi, byte ptr [rdi]
0x2bee2: movzx rsi, byte ptr [rsi]
0x2bee6: movzx r8, byte ptr [r8]
0x2beea: movzx r9, byte ptr [r9]
0x2beee: movzx r11, byte ptr [r11]
0x2bef2: movzx rbx, byte ptr [rbx]
0x2bef6: movzx r14, byte ptr [r14]
0x2befa: movzx r15, byte ptr [r15]
0x2befe: lea r10, [r13 + rdi]
0x2bf03: add r10, r15
0x2bf06: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2bf0e: lea r10, [r13 + rdi]
0x2bf13: add r10, r15
0x2bf16: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bf1e: lea r10, [r13 + rdi]
0x2bf23: add r10, r11
0x2bf26: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bf2e: lea r10, [r13 + rsi]
0x2bf33: add r10, r14
0x2bf36: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2bf3e: lea r10, [r13 + rsi]
0x2bf43: add r10, r14
0x2bf46: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bf4e: lea r10, [r13 + rsi]
0x2bf53: add r10, rbx
0x2bf56: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bf5e: lea r10, [r12 + rdi]
0x2bf62: add r10, r14
0x2bf65: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2bf6d: lea r10, [r12 + rdi]
0x2bf71: add r10, r14
0x2bf74: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bf7c: lea r10, [r12 + rdi]
0x2bf80: add r10, rbx
0x2bf83: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2bf8b: lea r10, [r12 + rsi]
0x2bf8f: add r10, r15
0x2bf92: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2bf9a: lea r10, [r12 + rsi]
0x2bf9e: add r10, r15
0x2bfa1: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bfa9: lea r10, [r12 + rsi]
0x2bfad: add r10, r11
0x2bfb0: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2bfb8: nop   [repeated 512 times]
0x2c1b8: pop rbx
0x2c1b9: pop r12
0x2c1bb: pop r13
0x2c1bd: pop r14
0x2c1bf: pop r15
0x2c1c1: ret

== F23  start 0x2c1e0  length 652 bytes ==
0x2c1e0: push r15
0x2c1e2: push r14
0x2c1e4: push rbx
0x2c1e5: mov rbx, r9
0x2c1e8: mov r11, r8
0x2c1eb: mov r9, rcx
0x2c1ee: mov r8, rdx
0x2c1f1: mov r15, qword ptr [rsp + 0x28]
0x2c1f6: mov r14, qword ptr [rsp + 0x20]
0x2c1fb: call F1
0x2c200: movzx rdi, byte ptr [rdi]
0x2c204: movzx rsi, byte ptr [rsi]
0x2c208: movzx r8, byte ptr [r8]
0x2c20c: movzx r9, byte ptr [r9]
0x2c210: movzx r11, byte ptr [r11]
0x2c214: movzx rbx, byte ptr [rbx]
0x2c218: lea r10, [r15 + rdi]
0x2c21c: add r10, r11
0x2c21f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2c227: lea r10, [r15 + rsi]
0x2c22b: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2c233: lea r10, [r15 + rsi]
0x2c237: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2c23f: lea r10, [r14 + rdi]
0x2c243: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2c24b: lea r10, [r14 + rdi]
0x2c24f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2c257: lea r10, [r14 + rsi]
0x2c25b: add r10, r11
0x2c25e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2c266: nop   [repeated 512 times]
0x2c466: pop rbx
0x2c467: pop r14
0x2c469: pop r15
0x2c46b: ret

== F24  start 0x2c480  length 692 bytes ==
0x2c480: push r15
0x2c482: push r14
0x2c484: push r13
0x2c486: push r12
0x2c488: push rbx
0x2c489: mov rbx, r9
0x2c48c: mov r11, r8
0x2c48f: mov r9, rcx
0x2c492: mov r8, rdx
0x2c495: mov r13, qword ptr [rsp + 0x48]
0x2c49a: mov r12, qword ptr [rsp + 0x40]
0x2c49f: mov r15, qword ptr [rsp + 0x38]
0x2c4a4: mov r14, qword ptr [rsp + 0x30]
0x2c4a9: call F1
0x2c4ae: movzx rdi, byte ptr [rdi]
0x2c4b2: movzx rsi, byte ptr [rsi]
0x2c4b6: movzx r8, byte ptr [r8]
0x2c4ba: movzx r9, byte ptr [r9]
0x2c4be: movzx r11, byte ptr [r11]
0x2c4c2: movzx rbx, byte ptr [rbx]
0x2c4c6: movzx r14, byte ptr [r14]
0x2c4ca: movzx r15, byte ptr [r15]
0x2c4ce: lea r10, [r13 + rbx]
0x2c4d3: mov r10b, byte ptr [r10 + r14 + 0x100]
0x2c4db: lea r10, [r13 + r9]
0x2c4e0: mov r10b, byte ptr [r10 + r14 + 0x100]
0x2c4e8: lea r10, [r13 + r9]
0x2c4ed: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2c4f5: mov r10b, byte ptr [r13 + rsi + 0x100]
0x2c4fd: lea r10, [r12 + rdi]
0x2c501: add r10, r15
0x2c504: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2c50c: lea r10, [r12 + rdi]
0x2c510: add r10, r15
0x2c513: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2c51b: lea r10, [r12 + rdi]
0x2c51f: add r10, r11
0x2c522: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2c52a: nop   [repeated 512 times]
0x2c72a: pop rbx
0x2c72b: pop r12
0x2c72d: pop r13
0x2c72f: pop r14
0x2c731: pop r15
0x2c733: ret

== F25  start 0x2c750  length 707 bytes ==
0x2c750: push r15
0x2c752: push r14
0x2c754: push r13
0x2c756: push r12
0x2c758: push rbx
0x2c759: mov rbx, r9
0x2c75c: mov r11, r8
0x2c75f: mov r9, rcx
0x2c762: mov r8, rdx
0x2c765: mov r13, qword ptr [rsp + 0x48]
0x2c76a: mov r12, qword ptr [rsp + 0x40]
0x2c76f: mov r15, qword ptr [rsp + 0x38]
0x2c774: mov r14, qword ptr [rsp + 0x30]
0x2c779: call F1
0x2c77e: movzx rdi, byte ptr [rdi]
0x2c782: movzx rsi, byte ptr [rsi]
0x2c786: movzx r8, byte ptr [r8]
0x2c78a: movzx r9, byte ptr [r9]
0x2c78e: movzx r11, byte ptr [r11]
0x2c792: movzx rbx, byte ptr [rbx]
0x2c796: movzx r14, byte ptr [r14]
0x2c79a: movzx r15, byte ptr [r15]
0x2c79e: lea r10, [r13 + rbx]
0x2c7a3: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2c7ab: lea r10, [r13 + r9]
0x2c7b0: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2c7b8: lea r10, [r13 + r9]
0x2c7bd: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2c7c5: lea r10, [r13 + rsi]
0x2c7ca: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2c7d2: lea r10, [r13 + rsi]
0x2c7d7: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2c7df: lea r10, [r12 + r11]
0x2c7e3: mov r10b, byte ptr [r10 + r14 + 0x100]
0x2c7eb: lea r10, [r12 + rdi]
0x2c7ef: add r10, r14
0x2c7f2: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2c7fa: lea r10, [r12 + rdi]
0x2c7fe: add r10, r11
0x2c801: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2c809: nop   [repeated 512 times]
0x2ca09: pop rbx
0x2ca0a: pop r12
0x2ca0c: pop r13
0x2ca0e: pop r14
0x2ca10: pop r15
0x2ca12: ret

== F26  start 0x2ca30  length 724 bytes ==
0x2ca30: push r15
0x2ca32: push r14
0x2ca34: push r13
0x2ca36: push r12
0x2ca38: push rbx
0x2ca39: mov rbx, r9
0x2ca3c: mov r11, r8
0x2ca3f: mov r9, rcx
0x2ca42: mov r8, rdx
0x2ca45: mov r13, qword ptr [rsp + 0x48]
0x2ca4a: mov r12, qword ptr [rsp + 0x40]
0x2ca4f: mov r15, qword ptr [rsp + 0x38]
0x2ca54: mov r14, qword ptr [rsp + 0x30]
0x2ca59: call F1
0x2ca5e: movzx rdi, byte ptr [rdi]
0x2ca62: movzx rsi, byte ptr [rsi]
0x2ca66: movzx r8, byte ptr [r8]
0x2ca6a: movzx r9, byte ptr [r9]
0x2ca6e: movzx r11, byte ptr [r11]
0x2ca72: movzx rbx, byte ptr [rbx]
0x2ca76: movzx r14, byte ptr [r14]
0x2ca7a: movzx r15, byte ptr [r15]
0x2ca7e: lea r10, [r13 + rdi]
0x2ca83: add r10, rbx
0x2ca86: add r10, r15
0x2ca89: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2ca91: lea r10, [r13 + rdi]
0x2ca96: add r10, r11
0x2ca99: add r10, r15
0x2ca9c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2caa4: lea r10, [r13 + rsi]
0x2caa9: add r10, rbx
0x2caac: add r10, r14
0x2caaf: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2cab7: lea r10, [r13 + rsi]
0x2cabc: add r10, r11
0x2cabf: add r10, r14
0x2cac2: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2caca: lea r10, [r12 + r8]
0x2cace: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2cad6: lea r10, [r12 + r9]
0x2cada: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2cae2: lea r10, [r12 + rdi]
0x2cae6: mov r10b, byte ptr [r10 + r14 + 0x100]
0x2caee: lea r10, [r12 + rsi]
0x2caf2: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2cafa: nop   [repeated 512 times]
0x2ccfa: pop rbx
0x2ccfb: pop r12
0x2ccfd: pop r13
0x2ccff: pop r14
0x2cd01: pop r15
0x2cd03: ret

== F27  start 0x2cd20  length 636 bytes ==
0x2cd20: push r15
0x2cd22: push r14
0x2cd24: push rbx
0x2cd25: mov rbx, r9
0x2cd28: mov r11, r8
0x2cd2b: mov r9, rcx
0x2cd2e: mov r8, rdx
0x2cd31: mov r15, qword ptr [rsp + 0x28]
0x2cd36: mov r14, qword ptr [rsp + 0x20]
0x2cd3b: call F1
0x2cd40: movzx rdi, byte ptr [rdi]
0x2cd44: movzx rsi, byte ptr [rsi]
0x2cd48: movzx r8, byte ptr [r8]
0x2cd4c: movzx r9, byte ptr [r9]
0x2cd50: movzx r11, byte ptr [r11]
0x2cd54: movzx rbx, byte ptr [rbx]
0x2cd58: lea r10, [r15 + rdi]
0x2cd5c: add r10, r11
0x2cd5f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2cd67: lea r10, [r15 + rsi]
0x2cd6b: add r10, r11
0x2cd6e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2cd76: mov r10b, byte ptr [r14 + rbx + 0x100]
0x2cd7e: lea r10, [r14 + rdi]
0x2cd82: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2cd8a: lea r10, [r14 + rsi]
0x2cd8e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2cd96: nop   [repeated 512 times]
0x2cf96: pop rbx
0x2cf97: pop r14
0x2cf99: pop r15
0x2cf9b: ret

== F28  start 0x2cfb0  length 692 bytes ==
0x2cfb0: push r15
0x2cfb2: push r14
0x2cfb4: push r13
0x2cfb6: push r12
0x2cfb8: push rbx
0x2cfb9: mov rbx, r9
0x2cfbc: mov r11, r8
0x2cfbf: mov r9, rcx
0x2cfc2: mov r8, rdx
0x2cfc5: mov r13, qword ptr [rsp + 0x48]
0x2cfca: mov r12, qword ptr [rsp + 0x40]
0x2cfcf: mov r15, qword ptr [rsp + 0x38]
0x2cfd4: mov r14, qword ptr [rsp + 0x30]
0x2cfd9: call F1
0x2cfde: movzx rdi, byte ptr [rdi]
0x2cfe2: movzx rsi, byte ptr [rsi]
0x2cfe6: movzx r8, byte ptr [r8]
0x2cfea: movzx r9, byte ptr [r9]
0x2cfee: movzx r11, byte ptr [r11]
0x2cff2: movzx rbx, byte ptr [rbx]
0x2cff6: movzx r14, byte ptr [r14]
0x2cffa: movzx r15, byte ptr [r15]
0x2cffe: lea r10, [r13 + rbx]
0x2d003: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2d00b: lea r10, [r13 + r9]
0x2d010: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2d018: lea r10, [r13 + r9]
0x2d01d: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2d025: mov r10b, byte ptr [r13 + rsi + 0x100]
0x2d02d: lea r10, [r12 + rdi]
0x2d031: add r10, r14
0x2d034: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2d03c: lea r10, [r12 + rdi]
0x2d040: add r10, r14
0x2d043: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d04b: lea r10, [r12 + rdi]
0x2d04f: add r10, r11
0x2d052: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d05a: nop   [repeated 512 times]
0x2d25a: pop rbx
0x2d25b: pop r12
0x2d25d: pop r13
0x2d25f: pop r14
0x2d261: pop r15
0x2d263: ret

== F29  start 0x2d280  length 786 bytes ==
0x2d280: push r15
0x2d282: push r14
0x2d284: push r13
0x2d286: push r12
0x2d288: push rbx
0x2d289: mov rbx, r9
0x2d28c: mov r11, r8
0x2d28f: mov r9, rcx
0x2d292: mov r8, rdx
0x2d295: mov r13, qword ptr [rsp + 0x48]
0x2d29a: mov r12, qword ptr [rsp + 0x40]
0x2d29f: mov r15, qword ptr [rsp + 0x38]
0x2d2a4: mov r14, qword ptr [rsp + 0x30]
0x2d2a9: call F1
0x2d2ae: movzx rdi, byte ptr [rdi]
0x2d2b2: movzx rsi, byte ptr [rsi]
0x2d2b6: movzx r8, byte ptr [r8]
0x2d2ba: movzx r9, byte ptr [r9]
0x2d2be: movzx r11, byte ptr [r11]
0x2d2c2: movzx rbx, byte ptr [rbx]
0x2d2c6: movzx r14, byte ptr [r14]
0x2d2ca: movzx r15, byte ptr [r15]
0x2d2ce: lea r10, [r13 + rdi]
0x2d2d3: add r10, r15
0x2d2d6: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2d2de: lea r10, [r13 + rdi]
0x2d2e3: add r10, r15
0x2d2e6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d2ee: lea r10, [r13 + rdi]
0x2d2f3: add r10, r11
0x2d2f6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d2fe: lea r10, [r13 + rsi]
0x2d303: add r10, r14
0x2d306: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2d30e: lea r10, [r13 + rsi]
0x2d313: add r10, r14
0x2d316: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2d31e: lea r10, [r13 + rsi]
0x2d323: add r10, rbx
0x2d326: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2d32e: lea r10, [r12 + rdi]
0x2d332: add r10, r14
0x2d335: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2d33d: lea r10, [r12 + rdi]
0x2d341: add r10, r14
0x2d344: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2d34c: lea r10, [r12 + rdi]
0x2d350: add r10, rbx
0x2d353: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2d35b: lea r10, [r12 + rsi]
0x2d35f: add r10, r15
0x2d362: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2d36a: lea r10, [r12 + rsi]
0x2d36e: add r10, r15
0x2d371: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d379: lea r10, [r12 + rsi]
0x2d37d: add r10, r11
0x2d380: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d388: nop   [repeated 512 times]
0x2d588: pop rbx
0x2d589: pop r12
0x2d58b: pop r13
0x2d58d: pop r14
0x2d58f: pop r15
0x2d591: ret

== F30  start 0x2d5b0  length 662 bytes ==
0x2d5b0: push r15
0x2d5b2: push r14
0x2d5b4: push r13
0x2d5b6: push r12
0x2d5b8: push rbx
0x2d5b9: mov rbx, r9
0x2d5bc: mov r11, r8
0x2d5bf: mov r9, rcx
0x2d5c2: mov r8, rdx
0x2d5c5: mov r13, qword ptr [rsp + 0x48]
0x2d5ca: mov r12, qword ptr [rsp + 0x40]
0x2d5cf: mov r15, qword ptr [rsp + 0x38]
0x2d5d4: mov r14, qword ptr [rsp + 0x30]
0x2d5d9: call F1
0x2d5de: movzx rdi, byte ptr [rdi]
0x2d5e2: movzx rsi, byte ptr [rsi]
0x2d5e6: movzx r8, byte ptr [r8]
0x2d5ea: movzx r9, byte ptr [r9]
0x2d5ee: movzx r11, byte ptr [r11]
0x2d5f2: movzx rbx, byte ptr [rbx]
0x2d5f6: movzx r14, byte ptr [r14]
0x2d5fa: movzx r15, byte ptr [r15]
0x2d5fe: lea r10, [r13 + rsi]
0x2d603: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2d60b: lea r10, [r13 + rsi]
0x2d610: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2d618: lea r10, [r13 + rsi]
0x2d61d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2d625: lea r10, [r12 + r9]
0x2d629: add r10, r14
0x2d62c: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2d634: mov r10b, byte ptr [r12 + rdi + 0x100]
0x2d63c: nop   [repeated 512 times]
0x2d83c: pop rbx
0x2d83d: pop r12
0x2d83f: pop r13
0x2d841: pop r14
0x2d843: pop r15
0x2d845: ret

== F31  start 0x2d860  length 662 bytes ==
0x2d860: push r15
0x2d862: push r14
0x2d864: push r13
0x2d866: push r12
0x2d868: push rbx
0x2d869: mov rbx, r9
0x2d86c: mov r11, r8
0x2d86f: mov r9, rcx
0x2d872: mov r8, rdx
0x2d875: mov r13, qword ptr [rsp + 0x48]
0x2d87a: mov r12, qword ptr [rsp + 0x40]
0x2d87f: mov r15, qword ptr [rsp + 0x38]
0x2d884: mov r14, qword ptr [rsp + 0x30]
0x2d889: call F1
0x2d88e: movzx rdi, byte ptr [rdi]
0x2d892: movzx rsi, byte ptr [rsi]
0x2d896: movzx r8, byte ptr [r8]
0x2d89a: movzx r9, byte ptr [r9]
0x2d89e: movzx r11, byte ptr [r11]
0x2d8a2: movzx rbx, byte ptr [rbx]
0x2d8a6: movzx r14, byte ptr [r14]
0x2d8aa: movzx r15, byte ptr [r15]
0x2d8ae: lea r10, [r13 + rsi]
0x2d8b3: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2d8bb: lea r10, [r13 + rsi]
0x2d8c0: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2d8c8: lea r10, [r13 + rsi]
0x2d8cd: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2d8d5: lea r10, [r12 + r8]
0x2d8d9: add r10, r14
0x2d8dc: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2d8e4: mov r10b, byte ptr [r12 + rdi + 0x100]
0x2d8ec: nop   [repeated 512 times]
0x2daec: pop rbx
0x2daed: pop r12
0x2daef: pop r13
0x2daf1: pop r14
0x2daf3: pop r15
0x2daf5: ret

== F32  start 0x2db10  length 651 bytes ==
0x2db10: push r15
0x2db12: push r14
0x2db14: push r13
0x2db16: push r12
0x2db18: push rbx
0x2db19: mov rbx, r9
0x2db1c: mov r11, r8
0x2db1f: mov r9, rcx
0x2db22: mov r8, rdx
0x2db25: mov r13, qword ptr [rsp + 0x48]
0x2db2a: mov r12, qword ptr [rsp + 0x40]
0x2db2f: mov r15, qword ptr [rsp + 0x38]
0x2db34: mov r14, qword ptr [rsp + 0x30]
0x2db39: call F1
0x2db3e: movzx rdi, byte ptr [rdi]
0x2db42: movzx rsi, byte ptr [rsi]
0x2db46: movzx r8, byte ptr [r8]
0x2db4a: movzx r9, byte ptr [r9]
0x2db4e: movzx r11, byte ptr [r11]
0x2db52: movzx rbx, byte ptr [rbx]
0x2db56: movzx r14, byte ptr [r14]
0x2db5a: movzx r15, byte ptr [r15]
0x2db5e: lea r10, [r13 + rdi]
0x2db63: add r10, r11
0x2db66: add r10, r14
0x2db69: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2db71: mov r10b, byte ptr [r12 + r15 + 0x100]
0x2db79: mov r10b, byte ptr [r12 + rbx + 0x100]
0x2db81: mov r10b, byte ptr [r12 + r9 + 0x100]
0x2db89: mov r10b, byte ptr [r12 + rsi + 0x100]
0x2db91: nop   [repeated 512 times]
0x2dd91: pop rbx
0x2dd92: pop r12
0x2dd94: pop r13
0x2dd96: pop r14
0x2dd98: pop r15
0x2dd9a: ret

== F33  start 0x2ddb0  length 618 bytes ==
0x2ddb0: push r15
0x2ddb2: push r14
0x2ddb4: push rbx
0x2ddb5: mov rbx, r9
0x2ddb8: mov r11, r8
0x2ddbb: mov r9, rcx
0x2ddbe: mov r8, rdx
0x2ddc1: mov r15, qword ptr [rsp + 0x28]
0x2ddc6: mov r14, qword ptr [rsp + 0x20]
0x2ddcb: call F1
0x2ddd0: movzx rdi, byte ptr [rdi]
0x2ddd4: movzx rsi, byte ptr [rsi]
0x2ddd8: movzx r8, byte ptr [r8]
0x2dddc: movzx r9, byte ptr [r9]
0x2dde0: movzx r11, byte ptr [r11]
0x2dde4: movzx rbx, byte ptr [rbx]
0x2dde8: lea r10, [r15 + rsi]
0x2ddec: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2ddf4: lea r10, [r15 + rsi]
0x2ddf8: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2de00: lea r10, [r14 + r8]
0x2de04: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2de0c: mov r10b, byte ptr [r14 + rdi + 0x100]
0x2de14: nop   [repeated 512 times]
0x2e014: pop rbx
0x2e015: pop r14
0x2e017: pop r15
0x2e019: ret

== F34  start 0x2e030  length 651 bytes ==
0x2e030: push r15
0x2e032: push r14
0x2e034: push r13
0x2e036: push r12
0x2e038: push rbx
0x2e039: mov rbx, r9
0x2e03c: mov r11, r8
0x2e03f: mov r9, rcx
0x2e042: mov r8, rdx
0x2e045: mov r13, qword ptr [rsp + 0x48]
0x2e04a: mov r12, qword ptr [rsp + 0x40]
0x2e04f: mov r15, qword ptr [rsp + 0x38]
0x2e054: mov r14, qword ptr [rsp + 0x30]
0x2e059: call F1
0x2e05e: movzx rdi, byte ptr [rdi]
0x2e062: movzx rsi, byte ptr [rsi]
0x2e066: movzx r8, byte ptr [r8]
0x2e06a: movzx r9, byte ptr [r9]
0x2e06e: movzx r11, byte ptr [r11]
0x2e072: movzx rbx, byte ptr [rbx]
0x2e076: movzx r14, byte ptr [r14]
0x2e07a: movzx r15, byte ptr [r15]
0x2e07e: lea r10, [r13 + rsi]
0x2e083: add r10, rbx
0x2e086: add r10, r15
0x2e089: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2e091: mov r10b, byte ptr [r12 + r14 + 0x100]
0x2e099: mov r10b, byte ptr [r12 + r11 + 0x100]
0x2e0a1: mov r10b, byte ptr [r12 + r8 + 0x100]
0x2e0a9: mov r10b, byte ptr [r12 + rdi + 0x100]
0x2e0b1: nop   [repeated 512 times]
0x2e2b1: pop rbx
0x2e2b2: pop r12
0x2e2b4: pop r13
0x2e2b6: pop r14
0x2e2b8: pop r15
0x2e2ba: ret

== F35  start 0x2e2d0  length 786 bytes ==
0x2e2d0: push r15
0x2e2d2: push r14
0x2e2d4: push r13
0x2e2d6: push r12
0x2e2d8: push rbx
0x2e2d9: mov rbx, r9
0x2e2dc: mov r11, r8
0x2e2df: mov r9, rcx
0x2e2e2: mov r8, rdx
0x2e2e5: mov r13, qword ptr [rsp + 0x48]
0x2e2ea: mov r12, qword ptr [rsp + 0x40]
0x2e2ef: mov r15, qword ptr [rsp + 0x38]
0x2e2f4: mov r14, qword ptr [rsp + 0x30]
0x2e2f9: call F1
0x2e2fe: movzx rdi, byte ptr [rdi]
0x2e302: movzx rsi, byte ptr [rsi]
0x2e306: movzx r8, byte ptr [r8]
0x2e30a: movzx r9, byte ptr [r9]
0x2e30e: movzx r11, byte ptr [r11]
0x2e312: movzx rbx, byte ptr [rbx]
0x2e316: movzx r14, byte ptr [r14]
0x2e31a: movzx r15, byte ptr [r15]
0x2e31e: lea r10, [r13 + rdi]
0x2e323: add r10, r15
0x2e326: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2e32e: lea r10, [r13 + rdi]
0x2e333: add r10, r15
0x2e336: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2e33e: lea r10, [r13 + rdi]
0x2e343: add r10, rbx
0x2e346: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2e34e: lea r10, [r13 + rsi]
0x2e353: add r10, r14
0x2e356: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2e35e: lea r10, [r13 + rsi]
0x2e363: add r10, r14
0x2e366: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2e36e: lea r10, [r13 + rsi]
0x2e373: add r10, r11
0x2e376: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2e37e: lea r10, [r12 + rdi]
0x2e382: add r10, r14
0x2e385: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2e38d: lea r10, [r12 + rdi]
0x2e391: add r10, r14
0x2e394: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2e39c: lea r10, [r12 + rdi]
0x2e3a0: add r10, r11
0x2e3a3: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2e3ab: lea r10, [r12 + rsi]
0x2e3af: add r10, r15
0x2e3b2: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2e3ba: lea r10, [r12 + rsi]
0x2e3be: add r10, r15
0x2e3c1: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2e3c9: lea r10, [r12 + rsi]
0x2e3cd: add r10, rbx
0x2e3d0: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2e3d8: nop   [repeated 512 times]
0x2e5d8: pop rbx
0x2e5d9: pop r12
0x2e5db: pop r13
0x2e5dd: pop r14
0x2e5df: pop r15
0x2e5e1: ret

== F36  start 0x2e600  length 662 bytes ==
0x2e600: push r15
0x2e602: push r14
0x2e604: push r13
0x2e606: push r12
0x2e608: push rbx
0x2e609: mov rbx, r9
0x2e60c: mov r11, r8
0x2e60f: mov r9, rcx
0x2e612: mov r8, rdx
0x2e615: mov r13, qword ptr [rsp + 0x48]
0x2e61a: mov r12, qword ptr [rsp + 0x40]
0x2e61f: mov r15, qword ptr [rsp + 0x38]
0x2e624: mov r14, qword ptr [rsp + 0x30]
0x2e629: call F1
0x2e62e: movzx rdi, byte ptr [rdi]
0x2e632: movzx rsi, byte ptr [rsi]
0x2e636: movzx r8, byte ptr [r8]
0x2e63a: movzx r9, byte ptr [r9]
0x2e63e: movzx r11, byte ptr [r11]
0x2e642: movzx rbx, byte ptr [rbx]
0x2e646: movzx r14, byte ptr [r14]
0x2e64a: movzx r15, byte ptr [r15]
0x2e64e: lea r10, [r13 + rsi]
0x2e653: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2e65b: lea r10, [r13 + rsi]
0x2e660: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2e668: lea r10, [r13 + rsi]
0x2e66d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2e675: lea r10, [r12 + r9]
0x2e679: add r10, r14
0x2e67c: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2e684: mov r10b, byte ptr [r12 + rdi + 0x100]
0x2e68c: nop   [repeated 512 times]
0x2e88c: pop rbx
0x2e88d: pop r12
0x2e88f: pop r13
0x2e891: pop r14
0x2e893: pop r15
0x2e895: ret

== F37  start 0x2e8b0  length 661 bytes ==
0x2e8b0: push r15
0x2e8b2: push r14
0x2e8b4: push r13
0x2e8b6: push r12
0x2e8b8: push rbx
0x2e8b9: mov rbx, r9
0x2e8bc: mov r11, r8
0x2e8bf: mov r9, rcx
0x2e8c2: mov r8, rdx
0x2e8c5: mov r13, qword ptr [rsp + 0x48]
0x2e8ca: mov r12, qword ptr [rsp + 0x40]
0x2e8cf: mov r15, qword ptr [rsp + 0x38]
0x2e8d4: mov r14, qword ptr [rsp + 0x30]
0x2e8d9: call F1
0x2e8de: movzx rdi, byte ptr [rdi]
0x2e8e2: movzx rsi, byte ptr [rsi]
0x2e8e6: movzx r8, byte ptr [r8]
0x2e8ea: movzx r9, byte ptr [r9]
0x2e8ee: movzx r11, byte ptr [r11]
0x2e8f2: movzx rbx, byte ptr [rbx]
0x2e8f6: movzx r14, byte ptr [r14]
0x2e8fa: movzx r15, byte ptr [r15]
0x2e8fe: lea r10, [r13 + rsi]
0x2e903: add r10, r14
0x2e906: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2e90e: lea r10, [r13 + rsi]
0x2e913: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2e91b: lea r10, [r12 + r9]
0x2e91f: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2e927: lea r10, [r12 + r9]
0x2e92b: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2e933: mov r10b, byte ptr [r12 + rdi + 0x100]
0x2e93b: nop   [repeated 512 times]
0x2eb3b: pop rbx
0x2eb3c: pop r12
0x2eb3e: pop r13
0x2eb40: pop r14
0x2eb42: pop r15
0x2eb44: ret

== F38  start 0x2eb60  length 618 bytes ==
0x2eb60: push r15
0x2eb62: push r14
0x2eb64: push rbx
0x2eb65: mov rbx, r9
0x2eb68: mov r11, r8
0x2eb6b: mov r9, rcx
0x2eb6e: mov r8, rdx
0x2eb71: mov r15, qword ptr [rsp + 0x28]
0x2eb76: mov r14, qword ptr [rsp + 0x20]
0x2eb7b: call F1
0x2eb80: movzx rdi, byte ptr [rdi]
0x2eb84: movzx rsi, byte ptr [rsi]
0x2eb88: movzx r8, byte ptr [r8]
0x2eb8c: movzx r9, byte ptr [r9]
0x2eb90: movzx r11, byte ptr [r11]
0x2eb94: movzx rbx, byte ptr [rbx]
0x2eb98: lea r10, [r15 + rsi]
0x2eb9c: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2eba4: lea r10, [r15 + rsi]
0x2eba8: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2ebb0: lea r10, [r14 + r9]
0x2ebb4: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2ebbc: mov r10b, byte ptr [r14 + rdi + 0x100]
0x2ebc4: nop   [repeated 512 times]
0x2edc4: pop rbx
0x2edc5: pop r14
0x2edc7: pop r15
0x2edc9: ret

== F39  start 0x2ede0  length 576 bytes ==
0x2ede0: push rbx
0x2ede1: mov rbx, r9
0x2ede4: mov r11, r8
0x2ede7: mov r9, rcx
0x2edea: mov r8, rdx
0x2eded: call F1
0x2edf2: movzx rdi, byte ptr [rdi]
0x2edf6: movzx rsi, byte ptr [rsi]
0x2edfa: movzx r8, byte ptr [r8]
0x2edfe: movzx r9, byte ptr [r9]
0x2ee02: lea r10, [rbx + rsi]
0x2ee06: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2ee0e: mov r10b, byte ptr [r11 + r9 + 0x100]
0x2ee16: mov r10b, byte ptr [r11 + rdi + 0x100]
0x2ee1e: nop   [repeated 512 times]
0x2f01e: pop rbx
0x2f01f: ret

== F40  start 0x2f030  length 646 bytes ==
0x2f030: push r15
0x2f032: push r14
0x2f034: push rbx
0x2f035: mov rbx, r9
0x2f038: mov r11, r8
0x2f03b: mov r9, rcx
0x2f03e: mov r8, rdx
0x2f041: mov r15, qword ptr [rsp + 0x28]
0x2f046: mov r14, qword ptr [rsp + 0x20]
0x2f04b: call F1
0x2f050: movzx rdi, byte ptr [rdi]
0x2f054: movzx rsi, byte ptr [rsi]
0x2f058: movzx r8, byte ptr [r8]
0x2f05c: movzx r9, byte ptr [r9]
0x2f060: movzx r11, byte ptr [r11]
0x2f064: movzx rbx, byte ptr [rbx]
0x2f068: lea r10, [r15 + r8]
0x2f06c: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f074: lea r10, [r15 + rsi]
0x2f078: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f080: lea r10, [r15 + rsi]
0x2f084: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f08c: lea r10, [r14 + r9]
0x2f090: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2f098: lea r10, [r14 + rdi]
0x2f09c: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2f0a4: lea r10, [r14 + rdi]
0x2f0a8: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f0b0: nop   [repeated 512 times]
0x2f2b0: pop rbx
0x2f2b1: pop r14
0x2f2b3: pop r15
0x2f2b5: ret

== F41  start 0x2f2d0  length 718 bytes ==
0x2f2d0: push r15
0x2f2d2: push r14
0x2f2d4: push r13
0x2f2d6: push r12
0x2f2d8: push rbx
0x2f2d9: mov rbx, r9
0x2f2dc: mov r11, r8
0x2f2df: mov r9, rcx
0x2f2e2: mov r8, rdx
0x2f2e5: mov r13, qword ptr [rsp + 0x48]
0x2f2ea: mov r12, qword ptr [rsp + 0x40]
0x2f2ef: mov r15, qword ptr [rsp + 0x38]
0x2f2f4: mov r14, qword ptr [rsp + 0x30]
0x2f2f9: call F1
0x2f2fe: movzx rdi, byte ptr [rdi]
0x2f302: movzx rsi, byte ptr [rsi]
0x2f306: movzx r8, byte ptr [r8]
0x2f30a: movzx r9, byte ptr [r9]
0x2f30e: movzx r11, byte ptr [r11]
0x2f312: movzx rbx, byte ptr [rbx]
0x2f316: movzx r14, byte ptr [r14]
0x2f31a: movzx r15, byte ptr [r15]
0x2f31e: lea r10, [r13 + rdi]
0x2f323: add r10, r15
0x2f326: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f32e: lea r10, [r13 + rdi]
0x2f333: add r10, r11
0x2f336: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f33e: lea r10, [r13 + rsi]
0x2f343: add r10, r14
0x2f346: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f34e: lea r10, [r13 + rsi]
0x2f353: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f35b: lea r10, [r12 + rdi]
0x2f35f: add r10, r14
0x2f362: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f36a: lea r10, [r12 + rdi]
0x2f36e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f376: lea r10, [r12 + rsi]
0x2f37a: add r10, r15
0x2f37d: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f385: lea r10, [r12 + rsi]
0x2f389: add r10, r11
0x2f38c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f394: nop   [repeated 512 times]
0x2f594: pop rbx
0x2f595: pop r12
0x2f597: pop r13
0x2f599: pop r14
0x2f59b: pop r15
0x2f59d: ret

== F42  start 0x2f5b0  length 661 bytes ==
0x2f5b0: push r15
0x2f5b2: push r14
0x2f5b4: push r13
0x2f5b6: push r12
0x2f5b8: push rbx
0x2f5b9: mov rbx, r9
0x2f5bc: mov r11, r8
0x2f5bf: mov r9, rcx
0x2f5c2: mov r8, rdx
0x2f5c5: mov r13, qword ptr [rsp + 0x48]
0x2f5ca: mov r12, qword ptr [rsp + 0x40]
0x2f5cf: mov r15, qword ptr [rsp + 0x38]
0x2f5d4: mov r14, qword ptr [rsp + 0x30]
0x2f5d9: call F1
0x2f5de: movzx rdi, byte ptr [rdi]
0x2f5e2: movzx rsi, byte ptr [rsi]
0x2f5e6: movzx r8, byte ptr [r8]
0x2f5ea: movzx r9, byte ptr [r9]
0x2f5ee: movzx r11, byte ptr [r11]
0x2f5f2: movzx rbx, byte ptr [rbx]
0x2f5f6: movzx r14, byte ptr [r14]
0x2f5fa: movzx r15, byte ptr [r15]
0x2f5fe: lea r10, [r13 + rdi]
0x2f603: add r10, r14
0x2f606: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f60e: lea r10, [r13 + rdi]
0x2f613: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f61b: lea r10, [r12 + r9]
0x2f61f: mov r10b, byte ptr [r10 + r15 + 0x100]
0x2f627: lea r10, [r12 + r9]
0x2f62b: mov r10b, byte ptr [r10 + r11 + 0x100]
0x2f633: mov r10b, byte ptr [r12 + rsi + 0x100]
0x2f63b: nop   [repeated 512 times]
0x2f83b: pop rbx
0x2f83c: pop r12
0x2f83e: pop r13
0x2f840: pop r14
0x2f842: pop r15
0x2f844: ret

== F43  start 0x2f860  length 718 bytes ==
0x2f860: push r15
0x2f862: push r14
0x2f864: push r13
0x2f866: push r12
0x2f868: push rbx
0x2f869: mov rbx, r9
0x2f86c: mov r11, r8
0x2f86f: mov r9, rcx
0x2f872: mov r8, rdx
0x2f875: mov r13, qword ptr [rsp + 0x48]
0x2f87a: mov r12, qword ptr [rsp + 0x40]
0x2f87f: mov r15, qword ptr [rsp + 0x38]
0x2f884: mov r14, qword ptr [rsp + 0x30]
0x2f889: call F1
0x2f88e: movzx rdi, byte ptr [rdi]
0x2f892: movzx rsi, byte ptr [rsi]
0x2f896: movzx r8, byte ptr [r8]
0x2f89a: movzx r9, byte ptr [r9]
0x2f89e: movzx r11, byte ptr [r11]
0x2f8a2: movzx rbx, byte ptr [rbx]
0x2f8a6: movzx r14, byte ptr [r14]
0x2f8aa: movzx r15, byte ptr [r15]
0x2f8ae: lea r10, [r13 + rdi]
0x2f8b3: add r10, r15
0x2f8b6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f8be: lea r10, [r13 + rdi]
0x2f8c3: add r10, r11
0x2f8c6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f8ce: lea r10, [r13 + rsi]
0x2f8d3: add r10, r14
0x2f8d6: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f8de: lea r10, [r13 + rsi]
0x2f8e3: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f8eb: lea r10, [r12 + rdi]
0x2f8ef: add r10, r14
0x2f8f2: mov r10b, byte ptr [r10 + rbx + 0x100]
0x2f8fa: lea r10, [r12 + rdi]
0x2f8fe: mov r10b, byte ptr [r10 + r9 + 0x100]
0x2f906: lea r10, [r12 + rsi]
0x2f90a: add r10, r15
0x2f90d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f915: lea r10, [r12 + rsi]
0x2f919: add r10, r11
0x2f91c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x2f924: nop   [repeated 512 times]
0x2fb24: pop rbx
0x2fb25: pop r12
0x2fb27: pop r13
0x2fb29: pop r14
0x2fb2b: pop r15
0x2fb2d: ret
```

