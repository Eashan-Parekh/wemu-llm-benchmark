You are analyzing one low-level program function. Sample ID: S01.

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
  "sample_id": "S01",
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

== F0  start 0x1000  length 733973 bytes ==
0x1000: 55 48 89 e5 41 57 41 56 41 55 41 54 53 48 81 ec 68 10 02 00 48 89 bd c0 63 ff ff 48 89 b5 c8 63
0x1020: ff ff 48 89 95 d0 63 ff ff 48 89 8d d8 63 ff ff e8 cb ef 8f 00 89 85 e4 63 ff ff 31 c0 89 85 e0
0x1040: 63 ff ff 8b 8d e0 63 ff ff 48 63 c1 89 8c 85 e8 63 ff ff 83 c1 01 31 c0 81 f9 fc 26 00 00 89 8d
0x1060: e0 63 ff ff 89 85 bc 63 ff ff 0f 85 d3 ff ff ff 8b 95 bc 63 ff ff 89 95 b4 63 ff ff 8b 85 e4 63
0x1080: ff ff 89 85 b8 63 ff ff b9 fc 26 00 00 29 d1 31 d2 f7 f1 8b 85 b4 63 ff ff 89 d6 8b 95 b8 63 ff
0x10a0: ff 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 95 e4 63 ff ff 48 63 d0 8b b4 95 e8 63 ff
0x10c0: ff 48 63 d1 8b 94 95 e8 63 ff ff 48 63 c9 89 b4 8d e8 63 ff ff 48 63 c8 89 94 8d e8 63 ff ff 83
0x10e0: c0 01 3d fb 26 00 00 89 85 bc 63 ff ff 0f 85 7d ff ff ff 48 8b 85 c0 63 ff ff 49 89 e6 49 81 c6
0x1100: 40 c5 bb ff 4c 89 b5 90 56 ff ff 4c 89 f4 8a 48 0a c0 e9 06 80 e1 01 88 8d 77 ef fd ff 8b 95 a8
0x1120: 66 ff ff 48 83 c2 01 4c 69 ea c0 01 00 00 4c 89 ad 78 ef fd ff 4c 89 f7 4c 01 ef 48 89 bd 88 ef
0x1140: fd ff 8b 95 ac 66 ff ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89 85 80 ef fd ff 4c 89 f6 4c 01 c6
0x1160: 48 89 b5 90 ef fd ff 4d 89 c1 4d 29 e9 0f b6 c9 89 ca 48 89 d1 49 0f af c9 4c 01 e9 4d 89 e9 4d
0x1180: 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0e 00 4c 89 f1 48 01 d1 0f ae 39 8a 40 0a 24 01 88 85 b7 9c
0x11a0: fe ff 8b 8d 78 66 ff ff 48 83 c1 01 4c 69 e1 c0 01 00 00 4c 89 a5 e8 9c fe ff 4c 89 f3 4c 01 e3
0x11c0: 48 89 9d b8 9c fe ff 8b 8d 7c 66 ff ff 48 83 c1 01 4c 69 f9 c0 01 00 00 4c 89 bd f8 9c fe ff 4c
0x11e0: 89 f1 4c 01 f9 48 89 8d c0 9c fe ff 4d 89 f8 4d 29 e0 0f b6 c0 89 c2 48 89 d0 49 0f af c0 4c 01
0x1200: e0 4d 89 e0 4d 29 f8 49 0f af d0 4c 01 fa 41 c6 04 06 00 4c 89 f0 48 01 d0 0f ae 38 8b 85 b8 70
0x1220: ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4c 89 c2 48 81 ea 00 01 00 00 4c 89 f0 4c 01 c0 48 89 85
0x1240: 20 f2 fd ff 4d 89 f0 49 01 d0 0f ae 38 8b 85 bc 70 ff ff 48 83 c0 01 4c 69 c8 c0 01 00 00 4c 89
0x1260: ca 48 81 ea 00 01 00 00 4c 89 f0 4c 01 c8 48 89 85 28 f2 fd ff 4d 89 f1 49 01 d1 0f ae 38 0f ae
0x1280: f0 48 89 da e8 47 31 0b 00 44 8a 85 77 ef fd ff 4c 8b 9d 80 ef fd ff 48 8b 85 c0 63 ff ff 4c 8b
0x12a0: 8d c0 9c fe ff 0f ae f0 8a 40 0a d0 e8 24 01 88 85 77 2b fe ff 8b 8d 80 66 ff ff 48 83 c1 01 4c
0x12c0: 69 d1 c0 01 00 00 4c 89 95 a8 2b fe ff 4c 89 f7 4c 01 d7 48 89 bd 90 2b fe ff 8b 8d 84 66 ff ff
0x12e0: 48 83 c1 01 48 69 d1 c0 01 00 00 48 89 95 b8 2b fe ff 4c 89 f6 48 01 d6 48 89 b5 98 2b fe ff 48
0x1300: 89 d1 4c 29 d1 0f b6 c0 41 89 c2 4c 89 d0 48 0f af c1 48 8b 8d a8 2b fe ff 48 01 c8 48 29 d1 48
0x1320: 8b 95 88 ef fd ff 4c 0f af d1 48 8b 8d b8 2b fe ff 49 01 ca 48 8b 8d 90 ef fd ff 41 c6 04 06 00
0x1340: 4c 89 f0 4c 01 d0 0f ae 38 4c 89 d8 4c 29 e8 45 0f b6 c0 45 89 c2 4d 89 d0 4c 0f af c0 8a 85 b7
0x1360: 9c fe ff 4d 01 e8 4d 29 dd 4d 0f af d5 4d 01 da 43 c6 04 06 00 4d 89 f0 4d 01 d0 41 0f ae 38 4d
0x1380: 89 fa 4d 29 e2 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f af c2 4d
0x13a0: 01 f8 41 c6 04 06 00 4c 89 f0 4c 01 c0 0f ae 38 8b 85 c0 70 ff ff 48 83 c0 01 4c 69 d0 c0 01 00
0x13c0: 00 4d 89 d0 49 81 e8 00 01 00 00 4c 89 f0 4c 01 d0 48 89 85 30 f2 fd ff 4d 89 f2 4d 01 c2 0f ae
0x13e0: 38 8b 85 c4 70 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 49 89 c3 49 81 eb 00 01 00 00 4d 89 f0 49
0x1400: 01 c0 4c 89 85 38 f2 fd ff 4c 89 f0 4c 01 d8 41 0f ae 38 0f ae f0 48 83 ec 10 49 89 d8 4c 89 14
0x1420: 24 48 89 44 24 08 e8 15 32 0b 00 8a 8d 77 ef fd ff 4c 8b 95 78 ef fd ff 4c 8b 85 80 ef fd ff 48
0x1440: 8b bd 88 ef fd ff 48 8b b5 90 ef fd ff 48 8b 85 c0 63 ff ff 4c 8b 8d c0 9c fe ff 48 83 c4 10 0f
0x1460: ae f0 4d 89 c3 4d 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c 01
0x1480: c2 41 c6 04 0e 00 4c 89 f1 48 01 d1 0f ae 39 44 8a 40 0a 41 c0 e8 05 41 80 e0 01 44 88 85 ef f9
0x14a0: fd ff 8b 85 a0 66 ff ff 48 83 c0 01 4c 69 e8 c0 01 00 00 4c 89 ad f0 f9 fd ff 4c 89 f2 4c 01 ea
0x14c0: 48 89 95 00 fa fd ff 8b 85 a4 66 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4c 89 9d f8 f9 fd ff 4c
0x14e0: 89 f1 4c 01 d9 48 89 8d 08 fa fd ff 4c 89 d8 4c 29 e8 45 0f b6 c0 45 89 c2 4d 89 d0 4c 0f af c0
0x1500: 8a 85 b7 9c fe ff 4d 01 e8 4d 29 dd 4d 0f af d5 4d 01 da 43 c6 04 06 00 4d 89 f0 4d 01 d0 41 0f
0x1520: ae 38 4d 89 fa 4d 29 e2 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f
0x1540: af c2 4d 01 f8 41 c6 04 06 00 4c 89 f0 4c 01 c0 0f ae 38 8b 85 a0 70 ff ff 48 83 c0 01 4c 69 d0
0x1560: c0 01 00 00 4d 89 d0 49 81 e8 00 01 00 00 4c 89 f0 4c 01 d0 48 89 85 f0 f1 fd ff 4d 89 f2 4d 01
0x1580: c2 0f ae 38 8b 85 a4 70 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 49 89 c3 49 81 eb 00 01 00 00 4d
0x15a0: 89 f0 49 01 c0 4c 89 85 f8 f1 fd ff 4c 89 f0 4c 01 d8 41 0f ae 38 0f ae f0 48 83 ec 10 49 89 d8
0x15c0: 4c 89 14 24 48 89 44 24 08 e8 72 30 0b 00 48 8b 85 c0 63 ff ff 8a 8d ef f9 fd ff 4c 8b 95 f0 f9
0x15e0: fd ff 4c 8b 8d f8 f9 fd ff 48 8b 95 00 fa fd ff 48 83 c4 10 0f ae f0 44 8a 40 0a 41 c0 e8 02 41
0x1600: 80 e0 01 44 88 85 9f f9 fd ff 8b 85 88 66 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4c 89 9d a0 f9
0x1620: fd ff 4c 89 f7 4c 01 df 48 89 bd 78 f9 fd ff 8b 85 8c 66 ff ff 48 83 c0 01 4c 69 e8 c0 01 00 00
0x1640: 4c 89 ad b0 f9 fd ff 4c 89 f6 4c 01 ee 48 89 b5 80 f9 fd ff 4c 89 e8 4c 29 d8 45 0f b6 c0 45 89
0x1660: c3 4d 89 d8 4c 0f af c0 48 8b 85 a0 f9 fd ff 49 01 c0 4c 29 e8 4c 0f af d8 48 8b 85 c0 63 ff ff
0x1680: 4d 01 eb 43 c6 04 06 00 4d 89 f0 4d 01 d8 41 0f ae 38 4d 89 cb 4d 29 d3 0f b6 c9 41 89 c8 4c 89
0x16a0: c1 49 0f af cb 4c 01 d1 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 0e 00 4c 89 f1 4c 01 c1 0f ae 39
0x16c0: 8a 40 0a c0 e8 07 24 01 88 85 1f f9 fd ff 8b 8d b0 66 ff ff 48 83 c1 01 4c 69 e9 c0 01 00 00 4c
0x16e0: 89 ad 20 f9 fd ff 4d 89 f0 4d 01 e8 4c 89 85 30 f9 fd ff 8b 8d b4 66 ff ff 48 83 c1 01 4c 69 d1
0x1700: c0 01 00 00 4c 89 95 28 f9 fd ff 4d 89 f1 4d 01 d1 4c 89 8d 38 f9 fd ff 4d 89 d3 4d 29 eb 0f b6
0x1720: c0 89 c1 48 89 c8 49 0f af c3 4c 01 e8 4d 89 eb 4d 29 d3 49 0f af cb 4c 01 d1 41 c6 04 06 00 4c
0x1740: 89 f0 48 01 c8 0f ae 38 8b 85 d0 70 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4c 89 d1 48 81 e9 00
0x1760: 01 00 00 4c 89 f0 4c 01 d0 48 89 85 40 f2 fd ff 4d 89 f2 49 01 ca 0f ae 38 8b 85 d4 70 ff ff 48
0x1780: 83 c0 01 48 69 c0 c0 01 00 00 48 89 c1 48 81 e9 00 01 00 00 4d 89 f3 49 01 c3 4c 89 9d 48 f2 fd
0x17a0: ff 4c 89 f0 48 01 c8 48 8b 8d 08 fa fd ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44
0x17c0: 24 08 e8 79 2e 0b 00 48 8b 85 c0 63 ff ff 44 8a 95 1f f9 fd ff 4c 8b 85 30 f9 fd ff 4c 8b 8d 38
0x17e0: f9 fd ff 4c 8b 9d c0 9c fe ff 48 83 c4 10 0f ae f0 8a 48 0a c0 e9 03 80 e1 01 88 8d 67 f9 fd ff
0x1800: 8b 85 90 66 ff ff 48 83 c0 01 48 69 d0 c0 01 00 00 48 89 95 68 f9 fd ff 4c 89 f7 48 01 d7 48 89
0x1820: bd 88 f9 fd ff 8b 85 94 66 ff ff 48 83 c0 01 48 69 f0 c0 01 00 00 48 89 b5 70 f9 fd ff 4c 89 f0
0x1840: 48 01 f0 48 89 85 c8 f9 fd ff 48 89 f0 48 29 d0 0f b6 c9 89 ca 48 89 d1 48 0f af c8 48 8b 85 68
0x1860: f9 fd ff 48 01 c1 48 29 f0 48 0f af d0 48 8b 85 c0 63 ff ff 48 01 f2 41 c6 04 0e 00 4c 89 f1 48
0x1880: 01 d1 0f ae 39 8a 40 0a c0 e8 04 24 01 88 85 97 fa fd ff 8b 8d 98 66 ff ff 48 83 c1 01 48 69 c9
0x18a0: c0 01 00 00 48 89 8d 98 fa fd ff 4c 89 f2 48 01 ca 48 89 95 a8 fa fd ff 8b 95 9c 66 ff ff 48 83
0x18c0: c2 01 48 69 f2 c0 01 00 00 48 89 b5 a0 fa fd ff 4c 89 f2 48 01 f2 48 89 95 b0 fa fd ff 48 89 f2
0x18e0: 48 29 ca 0f b6 c0 89 c1 48 89 c8 48 0f af c2 48 8b 95 98 fa fd ff 48 01 d0 48 29 f2 48 8b b5 c8
0x1900: f9 fd ff 48 0f af ca 48 8b 95 a0 fa fd ff 48 01 d1 48 8b 95 a8 fa fd ff 41 c6 04 06 00 4c 89 f0
0x1920: 48 01 c8 48 8b 8d 28 f9 fd ff 0f ae 38 48 89 c8 4c 29 e8 45 0f b6 d2 45 89 d5 4d 89 ea 4c 0f af
0x1940: d0 48 8b 85 20 f9 fd ff 49 01 c2 48 29 c8 48 8b 8d b0 fa fd ff 4c 0f af e8 48 8b 85 28 f9 fd ff
0x1960: 49 01 c5 8a 85 b7 9c fe ff 43 c6 04 16 00 4d 89 f2 4d 01 ea 41 0f ae 3a 4d 89 fd 4d 29 e5 0f b6
0x1980: c0 41 89 c2 4c 89 d0 49 0f af c5 4c 01 e0 4d 29 fc 4d 0f af d4 4d 01 fa 41 c6 04 06 00 4c 89 f0
0x19a0: 4c 01 d0 0f ae 38 8b 85 d8 70 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d7 49 81 ef 00 01 00
0x19c0: 00 4c 89 f0 4c 01 d0 48 89 85 50 f2 fd ff 4d 89 f2 4d 01 fa 0f ae 38 8b 85 dc 70 ff ff 48 83 c0
0x19e0: 01 48 69 c0 c0 01 00 00 49 89 c4 49 81 ec 00 01 00 00 4d 89 f7 49 01 c7 4c 89 bd 58 f2 fd ff 4c
0x1a00: 89 f0 4c 01 e0 41 0f ae 3f 0f ae f0 48 83 ec 20 48 89 1c 24 4c 89 5c 24 08 4c 89 54 24 10 48 89
0x1a20: 44 24 18 e8 e8 2e 0b 00 48 8b 85 c0 63 ff ff 48 83 c4 20 0f ae f0 8a 08 d0 e9 80 e1 01 88 8d 4f
0x1a40: 2d fe ff 8b 95 00 64 ff ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 80 2d fe ff 4c 89 f7 4c 01
0x1a60: cf 48 89 bd 68 2d fe ff 8b 95 04 64 ff ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89 85 90 2d fe ff
0x1a80: 4c 89 f6 4c 01 c6 48 89 b5 70 2d fe ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c
0x1aa0: 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0e 00 4c 89 f1 48 01 d1 0f ae 39 44 8a 00 41 c0 e8
0x1ac0: 06 41 80 e0 01 44 88 85 9f ef fd ff 8b 8d 28 64 ff ff 48 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d
0x1ae0: a0 ef fd ff 4c 89 f2 4c 01 da 48 89 95 b0 ef fd ff 8b 8d 2c 64 ff ff 48 83 c1 01 4c 69 d1 c0 01
0x1b00: 00 00 4c 89 95 a8 ef fd ff 4c 89 f1 4c 01 d1 48 89 8d b8 ef fd ff 4c 89 d3 4c 29 db 45 0f b6 c0
0x1b20: 45 89 c1 4d 89 c8 4c 0f af c3 4d 01 d8 4d 29 d3 4d 0f af cb 4d 01 d1 43 c6 04 06 00 4d 89 f0 4d
0x1b40: 01 c8 41 0f ae 38 8a 00 24 01 88 85 47 9c fe ff 44 8b 85 f8 63 ff ff 49 83 c0 01 4d 69 e0 c0 01
0x1b60: 00 00 4c 89 a5 78 9c fe ff 4c 89 f3 4c 01 e3 48 89 9d 48 9c fe ff 44 8b 85 fc 63 ff ff 49 83 c0
0x1b80: 01 4d 69 f8 c0 01 00 00 4c 89 bd 88 9c fe ff 4d 89 f1 4d 01 f9 4c 89 8d 50 9c fe ff 4d 89 fa 4d
0x1ba0: 29 e2 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f af c2 4d 01 f8 41
0x1bc0: c6 04 06 00 4c 89 f0 4c 01 c0 0f ae 38 8b 85 00 72 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89
0x1be0: d0 49 81 e8 00 01 00 00 4c 89 f0 4c 01 d0 48 89 85 90 f2 fd ff 4d 89 f2 4d 01 c2 0f ae 38 8b 85
0x1c00: 04 72 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 49 89 c3 49 81 eb 00 01 00 00 4d 89 f0 49 01 c0 4c
0x1c20: 89 85 98 f2 fd ff 4c 89 f0 4c 01 d8 41 0f ae 38 0f ae f0 48 83 ec 10 49 89 d8 4c 89 14 24 48 89
0x1c40: 44 24 08 e8 f8 29 0b 00 8a 95 9f ef fd ff 4c 8b 95 a0 ef fd ff 4c 8b 8d a8 ef fd ff 48 8b bd b0
0x1c60: ef fd ff 48 8b b5 b8 ef fd ff 8a 85 47 9c fe ff 48 8b 8d 50 9c fe ff 48 83 c4 10 0f ae f0 4d 89
0x1c80: cb 4d 29 d3 0f b6 d2 41 89 d0 4c 89 c2 49 0f af d3 4c 01 d2 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6
0x1ca0: 04 16 00 4c 89 f2 4c 01 c2 0f ae 3a 4d 89 f8 4d 29 e0 0f b6 c0 89 c2 48 89 d0 49 0f af c0 4c 01
0x1cc0: e0 4d 89 e0 4d 29 f8 49 0f af d0 4c 01 fa 41 c6 04 06 00 4c 89 f0 48 01 d0 0f ae 38 8b 85 08 72
0x1ce0: ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4c 89 c2 48 81 ea 00 01 00 00 4c 89 f0 4c 01 c0 48 89 85
0x1d00: a0 f2 fd ff 4d 89 f0 49 01 d0 0f ae 38 8b 85 0c 72 ff ff 48 83 c0 01 4c 69 c8 c0 01 00 00 4c 89
0x1d20: ca 48 81 ea 00 01 00 00 4c 89 f0 4c 01 c8 48 89 85 a8 f2 fd ff 4d 89 f1 49 01 d1 0f ae 38 0f ae
0x1d40: f0 48 89 da e8 87 26 0b 00 8a 8d 9f ef fd ff 4c 8b 95 a0 ef fd ff 4c 8b 85 a8 ef fd ff 48 8b bd
0x1d60: b0 ef fd ff 48 8b b5 b8 ef fd ff 48 8b 85 c0 63 ff ff 4c 8b 8d 50 9c fe ff 0f ae f0 4d 89 c3 4d
0x1d80: 29 d3 0f b6 c9 89 ca 48 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c 01 c2 41 c6 04 0e 00
0x1da0: 4c 89 f1 48 01 d1 0f ae 39 44 8a 00 41 c0 e8 05 41 80 e0 01 44 88 85 cf fb fd ff 8b 85 20 64 ff
0x1dc0: ff 48 83 c0 01 4c 69 e8 c0 01 00 00 4c 89 ad d0 fb fd ff 4c 89 f2 4c 01 ea 48 89 95 e0 fb fd ff
0x1de0: 8b 85 24 64 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4c 89 9d d8 fb fd ff 4c 89 f1 4c 01 d9 48 89
0x1e00: 8d e8 fb fd ff 4c 89 d8 4c 29 e8 45 0f b6 c0 45 89 c2 4d 89 d0 4c 0f af c0 8a 85 47 9c fe ff 4d
0x1e20: 01 e8 4d 29 dd 4d 0f af d5 4d 01 da 43 c6 04 06 00 4d 89 f0 4d 01 d0 41 0f ae 38 4d 89 fa 4d 29
0x1e40: e2 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f af c2 4d 01 f8 41 c6
0x1e60: 04 06 00 4c 89 f0 4c 01 c0 0f ae 38 8b 85 e8 71 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d0
0x1e80: 49 81 e8 00 01 00 00 4c 89 f0 4c 01 d0 48 89 85 60 f2 fd ff 4d 89 f2 4d 01 c2 0f ae 38 8b 85 ec
0x1ea0: 71 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 49 89 c3 49 81 eb 00 01 00 00 4d 89 f0 49 01 c0 4c 89
0x1ec0: 85 68 f2 fd ff 4c 89 f0 4c 01 d8 41 0f ae 38 0f ae f0 48 83 ec 10 49 89 d8 4c 89 14 24 48 89 44
0x1ee0: 24 08 e8 59 27 0b 00 48 8b 85 c0 63 ff ff 8a 8d cf fb fd ff 4c 8b 95 d0 fb fd ff 4c 8b 8d d8 fb
0x1f00: fd ff 48 8b 95 e0 fb fd ff 48 83 c4 10 0f ae f0 44 8a 00 41 c0 e8 02 41 80 e0 01 44 88 85 37 fb
0x1f20: fd ff 8b 85 08 64 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4c 89 9d 38 fb fd ff 4c 89 f7 4c 01 df
0x1f40: 48 89 bd 10 fb fd ff 8b 85 0c 64 ff ff 48 83 c0 01 4c 69 e8 c0 01 00 00 4c 89 ad 48 fb fd ff 4c
0x1f60: 89 f6 4c 01 ee 48 89 b5 18 fb fd ff 4c 89 e8 4c 29 d8 45 0f b6 c0 45 89 c3 4d 89 d8 4c 0f af c0
0x1f80: 48 8b 85 38 fb fd ff 49 01 c0 4c 29 e8 4c 0f af d8 48 8b 85 c0 63 ff ff 4d 01 eb 43 c6 04 06 00
0x1fa0: 4d 89 f0 4d 01 d8 41 0f ae 38 4d 89 cb 4d 29 d3 0f b6 c9 41 89 c8 4c 89 c1 49 0f af cb 4c 01 d1
0x1fc0: 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 0e 00 4c 89 f1 4c 01 c1 0f ae 39 8a 00 c0 e8 07 24 01 88
0x1fe0: 85 87 fb fd ff 8b 8d 30 64 ff ff 48 83 c1 01 4c 69 e9 c0 01 00 00 4c 89 ad 88 fb fd ff 4d 89 f0
0x2000: 4d 01 e8 4c 89 85 98 fb fd ff 8b 8d 34 64 ff ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 90 fb
0x2020: fd ff 4d 89 f1 4d 01 d1 4c 89 8d a0 fb fd ff 4d 89 d3 4d 29 eb 0f b6 c0 89 c1 48 89 c8 49 0f af
0x2040: c3 4c 01 e8 4d 89 eb 4d 29 d3 49 0f af cb 4c 01 d1 41 c6 04 06 00 4c 89 f0 48 01 c8 0f ae 38 8b
0x2060: 85 18 72 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4c 89 d1 48 81 e9 00 01 00 00 4c 89 f0 4c 01 d0
0x2080: 48 89 85 b0 f2 fd ff 4d 89 f2 49 01 ca 0f ae 38 8b 85 1c 72 ff ff 48 83 c0 01 48 69 c0 c0 01 00
0x20a0: 00 48 89 c1 48 81 e9 00 01 00 00 4d 89 f3 49 01 c3 4c 89 9d b8 f2 fd ff 4c 89 f0 48 01 c8 48 8b
0x20c0: 8d e8 fb fd ff 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 62 25 0b 00 48 8b
0x20e0: 85 c0 63 ff ff 44 8a 95 87 fb fd ff 4c 8b 85 98 fb fd ff 4c 8b 8d a0 fb fd ff 4c 8b 9d 50 9c fe
0x2100: ff 48 83 c4 10 0f ae f0 8a 08 c0 e9 03 80 e1 01 88 8d ff fa fd ff 8b 85 10 64 ff ff 48 83 c0 01
0x2120: 48 69 d0 c0 01 00 00 48 89 95 00 fb fd ff 4c 89 f7 48 01 d7 48 89 bd 20 fb fd ff 8b 85 14 64 ff
0x2140: ff 48 83 c0 01 48 69 f0 c0 01 00 00 48 89 b5 08 fb fd ff 4c 89 f0 48 01 f0 48 89 85 60 fb fd ff
0x2160: 48 89 f0 48 29 d0 0f b6 c9 89 ca 48 89 d1 48 0f af c8 48 8b 85 00 fb fd ff 48 01 c1 48 29 f0 48
0x2180: 0f af d0 48 8b 85 c0 63 ff ff 48 01 f2 41 c6 04 0e 00 4c 89 f1 48 01 d1 0f ae 39 8a 00 c0 e8 04
0x21a0: 24 01 88 85 77 fc fd ff 8b 8d 18 64 ff ff 48 83 c1 01 48 69 c9 c0 01 00 00 48 89 8d 78 fc fd ff
0x21c0: 4c 89 f2 48 01 ca 48 89 95 88 fc fd ff 8b 95 1c 64 ff ff 48 83 c2 01 48 69 f2 c0 01 00 00 48 89
0x21e0: b5 80 fc fd ff 4c 89 f2 48 01 f2 48 89 95 90 fc fd ff 48 89 f2 48 29 ca 0f b6 c0 89 c1 48 89 c8
0x2200: 48 0f af c2 48 8b 95 78 fc fd ff 48 01 d0 48 29 f2 48 8b b5 60 fb fd ff 48 0f af ca 48 8b 95 80
0x2220: fc fd ff 48 01 d1 48 8b 95 88 fc fd ff 41 c6 04 06 00 4c 89 f0 48 01 c8 48 8b 8d 90 fb fd ff 0f
0x2240: ae 38 48 89 c8 4c 29 e8 45 0f b6 d2 45 89 d5 4d 89 ea 4c 0f af d0 48 8b 85 88 fb fd ff 49 01 c2
0x2260: 48 29 c8 48 8b 8d 90 fc fd ff 4c 0f af e8 48 8b 85 90 fb fd ff 49 01 c5 8a 85 47 9c fe ff 43 c6
0x2280: 04 16 00 4d 89 f2 4d 01 ea 41 0f ae 3a 4d 89 fd 4d 29 e5 0f b6 c0 41 89 c2 4c 89 d0 49 0f af c5
0x22a0: 4c 01 e0 4d 29 fc 4d 0f af d4 4d 01 fa 41 c6 04 06 00 4c 89 f0 4c 01 d0 0f ae 38 8b 85 20 72 ff
0x22c0: ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d7 49 81 ef 00 01 00 00 4c 89 f0 4c 01 d0 48 89 85 c0
0x22e0: f2 fd ff 4d 89 f2 4d 01 fa 0f ae 38 8b 85 24 72 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 49 89 c4
0x2300: 49 81 ec 00 01 00 00 4d 89 f7 49 01 c7 4c 89 bd c8 f2 fd ff 4c 89 f0 4c 01 e0 41 0f ae 3f 0f ae
0x2320: f0 48 83 ec 20 48 89 1c 24 4c 89 5c 24 08 4c 89 54 24 10 48 89 44 24 18 e8 d3 25 0b 00 48 8b 85
0x2340: c0 63 ff ff 48 83 c4 20 0f ae f0 8a 48 05 d0 e9 80 e1 01 88 8d 27 2f fe ff 8b 95 40 65 ff ff 48
0x2360: 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 58 2f fe ff 4c 89 f7 4c 01 cf 48 89 bd 40 2f fe ff 8b 95
0x2380: 44 65 ff ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89 85 68 2f fe ff 4c 89 f6 4c 01 c6 48 89 b5 48
0x23a0: 2f fe ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c
0x23c0: 01 c2 41 c6 04 0e 00 4c 89 f1 48 01 d1 0f ae 39 44 8a 40 05 41 c0 e8 06 41 80 e0 01 44 88 85 c7
0x23e0: ef fd ff 8b 8d 68 65 ff ff 48 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d c8 ef fd ff 4c 89 f2 4c 01
0x2400: da 48 89 95 d8 ef fd ff 8b 8d 6c 65 ff ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 d0 ef fd ff
0x2420: 4c 89 f1 4c 01 d1 48 89 8d e0 ef fd ff 4c 89 d3 4c 29 db 45 0f b6 c0 45 89 c1 4d 89 c8 4c 0f af
0x2440: c3 4d 01 d8 4d 29 d3 4d 0f af cb 4d 01 d1 43 c6 04 06 00 4d 89 f0 4d 01 c8 41 0f ae 38 8a 40 05
0x2460: 24 01 88 85 27 9d fe ff 44 8b 85 38 65 ff ff 49 83 c0 01 4d 69 e0 c0 01 00 00 4c 89 a5 58 9d fe
0x2480: ff 4c 89 f3 4c 01 e3 48 89 9d 28 9d fe ff 44 8b 85 3c 65 ff ff 49 83 c0 01 4d 69 f8 c0 01 00 00
0x24a0: 4c 89 bd 68 9d fe ff 4d 89 f1 4d 01 f9 4c 89 8d 30 9d fe ff 4d 89 fa 4d 29 e2 0f b6 c0 41 89 c0
0x24c0: 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f af c2 4d 01 f8 41 c6 04 06 00 4c 89 f0 4c
0x24e0: 01 c0 0f ae 38 8b 85 28 73 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d0 49 81 e8 00 01 00 00
0x2500: 4c 89 f0 4c 01 d0 48 89 85 00 f3 fd ff 4d 89 f2 4d 01 c2 0f ae 38 8b 85 2c 73 ff ff 48 83 c0 01
0x2520: 48 69 c0 c0 01 00 00 49 89 c3 49 81 eb 00 01 00 00 4d 89 f0 49 01 c0 4c 89 85 08 f3 fd ff 4c 89
0x2540: f0 4c 01 d8 41 0f ae 38 0f ae f0 48 83 ec 10 49 89 d8 4c 89 14 24 48 89 44 24 08 e8 e0 20 0b 00
0x2560: 8a 95 c7 ef fd ff 4c 8b 95 c8 ef fd ff 4c 8b 8d d0 ef fd ff 48 8b bd d8 ef fd ff 48 8b b5 e0 ef
0x2580: fd ff 8a 85 27 9d fe ff 48 8b 8d 30 9d fe ff 48 83 c4 10 0f ae f0 4d 89 cb 4d 29 d3 0f b6 d2 41
0x25a0: 89 d0 4c 89 c2 49 0f af d3 4c 01 d2 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 16 00 4c 89 f2 4c 01
0x25c0: c2 0f ae 3a 4d 89 f8 4d 29 e0 0f b6 c0 89 c2 48 89 d0 49 0f af c0 4c 01 e0 4d 89 e0 4d 29 f8 49
0x25e0: 0f af d0 4c 01 fa 41 c6 04 06 00 4c 89 f0 48 01 d0 0f ae 38 8b 85 30 73 ff ff 48 83 c0 01 4c 69
0x2600: c0 c0 01 00 00 4c 89 c2 48 81 ea 00 01 00 00 4c 89 f0 4c 01 c0 48 89 85 10 f3 fd ff 4d 89 f0 49
0x2620: 01 d0 0f ae 38 8b 85 34 73 ff ff 48 83 c0 01 4c 69 c8 c0 01 00 00 4c 89 ca 48 81 ea 00 01 00 00
0x2640: 4c 89 f0 4c 01 c8 48 89 85 18 f3 fd ff 4d 89 f1 49 01 d1 0f ae 38 0f ae f0 48 89 da e8 6f 1d 0b
0x2660: 00 8a 8d c7 ef fd ff 4c 8b 95 c8 ef fd ff 4c 8b 85 d0 ef fd ff 48 8b bd d8 ef fd ff 48 8b b5 e0
0x2680: ef fd ff 48 8b 85 c0 63 ff ff 4c 8b 8d 30 9d fe ff 0f ae f0 4d 89 c3 4d 29 d3 0f b6 c9 89 ca 48
0x26a0: 89 d1 49 0f af cb 4c 01 d1 4d 29 c2 49 0f af d2 4c 01 c2 41 c6 04 0e 00 4c 89 f1 48 01 d1 0f ae
0x26c0: 39 44 8a 40 05 41 c0 e8 05 41 80 e0 01 44 88 85 af fd fd ff 8b 85 60 65 ff ff 48 83 c0 01 4c 69
0x26e0: e8 c0 01 00 00 4c 89 ad b0 fd fd ff 4c 89 f2 4c 01 ea 48 89 95 c0 fd fd ff 8b 85 64 65 ff ff 48
0x2700: 83 c0 01 4c 69 d8 c0 01 00 00 4c 89 9d b8 fd fd ff 4c 89 f1 4c 01 d9 48 89 8d c8 fd fd ff 4c 89
0x2720: d8 4c 29 e8 45 0f b6 c0 45 89 c2 4d 89 d0 4c 0f af c0 8a 85 27 9d fe ff 4d 01 e8 4d 29 dd 4d 0f
0x2740: af d5 4d 01 da 43 c6 04 06 00 4d 89 f0 4d 01 d0 41 0f ae 38 4d 89 fa 4d 29 e2 0f b6 c0 41 89 c0
0x2760: 4c 89 c0 49 0f af c2 4c 01 e0 4d 89 e2 4d 29 fa 4d 0f af c2 4d 01 f8 41 c6 04 06 00 4c 89 f0 4c
0x2780: 01 c0 0f ae 38 8b 85 10 73 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d0 49 81 e8 00 01 00 00
0x27a0: 4c 89 f0 4c 01 d0 48 89 85 d0 f2 fd ff 4d 89 f2 4d 01 c2 0f ae 38 8b 85 14 73 ff ff 48 83 c0 01
0x27c0: 48 69 c0 c0 01 00 00 49 89 c3 49 81 eb 00 01 00 00 4d 89 f0 49 01 c0 4c 89 85 d8 f2 fd ff 4c 89
0x27e0: f0 4c 01 d8 41 0f ae 38 0f ae f0 48 83 ec 10 49 89 d8 4c 89 14 24 48 89 44 24 08 e8 40 1e 0b 00
[... 712996 bytes of F0 omitted ...]
0xb0924: 4c 01 ef 8b 85 cc 6b ff ff 48 83 c0 01 4c 69 e0 c0 01 00 00 4c 01 e6 4c 89 e0 4c 29 e8 45 0f b6
0xb0944: d2 45 89 d7 4d 89 fa 4c 0f af d0 48 8b 85 90 56 ff ff 4d 01 ea 4d 29 e5 4d 0f af fd 4d 01 e7 42
0xb0964: c6 04 10 00 49 89 c2 4d 01 fa 41 0f ae 3a 44 8b 95 c8 6f ff ff 49 83 c2 01 4d 69 d2 c0 01 00 00
0xb0984: 4d 89 d4 49 81 ec 00 01 00 00 49 89 c7 4d 01 d7 4c 89 bd 30 62 ff ff 49 89 c2 4d 01 e2 41 0f ae
0xb09a4: 3f 44 8b bd cc 6f ff ff 49 83 c7 01 4d 69 ef c0 01 00 00 4d 89 ec 49 81 ec 00 01 00 00 49 89 c7
0xb09c4: 4d 01 ef 4c 89 bd 20 62 ff ff 4c 01 e0 41 0f ae 3f 0f ae f0 48 83 ec 20 4c 89 34 24 4c 89 5c 24
0xb09e4: 08 4c 89 54 24 10 48 89 44 24 18 e8 1c 3f 00 00 48 8b bd 28 56 ff ff 48 8b b5 30 56 ff ff 48 8b
0xb0a04: 95 38 56 ff ff 48 8b 8d 40 56 ff ff 4c 8b 85 48 56 ff ff 4c 8b 8d 50 56 ff ff 4c 8b 9d 58 56 ff
0xb0a24: ff 48 8b 85 90 56 ff ff 48 83 c4 20 0f ae f0 44 8b 95 d0 6f ff ff 49 83 c2 01 4d 69 d2 c0 01 00
0xb0a44: 00 4d 89 d7 49 81 ef 00 01 00 00 49 89 c6 4d 01 d6 4c 89 b5 48 62 ff ff 49 89 c2 4d 01 fa 41 0f
0xb0a64: ae 3e 44 8b b5 d4 6f ff ff 49 83 c6 01 4d 69 e6 c0 01 00 00 4d 89 e7 49 81 ef 00 01 00 00 49 89
0xb0a84: c6 4d 01 e6 4c 89 b5 38 62 ff ff 4c 01 f8 41 0f ae 3e 0f ae f0 48 83 ec 20 48 89 1c 24 4c 89 5c
0xb0aa4: 24 08 4c 89 54 24 10 48 89 44 24 18 e8 1b 4c 00 00 48 8b bd 60 56 ff ff 48 8b b5 68 56 ff ff 48
0xb0ac4: 8b 95 70 56 ff ff 48 8b 8d 78 56 ff ff 4c 8b 85 80 56 ff ff 4c 8b 8d 88 56 ff ff 48 8b 85 90 56
0xb0ae4: ff ff 48 83 c4 20 0f ae f0 44 8b 95 d8 6f ff ff 49 83 c2 01 4d 69 d2 c0 01 00 00 4c 89 d3 48 81
0xb0b04: eb 00 01 00 00 49 89 c3 4d 01 d3 4c 89 9d 60 62 ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d dc
0xb0b24: 6f ff ff 49 83 c3 01 4d 69 f3 c0 01 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89
0xb0b44: 9d 50 62 ff ff 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 db 3a 00
0xb0b64: 00 48 8b 85 90 56 ff ff 48 8b bd 98 56 ff ff 48 8b b5 a0 56 ff ff 48 8b 95 a8 56 ff ff 48 8b 8d
0xb0b84: b0 56 ff ff 4c 8b 85 b8 56 ff ff 4c 8b 8d c0 56 ff ff 48 83 c4 10 0f ae f0 44 8b 95 e0 6f ff ff
0xb0ba4: 49 83 c2 01 4d 69 d2 c0 01 00 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3 4d 01 d3 4c 89 9d 78 62
0xb0bc4: ff ff 49 89 c2 49 01 da 41 0f ae 3b 44 8b 9d e4 6f ff ff 49 83 c3 01 4d 69 f3 c0 01 00 00 4c 89
0xb0be4: f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89 9d 68 62 ff ff 48 01 d8 41 0f ae 3b 0f ae f0 48
0xb0c04: 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 4b 45 00 00 48 8b bd c8 56 ff ff 48 83 c4 10 0f ae f0 e8
0xb0c24: 68 37 00 00 48 8b bd d0 56 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 3f 63 ff ff e8 4d 37 00 00 48
0xb0c44: 8b bd d8 56 ff ff 8a 8d 3f 63 ff ff 48 3d b5 00 00 00 0f 92 c0 30 c8 34 ff 88 85 bf 62 ff ff e8
0xb0c64: 28 37 00 00 48 8b bd e0 56 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 40 63 ff ff e8 0d 37 00 00 48
0xb0c84: 8b bd e8 56 ff ff 8a 95 40 63 ff ff 48 89 c1 8a 85 bf 62 ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30
0xb0ca4: d1 80 f1 ff 88 8d c0 62 ff ff 08 c8 88 85 07 57 ff ff e8 d5 36 00 00 48 8b bd f0 56 ff ff 48 3d
0xb0cc4: b5 00 00 00 0f 92 c0 88 85 41 63 ff ff e8 ba 36 00 00 48 8b bd f8 56 ff ff 8a 95 41 63 ff ff 48
0xb0ce4: 89 c1 8a 85 07 57 ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d c1 62 ff ff 08 c8 88
0xb0d04: 85 1f 57 ff ff e8 82 36 00 00 48 8b bd 08 57 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 42 63 ff ff
0xb0d24: e8 67 36 00 00 48 8b bd 10 57 ff ff 8a 95 42 63 ff ff 48 89 c1 8a 85 1f 57 ff ff 48 81 f9 b5 00
0xb0d44: 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d c2 62 ff ff 08 c8 88 85 37 57 ff ff e8 2f 36 00 00 48 8b bd
0xb0d64: 20 57 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 43 63 ff ff e8 14 36 00 00 48 8b bd 28 57 ff ff 8a
0xb0d84: 95 43 63 ff ff 48 89 c1 8a 85 37 57 ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d c3
0xb0da4: 62 ff ff 08 c8 88 85 4f 57 ff ff e8 dc 35 00 00 48 8b bd 38 57 ff ff 48 3d b5 00 00 00 0f 92 c0
0xb0dc4: 88 85 44 63 ff ff e8 c1 35 00 00 48 8b bd 40 57 ff ff 8a 95 44 63 ff ff 48 89 c1 8a 85 4f 57 ff
0xb0de4: ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d c4 62 ff ff 08 c8 88 85 67 57 ff ff e8 89
0xb0e04: 35 00 00 48 8b bd 50 57 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 45 63 ff ff e8 6e 35 00 00 48 8b
0xb0e24: bd 58 57 ff ff 8a 95 45 63 ff ff 48 89 c1 8a 85 67 57 ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1
0xb0e44: 80 f1 ff 88 8d c5 62 ff ff 08 c8 88 85 7f 57 ff ff e8 36 35 00 00 48 8b bd 68 57 ff ff 48 3d b5
0xb0e64: 00 00 00 0f 92 c0 88 85 46 63 ff ff e8 1b 35 00 00 48 8b bd 70 57 ff ff 8a 95 46 63 ff ff 48 89
0xb0e84: c1 8a 85 7f 57 ff ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d c6 62 ff ff 08 c8 88 85
0xb0ea4: 97 57 ff ff e8 e3 34 00 00 48 8b bd 80 57 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 47 63 ff ff e8
0xb0ec4: c8 34 00 00 48 8b bd 88 57 ff ff 8a 95 47 63 ff ff 48 89 c1 8a 85 97 57 ff ff 48 81 f9 b5 00 00
0xb0ee4: 00 0f 92 c1 30 d1 80 f1 ff 88 8d c7 62 ff ff 08 c8 88 85 af 57 ff ff e8 90 34 00 00 48 8b bd 98
0xb0f04: 57 ff ff 48 3d b5 00 00 00 0f 92 c0 88 85 48 63 ff ff e8 75 34 00 00 48 8b bd a0 57 ff ff
[... 11253 bytes of F0 omitted ...]
0xb3b17: 24 01 d0 e0 08 c1 8a 85 29 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 2a 63 ff ff 24 01 c0 e0 03 08 c1
0xb3b37: 8a 85 2b 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 2c 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 2d 63 ff ff
0xb3b57: 24 01 c0 e0 06 08 c1 8a 85 2e 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d8 63 ff ff 88 48 0d 8a 8d
0xb3b77: 2f 63 ff ff 8a 85 30 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 31 63 ff ff 24 01 c0 e0 02 08 c1
0xb3b97: 8a 85 32 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 33 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 34 63 ff ff
0xb3bb7: 24 01 c0 e0 05 08 c1 8a 85 35 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 36 63 ff ff 24 01 c0 e0 07 08
0xb3bd7: c1 48 8b 85 d8 63 ff ff 88 48 0e 8a 8d 37 63 ff ff 8a 85 38 63 ff ff 80 e1 01 24 01 d0 e0 08 c1
0xb3bf7: 8a 85 39 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 3a 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 3b 63 ff ff
0xb3c17: 24 01 c0 e0 04 08 c1 8a 85 3c 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 3d 63 ff ff 24 01 c0 e0 06 08
0xb3c37: c1 8a 85 3e 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d8 63 ff ff 88 48 0f 8a 8d 3f 63 ff ff 8a 85
0xb3c57: 40 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 41 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 42 63 ff ff
0xb3c77: 24 01 c0 e0 03 08 c1 8a 85 43 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 44 63 ff ff 24 01 c0 e0 05 08
0xb3c97: c1 8a 85 45 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 46 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63
0xb3cb7: ff ff 88 08 8a 8d 47 63 ff ff 8a 85 48 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 49 63 ff ff 24
0xb3cd7: 01 c0 e0 02 08 c1 8a 85 4a 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 4b 63 ff ff 24 01 c0 e0 04 08 c1
0xb3cf7: 8a 85 4c 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 4d 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 4e 63 ff ff
0xb3d17: 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 01 8a 8d 4f 63 ff ff 8a 85 50 63 ff ff 80 e1 01
0xb3d37: 24 01 d0 e0 08 c1 8a 85 51 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 52 63 ff ff 24 01 c0 e0 03 08 c1
0xb3d57: 8a 85 53 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 54 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 55 63 ff ff
0xb3d77: 24 01 c0 e0 06 08 c1 8a 85 56 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 02 8a 8d
0xb3d97: 57 63 ff ff 8a 85 58 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 59 63 ff ff 24 01 c0 e0 02 08 c1
0xb3db7: 8a 85 5a 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 5b 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 5c 63 ff ff
0xb3dd7: 24 01 c0 e0 05 08 c1 8a 85 5d 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 5e 63 ff ff 24 01 c0 e0 07 08
0xb3df7: c1 48 8b 85 d0 63 ff ff 88 48 03 8a 8d 5f 63 ff ff 8a 85 60 63 ff ff 80 e1 01 24 01 d0 e0 08 c1
0xb3e17: 8a 85 61 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 62 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 63 63 ff ff
0xb3e37: 24 01 c0 e0 04 08 c1 8a 85 64 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 65 63 ff ff 24 01 c0 e0 06 08
0xb3e57: c1 8a 85 66 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 04 8a 8d 67 63 ff ff 8a 85
0xb3e77: 68 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 69 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 6a 63 ff ff
0xb3e97: 24 01 c0 e0 03 08 c1 8a 85 6b 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 6c 63 ff ff 24 01 c0 e0 05 08
0xb3eb7: c1 8a 85 6d 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 6e 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63
0xb3ed7: ff ff 88 48 05 8a 8d 6f 63 ff ff 8a 85 70 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 71 63 ff ff
0xb3ef7: 24 01 c0 e0 02 08 c1 8a 85 72 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 73 63 ff ff 24 01 c0 e0 04 08
0xb3f17: c1 8a 85 74 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 75 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 76 63 ff
0xb3f37: ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 06 8a 8d 77 63 ff ff 8a 85 78 63 ff ff 80 e1
0xb3f57: 01 24 01 d0 e0 08 c1 8a 85 79 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 7a 63 ff ff 24 01 c0 e0 03 08
0xb3f77: c1 8a 85 7b 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 7c 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 7d 63 ff
0xb3f97: ff 24 01 c0 e0 06 08 c1 8a 85 7e 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 07 8a
0xb3fb7: 8d 7f 63 ff ff 8a 85 80 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 81 63 ff ff 24 01 c0 e0 02 08
0xb3fd7: c1 8a 85 82 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 83 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 84 63 ff
0xb3ff7: ff 24 01 c0 e0 05 08 c1 8a 85 85 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 86 63 ff ff 24 01 c0 e0 07
0xb4017: 08 c1 48 8b 85 d0 63 ff ff 88 48 08 8a 8d 87 63 ff ff 8a 85 88 63 ff ff 80 e1 01 24 01 d0 e0 08
0xb4037: c1 8a 85 89 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 8a 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 8b 63 ff
0xb4057: ff 24 01 c0 e0 04 08 c1 8a 85 8c 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 8d 63 ff ff 24 01 c0 e0 06
0xb4077: 08 c1 8a 85 8e 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 09 8a 8d 8f 63 ff ff 8a
0xb4097: 85 90 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 91 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 92 63 ff
0xb40b7: ff 24 01 c0 e0 03 08 c1 8a 85 93 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 94 63 ff ff 24 01 c0 e0 05
0xb40d7: 08 c1 8a 85 95 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 96 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0
0xb40f7: 63 ff ff 88 48 0a 8a 8d 97 63 ff ff 8a 85 98 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 99 63 ff
0xb4117: ff 24 01 c0 e0 02 08 c1 8a 85 9a 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 9b 63 ff ff 24 01 c0 e0 04
0xb4137: 08 c1 8a 85 9c 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 9d 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 9e 63
0xb4157: ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 0b 8a 8d 9f 63 ff ff 8a 85 a0 63 ff ff 80
0xb4177: e1 01 24 01 d0 e0 08 c1 8a 85 a1 63 ff ff 24 01 c0 e0 02 08 c1 8a 85 a2 63 ff ff 24 01 c0 e0 03
0xb4197: 08 c1 8a 85 a3 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 a4 63 ff ff 24 01 c0 e0 05 08 c1 8a 85 a5 63
0xb41b7: ff ff 24 01 c0 e0 06 08 c1 8a 85 a6 63 ff ff 24 01 c0 e0 07 08 c1 48 8b 85 d0 63 ff ff 88 48 0c
0xb41d7: 8a 8d a7 63 ff ff 8a 85 a8 63 ff ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 a9 63 ff ff 24 01 c0 e0 02
0xb41f7: 08 c1 8a 85 aa 63 ff ff 24 01 c0 e0 03 08 c1 8a 85 ab 63 ff ff 24 01 c0 e0 04 08 c1 8a 85 ac 63
0xb4217: ff ff 24 01 c0 e0 05 08 c1 8a 85 ad 63 ff ff 24 01 c0 e0 06 08 c1 8a 85 ae 63 ff ff 24 01 c0 e0
0xb4237: 07 08 c1 48 8b 85 d0 63 ff ff 88 48 0d 8a 8d af 63 ff ff 8a 85 b0 63 ff ff 41 80 e6 01 24 01 d0
0xb4257: e0 41 08 c6 8a 85 b1 63 ff ff 24 01 c0 e0 02 41 08 c6 8a 85 b2 63 ff ff 24 01 c0 e0 03 41 08 c6
0xb4277: 8a 85 b3 63 ff ff 80 e1 01 c0 e1 04 41 08 ce 48 8b 8d d0 63 ff ff 41 80 e5 01 41 c0 e5 05 45 08
0xb4297: ee 41 80 e4 01 41 c0 e4 06 45 08 e6 41 80 e7 01 41 c0 e7 07 45 08 fe 44 88 71 0e 80 e2 01 80 e3
0xb42b7: 01 d0 e3 08 da 41 80 e3 01 41 c0 e3 02 44 08 da 41 80 e2 01 41 c0 e2 03 44 08 d2 41 80 e1 01 41
0xb42d7: c0 e1 04 44 08 ca 41 80 e0 01 41 c0 e0 05 44 08 c2 40 80 e7 01 40 c0 e7 06 40 08 fa 40 80 e6 01
0xb42f7: 40 c0 e6 07 40 08 f2 88 51 0f 24 01 0f b6 c0 48 8d 65 d8 5b 41 5c 41 5d 41 5e 41 5f 5d c3

== F1  start 0xb4330  length 80 bytes ==
0xb4330: 48 c7 c1 99 3a 00 00 48 c7 c0 27 54 00 00 48 c7 c2 67 09 00 00 66 f7 f1 66 f7 f1 66 f7 f1 66 f7
0xb4350: f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66
0xb4370: f7 f1 66 f7 f1 48 01 14 24 c3 66 0f 1f 44 00 00

== F2  start 0xb4390  length 40 bytes ==
0xb4390: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0xb43b0: 24 f8 48 8b 44 24 f8 c3

== F3  start 0xb43d0  length 596 bytes ==
0xb43d0: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 4e ff ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0xb43f0: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 4c 8d 14 33 47 8a 94 0a 00 01 00 00 4d 8d 14 3b 47 8a
0xb4410: 94 0a 00 01 00 00 4d 8d 14 33 47 8a 94 02 00 01 00 00
0xb4422: [byte 90 repeated 512 times]
0xb4622: 5b c3

== F4  start 0xb4640  length 694 bytes ==
0xb4640: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 d0 fc ff ff
0xb4660: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 4d 01 da 47
0xb4680: 8a 94 02 00 01 00 00 4d 8d 14 3f 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 37 49 01 da 47 8a 94
0xb46a0: 02 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 49 01 da 47 8a 94 02 00
0xb46c0: 01 00 00 4d 8d 14 3e 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 4d 01 da 47 8a 94 02 00 01 00
0xb46e0: 00 4d 8d 14 36 49 01 da 47 8a 94 0a 00 01 00 00
0xb46f0: [byte 90 repeated 512 times]
0xb48f0: 5b 41 5e 41 5f c3

== F5  start 0xb4910  length 896 bytes ==
0xb4910: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb4930: 8b 7c 24 38 4c 8b 74 24 30 e8 f2 f9 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb4950: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0xb4970: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47
0xb4990: 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d
0xb49b0: 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00
0xb49d0: 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a
0xb49f0: 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d
0xb4a10: 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c
0xb4a30: 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00
0xb4a50: 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 0a
0xb4a70: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0xb4a86: [byte 90 repeated 512 times]
0xb4c86: 5b 41 5c 41 5d 41 5e 41 5f c3

== F6  start 0xb4ca0  length 606 bytes ==
0xb4ca0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 70 f6 ff ff
0xb4cc0: 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00
0xb4ce0: 45 8a 94 3b 00 01 00 00 45 8a 94 37 00 01 00 00 45 8a 94 3e 00 01 00 00
0xb4cf8: [byte 90 repeated 512 times]
0xb4ef8: 5b 41 5e 41 5f c3

== F7  start 0xb4f10  length 572 bytes ==
0xb4f10: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 0e f4 ff ff 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01
0xb4f30: 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00 45 8a 94 3b 00 01 00 00
0xb4f4a: [byte 90 repeated 512 times]
0xb514a: 5b c3

== F8  start 0xb5160  length 694 bytes ==
0xb5160: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 b0 f1 ff ff
0xb5180: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 49 01 da 47
0xb51a0: 8a 94 02 00 01 00 00 4d 8d 14 3f 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94
0xb51c0: 02 00 01 00 00 4d 8d 14 37 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 4d 01 da 47 8a 94 02 00
0xb51e0: 01 00 00 4d 8d 14 3e 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 49 01 da 47 8a 94 02 00 01 00
0xb5200: 00 4d 8d 14 36 4d 01 da 47 8a 94 0a 00 01 00 00
0xb5210: [byte 90 repeated 512 times]
0xb5410: 5b 41 5e 41 5f c3

== F9  start 0xb5430  length 642 bytes ==
0xb5430: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb5450: 8b 7c 24 38 4c 8b 74 24 30 e8 d2 ee ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb5470: b6 1b 4d 0f b6 36 4d 8d 54 3d 00 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 47 8a 94 0a 00 01 00 00
0xb5490: 4d 8d 14 3c 47 8a 94 0a 00 01 00 00 4d 8d 14 34 47 8a 94 02 00 01 00 00
0xb54a8: [byte 90 repeated 512 times]
0xb56a8: 5b 41 5c 41 5d 41 5e 41 5f c3

== F10  start 0xb56d0  length 896 bytes ==
0xb56d0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb56f0: 8b 7c 24 38 4c 8b 74 24 30 e8 32 ec ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb5710: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00
0xb5730: 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47
0xb5750: 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d
0xb5770: 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0xb5790: 4d 8d 54 35 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a
0xb57b0: 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d
0xb57d0: 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c
0xb57f0: 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0xb5810: 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 0a
0xb5830: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00
0xb5846: [byte 90 repeated 512 times]
0xb5a46: 5b 41 5c 41 5d 41 5e 41 5f c3

== F11  start 0xb5a60  length 642 bytes ==
0xb5a60: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb5a80: 8b 7c 24 38 4c 8b 74 24 30 e8 a2 e8 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb5aa0: b6 1b 4d 0f b6 36 4d 8d 54 3d 00 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 47 8a 94 02 00 01 00 00
0xb5ac0: 4d 8d 14 3c 47 8a 94 02 00 01 00 00 4d 8d 14 34 47 8a 94 0a 00 01 00 00
0xb5ad8: [byte 90 repeated 512 times]
0xb5cd8: 5b 41 5c 41 5d 41 5e 41 5f c3

== F12  start 0xb5d00  length 596 bytes ==
0xb5d00: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 1e e6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0xb5d20: b6 09 4c 8d 14 3b 47 8a 94 0a 00 01 00 00 4c 8d 14 33 47 8a 94 02 00 01 00 00 4d 8d 14 3b 47 8a
0xb5d40: 94 02 00 01 00 00 4d 8d 14 33 47 8a 94 0a 00 01 00 00
0xb5d52: [byte 90 repeated 512 times]
0xb5f52: 5b c3

== F13  start 0xb5f70  length 736 bytes ==
0xb5f70: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb5f90: 8b 7c 24 38 4c 8b 74 24 30 e8 92 e3 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb5fb0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d
0xb5fd0: 54 35 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0xb5ff0: 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 fa 47 8a 94 1a 00 01 00 00
0xb6010: 4f 8d 14 04 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 47
0xb6030: 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 f2 47 8a 94 0a 00 01 00 00
0xb6046: [byte 90 repeated 512 times]
0xb6246: 5b 41 5c 41 5d 41 5e 41 5f c3

== F14  start 0xb6260  length 576 bytes ==
0xb6260: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 be e0 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0xb6280: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 47 8a 94 0b 00 01 00 00 45 8a 94 33 00 01 00 00
0xb629e: [byte 90 repeated 512 times]
0xb649e: 5b c3

== F15  start 0xb64b0  length 730 bytes ==
0xb64b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb64d0: 8b 7c 24 38 4c 8b 74 24 30 e8 52 de ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb64f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 0d 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d
0xb6510: 54 3d 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d
0xb6530: 54 35 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4f 8d 14 0c 47 8a 94 32 00 01 00 00 4f 8d 14 0c 47 8a
0xb6550: 94 1a 00 01 00 00 4d 8d 14 3c 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 47 8a 94 32
0xb6570: 00 01 00 00 4d 8d 14 34 47 8a 94 1a 00 01 00 00
0xb6580: [byte 90 repeated 512 times]
0xb6780: 5b 41 5c 41 5d 41 5e 41 5f c3

== F16  start 0xb67a0  length 724 bytes ==
0xb67a0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb67c0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 db ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb67e0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00
0xb6800: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47
0xb6820: 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 04 45 8a
0xb6840: 94 1a 00 01 00 00 4f 8d 14 0c 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d
0xb6860: 14 34 47 8a 94 3a 00 01 00 00
0xb686a: [byte 90 repeated 512 times]
0xb6a6a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F17  start 0xb6a90  length 724 bytes ==
0xb6a90: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb6ab0: 8b 7c 24 38 4c 8b 74 24 30 e8 72 d8 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb6ad0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00
0xb6af0: 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47
0xb6b10: 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 04 47 8a
0xb6b30: 94 1a 00 01 00 00 4f 8d 14 0c 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d
0xb6b50: 14 34 47 8a 94 3a 00 01 00 00
0xb6b5a: [byte 90 repeated 512 times]
0xb6d5a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F18  start 0xb6d80  length 730 bytes ==
0xb6d80: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb6da0: 8b 7c 24 38 4c 8b 74 24 30 e8 82 d5 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb6dc0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 05 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d
0xb6de0: 54 3d 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d
0xb6e00: 54 35 00 4d 01 da 47 8a 94 0a 00 01 00 00 4f 8d 14 04 47 8a 94 3a 00 01 00 00 4f 8d 14 04 47 8a
0xb6e20: 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 3a 00 01 00 00 4d 8d 14 3c 47 8a 94 1a 00 01 00 00 4d 8d
0xb6e40: 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0xb6e50: [byte 90 repeated 512 times]
0xb7050: 5b 41 5c 41 5d 41 5e 41 5f c3

== F19  start 0xb7070  length 736 bytes ==
0xb7070: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb7090: 8b 7c 24 38 4c 8b 74 24 30 e8 92 d2 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb70b0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d
0xb70d0: 54 35 00 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d
0xb70f0: 54 35 00 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 f2 45 8a 94 1a 00 01 00 00
0xb7110: 4f 8d 14 0c 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47
0xb7130: 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 fa 45 8a 94 1a 00 01 00 00
0xb7146: [byte 90 repeated 512 times]
0xb7346: 5b 41 5c 41 5d 41 5e 41 5f c3

== F20  start 0xb7360  length 736 bytes ==
0xb7360: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb7380: 8b 7c 24 38 4c 8b 74 24 30 e8 a2 cf ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb73a0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d
0xb73c0: 54 35 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0xb73e0: 00 4d 8d 54 35 00 49 01 da 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 fa 47 8a 94 1a 00 01 00 00
0xb7400: 4f 8d 14 04 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47
0xb7420: 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 0a 00 01 00 00
0xb7436: [byte 90 repeated 512 times]
0xb7636: 5b 41 5c 41 5d 41 5e 41 5f c3

== F21  start 0xb7650  length 730 bytes ==
0xb7650: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb7670: 8b 7c 24 38 4c 8b 74 24 30 e8 b2 cc ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb7690: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 0d 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d
0xb76b0: 54 3d 00 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d
0xb76d0: 54 35 00 4d 01 da 47 8a 94 02 00 01 00 00 4f 8d 14 0c 47 8a 94 32 00 01 00 00 4f 8d 14 0c 47 8a
0xb76f0: 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47 8a 94 1a 00 01 00 00 4d 8d
0xb7710: 14 34 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0xb7720: [byte 90 repeated 512 times]
0xb7920: 5b 41 5c 41 5d 41 5e 41 5f c3

== F22  start 0xb7940  length 798 bytes ==
0xb7940: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb7960: 8b 7c 24 38 4c 8b 74 24 30 e8 c2 c9 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb7980: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0xb79a0: 00 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00
0xb79c0: 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 02 00 01 00
0xb79e0: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 02 00
0xb7a00: 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 0a
0xb7a20: 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94
0xb7a40: 0a 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 0a 00 01 00 00
0xb7a54: [byte 90 repeated 512 times]
0xb7c54: 5b 41 5c 41 5d 41 5e 41 5f c3

== F23  start 0xb7c70  length 773 bytes ==
0xb7c70: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb7c90: 8b 7c 24 38 4c 8b 74 24 30 e8 92 c6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb7cb0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4d 8d 54 3d 00
0xb7cd0: 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d
0xb7cf0: 54 35 00 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00
0xb7d10: 00 4f 8d 14 04 4d 01 fa 47 8a 94 1a 00 01 00 00 4f 8d 14 0c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d
0xb7d30: 8d 14 3c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14
0xb7d50: 34 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 02 00 01 00 00
0xb7d6b: [byte 90 repeated 512 times]
0xb7f6b: 5b 41 5c 41 5d 41 5e 41 5f c3

== F24  start 0xb7f90  length 773 bytes ==
0xb7f90: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb7fb0: 8b 7c 24 38 4c 8b 74 24 30 e8 72 c3 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb7fd0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 05 00 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d
0xb7ff0: 54 3d 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 54 3d 00 47 8a 94 02 00 01 00 00 4d 8d 54 35 00
0xb8010: 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00
0xb8030: 00 4f 8d 14 0c 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 0a 00 01 00 00 4d
0xb8050: 8d 14 3c 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14
0xb8070: 34 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 02 00 01 00 00
0xb808b: [byte 90 repeated 512 times]
0xb828b: 5b 41 5c 41 5d 41 5e 41 5f c3

== F25  start 0xb82b0  length 712 bytes ==
0xb82b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb82d0: 8b 7c 24 38 4c 8b 74 24 30 e8 52 c0 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb82f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 05 00 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00
0xb8310: 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da
0xb8330: 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 f2 45 8a 94 1a 00 01 00 00 4f 8d 14 0c 4d 01 f2 47 8a
0xb8350: 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47 8a 94 0a 00 01 00 00
0xb836e: [byte 90 repeated 512 times]
0xb856e: 5b 41 5c 41 5d 41 5e 41 5f c3

== F26  start 0xb8590  length 718 bytes ==
0xb8590: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb85b0: 8b 7c 24 38 4c 8b 74 24 30 e8 72 bd ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb85d0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 0d 00 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d
0xb85f0: 54 3d 00 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00
0xb8610: 4d 01 fa 47 8a 94 02 00 01 00 00 4f 8d 14 04 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 45 8a
0xb8630: 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 0a
0xb8650: 00 01 00 00
0xb8654: [byte 90 repeated 512 times]
0xb8854: 5b 41 5c 41 5d 41 5e 41 5f c3

== F27  start 0xb8870  length 718 bytes ==
0xb8870: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb8890: 8b 7c 24 38 4c 8b 74 24 30 e8 92 ba ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb88b0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 0d 00 45 8a 94 1a 00 01 00 00 4d 8d 54 3d 00
0xb88d0: 4d 01 fa 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00
0xb88f0: 4d 01 da 47 8a 94 02 00 01 00 00 4f 8d 14 0c 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 1a 00
0xb8910: 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 02
0xb8930: 00 01 00 00
0xb8934: [byte 90 repeated 512 times]
0xb8b34: 5b 41 5c 41 5d 41 5e 41 5f c3

== F28  start 0xb8b50  length 734 bytes ==
0xb8b50: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb8b70: 8b 7c 24 38 4c 8b 74 24 30 e8 b2 b7 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb8b90: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00
0xb8bb0: 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 35 00
0xb8bd0: 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 f2 47 8a 94 1a
0xb8bf0: 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 49 01 da 4d 01 f2 47 8a 94
0xb8c10: 0a 00 01 00 00 4d 8d 14 34 4d 01 f2 47 8a 94 02 00 01 00 00
0xb8c24: [byte 90 repeated 512 times]
0xb8e24: 5b 41 5c 41 5d 41 5e 41 5f c3

== F29  start 0xb8e40  length 731 bytes ==
0xb8e40: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb8e60: 8b 7c 24 38 4c 8b 74 24 30 e8 c2 b4 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb8e80: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00
0xb8ea0: 47 8a 94 3a 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00
0xb8ec0: 45 8a 94 1a 00 01 00 00 4d 8d 54 35 00 47 8a 94 0a 00 01 00 00 4f 8d 14 04 4d 01 fa 47 8a 94 1a
0xb8ee0: 00 01 00 00 4d 8d 14 3c 4d 01 f2 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 0a 00 01
0xb8f00: 00 00 4d 8d 14 34 4d 01 da 47 8a 94 02 00 01 00 00
0xb8f11: [byte 90 repeated 512 times]
0xb9111: 5b 41 5c 41 5d 41 5e 41 5f c3

== F30  start 0xb9130  length 734 bytes ==
0xb9130: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb9150: 8b 7c 24 38 4c 8b 74 24 30 e8 d2 b1 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb9170: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4f 8d 54 05 00 4d 01 f2 47 8a 94 1a 00 01 00 00 4f 8d
0xb9190: 54 0d 00 47 8a 94 3a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00
0xb91b0: 47 8a 94 3a 00 01 00 00 4d 8d 54 35 00 47 8a 94 1a 00 01 00 00 4f 8d 14 04 4d 01 f2 45 8a 94 1a
0xb91d0: 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94
0xb91f0: 0a 00 01 00 00 4d 8d 14 34 4d 01 f2 45 8a 94 1a 00 01 00 00
0xb9204: [byte 90 repeated 512 times]
0xb9404: 5b 41 5c 41 5d 41 5e 41 5f c3

== F31  start 0xb9420  length 734 bytes ==
0xb9420: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0xb9440: 8b 7c 24 38 4c 8b 74 24 30 e8 e2 ae ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0xb9460: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 1d 00 47 8a 94 3a 00 01 00 00 4f 8d 54 0d 00
0xb9480: 4d 01 f2 47 8a 94 1a 00 01 00 00 4d 8d 54 3d 00 47 8a 94 3a 00 01 00 00 4d 8d 54 3d 00 47 8a 94
0xb94a0: 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 02 00 01 00 00 4f 8d 14 04 4d 01 f2 47 8a 94 1a
0xb94c0: 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 1a 00 01
0xb94e0: 00 00 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0xb94f4: [byte 90 repeated 512 times]
0xb96f4: 5b 41 5c 41 5d 41 5e 41 5f c3

== F32  start 0xb9710  length 614 bytes ==
0xb9710: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 00 ac ff ff
0xb9730: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 8d 14 3f 47 8a 94 02 00 01 00 00 4d 8d 14 37
0xb9750: 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 47 8a 94 0a 00 01 00 00 4d 8d 14 36 47 8a 94 02 00 01 00 00
0xb9770: [byte 90 repeated 512 times]
0xb9970: 5b 41 5e 41 5f c3
```

### source.txt

```
Language: C

   1  typedef unsigned char v0;
   2  #define v1(v2) ((v2) ? 0 : 1)
   3  #define v3(v2, v4) (((v2) >> (v4)) & 0x1)
   4  #define v5(v2) (((v2) << 1) ^ ((((v2) >> 7) & 1) * 0x1b))
   5  inline uint8_t v6(uint8_t v7, bool v8, uint8_t v9, bool v10)
   6  {
   7      bool v11 = v1(v8 & v10);
   8      bool v12 = v1(v3(v7, 1) & v3(v9, 1)) ^ v11;
   9      bool v13 = v1(v3(v7, 0) & v3(v9, 0)) ^ v11;
  10      return v13 | (v12 << 1);
  11  }
  12  
  13  inline uint8_t v14(uint8_t v7)
  14  {
  15      return ((v7 & 2) >> 1) | ((v7 & 1) << 1);
  16  }
  17  
  18  inline uint8_t v15(uint8_t v7, bool v8, uint8_t v9, bool v10)
  19  {
  20      bool v16 = v1(v3(v7, 0) & v3(v9, 0));
  21      bool v12 = v1(v8 & v10) ^ v16;
  22      bool v13 = v1(v3(v7, 1) & v3(v9, 1)) ^ v16;
  23      return v13 | (v12 << 1);
  24  }
  25  
  26  inline uint8_t v17(uint8_t v7, uint8_t v18, bool v19, bool v20, bool v21, uint8_t v9, uint8_t v22, bool v23, bool v24, bool v25)
  27  {
  28      uint8_t v26 = v6(v7 >> 2, v20, v9 >> 2, v24);
  29      uint8_t v27 = v6(v7 & 3, v19, v9 & 3, v23);
  30      uint8_t v12 = v15(v18, v21, v22, v25);
  31      uint8_t v28 = v12 ^ v27;
  32      uint8_t v29 = v12 ^ v26;
  33      return (v28 & 3) | ((v29 & 3) << 2);
  34  }
  35  
  36  inline uint8_t v30(uint8_t v31)
  37  {
  38      uint8_t v32, v33;
  39      bool v34, v35, v36;
  40  
  41      v32 = v31 >> 2;
  42      v33 = v31 & 0x3;
  43      v34 = v3(v32, 1) ^ v3(v32, 0);
  44      v35 = v3(v33, 1) ^ v3(v33, 0);
  45  
  46      uint8_t v37 = 0;
  47  
  48      v37 |= v1(v34 | v35) ^ v1(v3(v32, 0) & v3(v33, 0));
  49      v37 |= (v1(v3(v32, 1) | v3(v33, 1)) ^ v1(v34 & v35)) << 1;
  50  
  51      uint8_t v38 = v14(v37);
  52  
  53      v36 = v3(v38, 1) ^ v3(v38, 0);
  54  
  55      uint8_t v12 = v6(v38, v36, v33, v35);
  56      uint8_t v13 = v6(v38, v36, v32, v34);
  57  
  58      return (v13 & 3) | ((v12 & 3) << 2);
  59  }
  60  
  61  #define v39(v40) \
  62      bool v41, v42, v43, v44, v45, v46, v47, v48, v49; \
  63      bool v50, v51, v52, v53, v54, v55, v56, v57, v58; \
  64      uint8_t v9 = 0; \
  65      v41 = v3(v40, 7) ^ v3(v40, 5); \
  66      v42 = v3(v40, 7) ^ v3(v40, 4); \
  67      v43 = v3(v40, 6) ^ v3(v40, 0); \
  68      v44 = v3(v40, 5) ^ v43; \
  69      v45 = v3(v40, 4) ^ v44; \
  70      v46 = v3(v40, 3) ^ v3(v40, 0); \
  71      v47 = v3(v40, 2) ^ v41; \
  72      v48 = v3(v40, 1) ^ v43; \
  73      v49 = v3(v40, 3) ^ v48; \
  74      v9 |= (v47 ^ v48) << 7; \
  75      v9 |= v45 << 6; \
  76      v9 |= (v3(v40, 1) ^ v44) << 5; \
  77      v9 |= (v41 ^ v43) << 4; \
  78      v9 |= (v3(v40, 1) ^ v42 ^ v46) << 3; \
  79      v9 |= v3(v40, 0) << 2; \
  80      v9 |= v44 << 1; \
  81      v9 |= v3(v40, 2) ^ v49; \
  82      uint8_t v59; \
  83      { \
  84          uint8_t v32, v33, v34, v35, v37 = 0, v36; \
  85          bool v60, v61, v21, v62, v63, v25, v64, v65, v66, v67, v68, v69; \
  86          v32 = v9 >> 4; \
  87          v33 = v9 & 0xF; \
  88          v34 = (v32 >> 2) ^ (v32 & 0x3); \
  89          v35 = (v33 >> 2) ^ (v33 & 0x3); \
  90          v60 = v3(v32, 1) ^ v3(v32, 0); \
  91          v61 = v3(v32, 3) ^ v3(v32, 2); \
  92          v21 = v3(v34, 1) ^ v3(v34, 0); \
  93          v62 = v3(v33, 1) ^ v3(v33, 0); \
  94          v63 = v3(v33, 3) ^ v3(v33, 2); \
  95          v25 = v3(v35, 1) ^ v3(v35, 0); \
  96          v64 = v1(v61 & v63); \
  97          v65 = v1(v3(v34, 0) & v3(v35, 0)); \
  98          v66 = v1(v21 & v25); \
  99          v37 |= v1(v3(v32, 0) | v3(v33, 0)) ^ v1(v60 & v62) ^ v1(v3(v34, 1) & v3(v35, 1)) ^ v65; \
 100          v37 |= (v1(v60 | v62) ^ v1(v3(v32, 1) & v3(v33, 1)) ^ v65 ^ v66) << 1; \
 101          v37 |= (v1(v3(v34, 1) | v3(v35, 1)) ^ v1(v3(v32, 2) & v3(v33, 2)) ^ v64 ^ v65) << 2; \
 102          v37 |= (v1(v3(v34, 0) | v3(v35, 0)) ^ v1(v3(v32, 3) & v3(v33, 3)) ^ v64 ^ v66) << 3; \
 103          uint8_t v38 = v30(v37); \
 104          v36 = (v38 >> 2) ^ (v38 & 0x3); \
 105          v67 = v3(v38, 1) ^ v3(v38, 0); \
 106          v68 = v3(v38, 3) ^ v3(v38, 2); \
 107          v69 = v3(v36, 1) ^ v3(v36, 0); \
 108          uint8_t v12 = v17(v38, v36, v67, v68, v69, v33, v35, v62, v63, v25); \
 109          uint8_t v13 = v17(v38, v36, v67, v68, v69, v32, v34, v60, v61, v21); \
 110          v59 = (v13 & 0xF) | ((v12 & 0xF) << 4); \
 111      } \
 112      v50 = v3(v59, 7) ^ v3(v59, 3); \
 113      v51 = v3(v59, 6) ^ v3(v59, 4); \
 114      v52 = v3(v59, 6) ^ v3(v59, 0); \
 115      v53 = v3(v59, 5) ^ v3(v59, 3); \
 116      v54 = v3(v59, 5) ^ v50; \
 117      v55 = v3(v59, 5) ^ v3(v59, 1); \
 118      v56 = v3(v59, 4) ^ v55; \
 119      v57 = v3(v59, 2) ^ v53; \
 120      v58 = v3(v59, 1) ^ v51; \
 121      uint8_t v70 = 0; \
 122      v70 |= v53 << 7; \
 123      v70 |= v1(v50) << 6; \
 124      v70 |= v1(v52) << 5; \
 125      v70 |= v54 << 4; \
 126      v70 |= (v51 ^ v54) << 3; \
 127      v70 |= (v52 ^ v57) << 2; \
 128      v70 |= v1(v56) << 1; \
 129      v70 |= v1(v58);
 130  
 131  #define v71(v40, v72) \
 132       \
 133      v0 v73 = v72(v40[0]); \
 134      v0 v74 = v72(v40[5]); \
 135      v0 v75 = v72(v40[10]); \
 136      v0 v76 = v72(v40[15]); \
 137      v0 v77 = v72(v40[4]); \
 138      v0 v78 = v72(v40[9]); \
 139      v0 v79 = v72(v40[14]); \
 140      v0 v80 = v72(v40[3]); \
 141      v0 v81 = v72(v40[8]); \
 142      v0 v82 = v72(v40[13]); \
 143      v0 v83 = v72(v40[2]); \
 144      v0 v84 = v72(v40[7]); \
 145      v0 v85 = v72(v40[12]); \
 146      v0 v86 = v72(v40[1]); \
 147      v0 v87 = v72(v40[6]); \
 148      v0 v88 = v72(v40[11]);
 149  
 150  #define v89(v90, v91) \
 151       \
 152      v0 v92 = v73 ^ v74 ^ v75 ^ v76; \
 153      v91[0] = v92 ^ v5(v73 ^ v74) ^ v73 ^ v90[0]; \
 154      v91[1] = v92 ^ v5(v74 ^ v75) ^ v74 ^ v90[1]; \
 155      v91[2] = v92 ^ v5(v75 ^ v76) ^ v75 ^ v90[2]; \
 156      v91[3] = v92 ^ v5(v76 ^ v73) ^ v76 ^ v90[3]; \
 157      v0 v93 = v77 ^ v78 ^ v79 ^ v80; \
 158      v91[4] = v93 ^ v5(v77 ^ v78) ^ v77 ^ v90[4]; \
 159      v91[5] = v93 ^ v5(v78 ^ v79) ^ v78 ^ v90[5]; \
 160      v91[6] = v93 ^ v5(v79 ^ v80) ^ v79 ^ v90[6]; \
 161      v91[7] = v93 ^ v5(v80 ^ v77) ^ v80 ^ v90[7]; \
 162      v0 v94 = v81 ^ v82 ^ v83 ^ v84; \
 163      v91[8] = v94 ^ v5(v81 ^ v82) ^ v81 ^ v90[8]; \
 164      v91[9] = v94 ^ v5(v82 ^ v83) ^ v82 ^ v90[9]; \
 165      v91[10] = v94 ^ v5(v83 ^ v84) ^ v83 ^ v90[10]; \
 166      v91[11] = v94 ^ v5(v84 ^ v81) ^ v84 ^ v90[11]; \
 167      v0 v95 = v85 ^ v86 ^ v87 ^ v88; \
 168      v91[12] = v95 ^ v5(v85 ^ v86) ^ v85 ^ v90[12]; \
 169      v91[13] = v95 ^ v5(v86 ^ v87) ^ v86 ^ v90[13]; \
 170      v91[14] = v95 ^ v5(v87 ^ v88) ^ v87 ^ v90[14]; \
 171      v91[15] = v95 ^ v5(v88 ^ v85) ^ v88 ^ v90[15]; \
 172      return v91[0];
 173  
 174  inline __attribute__((always_inline)) v0 v72(v0 v40)
 175  {
 176      v39(v40);
 177      return v70;
 178  }
 179  
 180  bool F0(v0* v40, v0* v90, v0* v91, v0* v97) {
 181  
 182      v97[0] = v40[0];
 183  
 184      v71(v40, v72);
 185      v89(v90, v91);
 186  }
```

