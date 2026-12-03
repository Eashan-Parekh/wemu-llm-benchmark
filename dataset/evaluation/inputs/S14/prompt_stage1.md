You are analyzing one low-level program function. Sample ID: S14.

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
  "sample_id": "S14",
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

### disassembly.txt

```
== F0  start 0x1000  length 733973 bytes ==
0x1000: push rbp
0x1001: mov rbp, rsp
0x1004: push r15
0x1006: push r14
0x1008: push r13
0x100a: push r12
0x100c: push rbx
0x100d: sub rsp, 0x21068
0x1014: mov qword ptr [rbp - 0x9c40], rdi
0x101b: mov qword ptr [rbp - 0x9c38], rsi
0x1022: mov qword ptr [rbp - 0x9c30], rdx
0x1029: mov qword ptr [rbp - 0x9c28], rcx
0x1030: call import:rand
0x1035: mov dword ptr [rbp - 0x9c1c], eax
0x103b: xor eax, eax
0x103d: mov dword ptr [rbp - 0x9c20], eax
0x1043: mov ecx, dword ptr [rbp - 0x9c20]
0x1049: movsxd rax, ecx
0x104c: mov dword ptr [rbp + rax*4 - 0x9c18], ecx
0x1053: add ecx, 1
0x1056: xor eax, eax
0x1058: cmp ecx, 0x26fc
0x105e: mov dword ptr [rbp - 0x9c20], ecx
0x1064: mov dword ptr [rbp - 0x9c44], eax
0x106a: jne 0x1043
0x1070: mov edx, dword ptr [rbp - 0x9c44]
0x1076: mov dword ptr [rbp - 0x9c4c], edx
0x107c: mov eax, dword ptr [rbp - 0x9c1c]
0x1082: mov dword ptr [rbp - 0x9c48], eax
0x1088: mov ecx, 0x26fc
0x108d: sub ecx, edx
0x108f: xor edx, edx
0x1091: div ecx
0x1093: mov eax, dword ptr [rbp - 0x9c4c]
0x1099: mov esi, edx
0x109b: mov edx, dword ptr [rbp - 0x9c48]
0x10a1: mov ecx, eax
0x10a3: add ecx, esi
0x10a5: imul edx, edx, 0x19660d
0x10ab: add edx, 0x3c6ef35f
0x10b1: mov dword ptr [rbp - 0x9c1c], edx
0x10b7: movsxd rdx, eax
0x10ba: mov esi, dword ptr [rbp + rdx*4 - 0x9c18]
0x10c1: movsxd rdx, ecx
0x10c4: mov edx, dword ptr [rbp + rdx*4 - 0x9c18]
0x10cb: movsxd rcx, ecx
0x10ce: mov dword ptr [rbp + rcx*4 - 0x9c18], esi
0x10d5: movsxd rcx, eax
0x10d8: mov dword ptr [rbp + rcx*4 - 0x9c18], edx
0x10df: add eax, 1
0x10e2: cmp eax, 0x26fb
0x10e7: mov dword ptr [rbp - 0x9c44], eax
0x10ed: jne 0x1070
0x10f3: mov rax, qword ptr [rbp - 0x9c40]
0x10fa: mov r14, rsp
0x10fd: add r14, -0x443ac0
0x1104: mov qword ptr [rbp - 0xa970], r14
0x110b: mov rsp, r14
0x110e: mov cl, byte ptr [rax + 0xa]
0x1111: shr cl, 6
0x1114: and cl, 1
0x1117: mov byte ptr [rbp - 0x21089], cl
0x111d: mov edx, dword ptr [rbp - 0x9958]
0x1123: add rdx, 1
0x1127: imul r13, rdx, 0x1c0
0x112e: mov qword ptr [rbp - 0x21088], r13
0x1135: mov rdi, r14
0x1138: add rdi, r13
0x113b: mov qword ptr [rbp - 0x21078], rdi
0x1142: mov edx, dword ptr [rbp - 0x9954]
0x1148: add rdx, 1
0x114c: imul r8, rdx, 0x1c0
0x1153: mov qword ptr [rbp - 0x21080], r8
0x115a: mov rsi, r14
0x115d: add rsi, r8
0x1160: mov qword ptr [rbp - 0x21070], rsi
0x1167: mov r9, r8
0x116a: sub r9, r13
0x116d: movzx ecx, cl
0x1170: mov edx, ecx
0x1172: mov rcx, rdx
0x1175: imul rcx, r9
0x1179: add rcx, r13
0x117c: mov r9, r13
0x117f: sub r9, r8
0x1182: imul rdx, r9
0x1186: add rdx, r8
0x1189: mov byte ptr [r14 + rcx], 0
0x118e: mov rcx, r14
0x1191: add rcx, rdx
0x1194: clflush byte ptr [rcx]
0x1197: mov al, byte ptr [rax + 0xa]
0x119a: and al, 1
0x119c: mov byte ptr [rbp - 0x16349], al
0x11a2: mov ecx, dword ptr [rbp - 0x9988]
0x11a8: add rcx, 1
0x11ac: imul r12, rcx, 0x1c0
0x11b3: mov qword ptr [rbp - 0x16318], r12
0x11ba: mov rbx, r14
0x11bd: add rbx, r12
0x11c0: mov qword ptr [rbp - 0x16348], rbx
0x11c7: mov ecx, dword ptr [rbp - 0x9984]
0x11cd: add rcx, 1
0x11d1: imul r15, rcx, 0x1c0
0x11d8: mov qword ptr [rbp - 0x16308], r15
0x11df: mov rcx, r14
0x11e2: add rcx, r15
0x11e5: mov qword ptr [rbp - 0x16340], rcx
0x11ec: mov r8, r15
0x11ef: sub r8, r12
0x11f2: movzx eax, al
0x11f5: mov edx, eax
0x11f7: mov rax, rdx
0x11fa: imul rax, r8
0x11fe: add rax, r12
0x1201: mov r8, r12
0x1204: sub r8, r15
0x1207: imul rdx, r8
0x120b: add rdx, r15
0x120e: mov byte ptr [r14 + rax], 0
0x1213: mov rax, r14
0x1216: add rax, rdx
0x1219: clflush byte ptr [rax]
0x121c: mov eax, dword ptr [rbp - 0x8f48]
0x1222: add rax, 1
0x1226: imul r8, rax, 0x1c0
0x122d: mov rdx, r8
0x1230: sub rdx, 0x100
0x1237: mov rax, r14
0x123a: add rax, r8
0x123d: mov qword ptr [rbp - 0x20de0], rax
0x1244: mov r8, r14
0x1247: add r8, rdx
0x124a: clflush byte ptr [rax]
0x124d: mov eax, dword ptr [rbp - 0x8f44]
0x1253: add rax, 1
0x1257: imul r9, rax, 0x1c0
0x125e: mov rdx, r9
0x1261: sub rdx, 0x100
0x1268: mov rax, r14
0x126b: add rax, r9
0x126e: mov qword ptr [rbp - 0x20dd8], rax
0x1275: mov r9, r14
0x1278: add r9, rdx
0x127b: clflush byte ptr [rax]
0x127e: mfence
0x1281: mov rdx, rbx
0x1284: call F3
0x1289: mov r8b, byte ptr [rbp - 0x21089]
0x1290: mov r11, qword ptr [rbp - 0x21080]
0x1297: mov rax, qword ptr [rbp - 0x9c40]
0x129e: mov r9, qword ptr [rbp - 0x16340]
0x12a5: mfence
0x12a8: mov al, byte ptr [rax + 0xa]
0x12ab: shr al, 1
0x12ad: and al, 1
0x12af: mov byte ptr [rbp - 0x1d489], al
0x12b5: mov ecx, dword ptr [rbp - 0x9980]
0x12bb: add rcx, 1
0x12bf: imul r10, rcx, 0x1c0
0x12c6: mov qword ptr [rbp - 0x1d458], r10
0x12cd: mov rdi, r14
0x12d0: add rdi, r10
0x12d3: mov qword ptr [rbp - 0x1d470], rdi
0x12da: mov ecx, dword ptr [rbp - 0x997c]
0x12e0: add rcx, 1
0x12e4: imul rdx, rcx, 0x1c0
0x12eb: mov qword ptr [rbp - 0x1d448], rdx
0x12f2: mov rsi, r14
0x12f5: add rsi, rdx
0x12f8: mov qword ptr [rbp - 0x1d468], rsi
0x12ff: mov rcx, rdx
0x1302: sub rcx, r10
0x1305: movzx eax, al
0x1308: mov r10d, eax
0x130b: mov rax, r10
0x130e: imul rax, rcx
0x1312: mov rcx, qword ptr [rbp - 0x1d458]
0x1319: add rax, rcx
0x131c: sub rcx, rdx
0x131f: mov rdx, qword ptr [rbp - 0x21078]
0x1326: imul r10, rcx
0x132a: mov rcx, qword ptr [rbp - 0x1d448]
0x1331: add r10, rcx
0x1334: mov rcx, qword ptr [rbp - 0x21070]
0x133b: mov byte ptr [r14 + rax], 0
0x1340: mov rax, r14
0x1343: add rax, r10
0x1346: clflush byte ptr [rax]
0x1349: mov rax, r11
0x134c: sub rax, r13
0x134f: movzx r8d, r8b
0x1353: mov r10d, r8d
0x1356: mov r8, r10
0x1359: imul r8, rax
0x135d: mov al, byte ptr [rbp - 0x16349]
0x1363: add r8, r13
0x1366: sub r13, r11
0x1369: imul r10, r13
0x136d: add r10, r11
0x1370: mov byte ptr [r14 + r8], 0
0x1375: mov r8, r14
0x1378: add r8, r10
0x137b: clflush byte ptr [r8]
0x137f: mov r10, r15
0x1382: sub r10, r12
0x1385: movzx eax, al
0x1388: mov r8d, eax
0x138b: mov rax, r8
0x138e: imul rax, r10
0x1392: add rax, r12
0x1395: mov r10, r12
0x1398: sub r10, r15
0x139b: imul r8, r10
0x139f: add r8, r15
0x13a2: mov byte ptr [r14 + rax], 0
0x13a7: mov rax, r14
0x13aa: add rax, r8
0x13ad: clflush byte ptr [rax]
0x13b0: mov eax, dword ptr [rbp - 0x8f40]
0x13b6: add rax, 1
0x13ba: imul r10, rax, 0x1c0
0x13c1: mov r8, r10
0x13c4: sub r8, 0x100
0x13cb: mov rax, r14
0x13ce: add rax, r10
0x13d1: mov qword ptr [rbp - 0x20dd0], rax
0x13d8: mov r10, r14
0x13db: add r10, r8
0x13de: clflush byte ptr [rax]
0x13e1: mov eax, dword ptr [rbp - 0x8f3c]
0x13e7: add rax, 1
0x13eb: imul rax, rax, 0x1c0
0x13f2: mov r11, rax
0x13f5: sub r11, 0x100
0x13fc: mov r8, r14
0x13ff: add r8, rax
0x1402: mov qword ptr [rbp - 0x20dc8], r8
0x1409: mov rax, r14
0x140c: add rax, r11
0x140f: clflush byte ptr [r8]
0x1413: mfence
0x1416: sub rsp, 0x10
0x141a: mov r8, rbx
0x141d: mov qword ptr [rsp], r10
0x1421: mov qword ptr [rsp + 8], rax
0x1426: call F4
0x142b: mov cl, byte ptr [rbp - 0x21089]
0x1431: mov r10, qword ptr [rbp - 0x21088]
0x1438: mov r8, qword ptr [rbp - 0x21080]
0x143f: mov rdi, qword ptr [rbp - 0x21078]
0x1446: mov rsi, qword ptr [rbp - 0x21070]
0x144d: mov rax, qword ptr [rbp - 0x9c40]
0x1454: mov r9, qword ptr [rbp - 0x16340]
0x145b: add rsp, 0x10
0x145f: mfence
0x1462: mov r11, r8
0x1465: sub r11, r10
0x1468: movzx ecx, cl
0x146b: mov edx, ecx
0x146d: mov rcx, rdx
0x1470: imul rcx, r11
0x1474: add rcx, r10
0x1477: sub r10, r8
0x147a: imul rdx, r10
0x147e: add rdx, r8
0x1481: mov byte ptr [r14 + rcx], 0
0x1486: mov rcx, r14
0x1489: add rcx, rdx
0x148c: clflush byte ptr [rcx]
0x148f: mov r8b, byte ptr [rax + 0xa]
0x1493: shr r8b, 5
0x1497: and r8b, 1
0x149b: mov byte ptr [rbp - 0x20611], r8b
0x14a2: mov eax, dword ptr [rbp - 0x9960]
0x14a8: add rax, 1
0x14ac: imul r13, rax, 0x1c0
0x14b3: mov qword ptr [rbp - 0x20610], r13
0x14ba: mov rdx, r14
0x14bd: add rdx, r13
0x14c0: mov qword ptr [rbp - 0x20600], rdx
0x14c7: mov eax, dword ptr [rbp - 0x995c]
0x14cd: add rax, 1
0x14d1: imul r11, rax, 0x1c0
0x14d8: mov qword ptr [rbp - 0x20608], r11
0x14df: mov rcx, r14
0x14e2: add rcx, r11
0x14e5: mov qword ptr [rbp - 0x205f8], rcx
0x14ec: mov rax, r11
0x14ef: sub rax, r13
0x14f2: movzx r8d, r8b
0x14f6: mov r10d, r8d
0x14f9: mov r8, r10
0x14fc: imul r8, rax
0x1500: mov al, byte ptr [rbp - 0x16349]
0x1506: add r8, r13
0x1509: sub r13, r11
0x150c: imul r10, r13
0x1510: add r10, r11
0x1513: mov byte ptr [r14 + r8], 0
0x1518: mov r8, r14
0x151b: add r8, r10
0x151e: clflush byte ptr [r8]
0x1522: mov r10, r15
0x1525: sub r10, r12
0x1528: movzx eax, al
0x152b: mov r8d, eax
0x152e: mov rax, r8
0x1531: imul rax, r10
0x1535: add rax, r12
0x1538: mov r10, r12
0x153b: sub r10, r15
0x153e: imul r8, r10
0x1542: add r8, r15
0x1545: mov byte ptr [r14 + rax], 0
0x154a: mov rax, r14
0x154d: add rax, r8
0x1550: clflush byte ptr [rax]
0x1553: mov eax, dword ptr [rbp - 0x8f60]
0x1559: add rax, 1
0x155d: imul r10, rax, 0x1c0
0x1564: mov r8, r10
0x1567: sub r8, 0x100
0x156e: mov rax, r14
0x1571: add rax, r10
0x1574: mov qword ptr [rbp - 0x20e10], rax
0x157b: mov r10, r14
0x157e: add r10, r8
0x1581: clflush byte ptr [rax]
0x1584: mov eax, dword ptr [rbp - 0x8f5c]
0x158a: add rax, 1
0x158e: imul rax, rax, 0x1c0
0x1595: mov r11, rax
0x1598: sub r11, 0x100
0x159f: mov r8, r14
0x15a2: add r8, rax
0x15a5: mov qword ptr [rbp - 0x20e08], r8
0x15ac: mov rax, r14
0x15af: add rax, r11
0x15b2: clflush byte ptr [r8]
0x15b6: mfence
0x15b9: sub rsp, 0x10
0x15bd: mov r8, rbx
0x15c0: mov qword ptr [rsp], r10
0x15c4: mov qword ptr [rsp + 8], rax
0x15c9: call F4
0x15ce: mov rax, qword ptr [rbp - 0x9c40]
0x15d5: mov cl, byte ptr [rbp - 0x20611]
0x15db: mov r10, qword ptr [rbp - 0x20610]
0x15e2: mov r9, qword ptr [rbp - 0x20608]
0x15e9: mov rdx, qword ptr [rbp - 0x20600]
0x15f0: add rsp, 0x10
0x15f4: mfence
0x15f7: mov r8b, byte ptr [rax + 0xa]
0x15fb: shr r8b, 2
0x15ff: and r8b, 1
0x1603: mov byte ptr [rbp - 0x20661], r8b
0x160a: mov eax, dword ptr [rbp - 0x9978]
0x1610: add rax, 1
0x1614: imul r11, rax, 0x1c0
0x161b: mov qword ptr [rbp - 0x20660], r11
0x1622: mov rdi, r14
0x1625: add rdi, r11
0x1628: mov qword ptr [rbp - 0x20688], rdi
0x162f: mov eax, dword ptr [rbp - 0x9974]
0x1635: add rax, 1
0x1639: imul r13, rax, 0x1c0
0x1640: mov qword ptr [rbp - 0x20650], r13
0x1647: mov rsi, r14
0x164a: add rsi, r13
0x164d: mov qword ptr [rbp - 0x20680], rsi
0x1654: mov rax, r13
0x1657: sub rax, r11
0x165a: movzx r8d, r8b
0x165e: mov r11d, r8d
0x1661: mov r8, r11
0x1664: imul r8, rax
0x1668: mov rax, qword ptr [rbp - 0x20660]
0x166f: add r8, rax
0x1672: sub rax, r13
0x1675: imul r11, rax
0x1679: mov rax, qword ptr [rbp - 0x9c40]
0x1680: add r11, r13
0x1683: mov byte ptr [r14 + r8], 0
0x1688: mov r8, r14
0x168b: add r8, r11
0x168e: clflush byte ptr [r8]
0x1692: mov r11, r9
0x1695: sub r11, r10
0x1698: movzx ecx, cl
0x169b: mov r8d, ecx
0x169e: mov rcx, r8
0x16a1: imul rcx, r11
0x16a5: add rcx, r10
0x16a8: sub r10, r9
0x16ab: imul r8, r10
0x16af: add r8, r9
0x16b2: mov byte ptr [r14 + rcx], 0
0x16b7: mov rcx, r14
0x16ba: add rcx, r8
0x16bd: clflush byte ptr [rcx]
0x16c0: mov al, byte ptr [rax + 0xa]
0x16c3: shr al, 7
0x16c6: and al, 1
0x16c8: mov byte ptr [rbp - 0x206e1], al
0x16ce: mov ecx, dword ptr [rbp - 0x9950]
0x16d4: add rcx, 1
0x16d8: imul r13, rcx, 0x1c0
0x16df: mov qword ptr [rbp - 0x206e0], r13
0x16e6: mov r8, r14
0x16e9: add r8, r13
0x16ec: mov qword ptr [rbp - 0x206d0], r8
0x16f3: mov ecx, dword ptr [rbp - 0x994c]
0x16f9: add rcx, 1
0x16fd: imul r10, rcx, 0x1c0
0x1704: mov qword ptr [rbp - 0x206d8], r10
0x170b: mov r9, r14
0x170e: add r9, r10
0x1711: mov qword ptr [rbp - 0x206c8], r9
0x1718: mov r11, r10
0x171b: sub r11, r13
0x171e: movzx eax, al
0x1721: mov ecx, eax
0x1723: mov rax, rcx
0x1726: imul rax, r11
0x172a: add rax, r13
0x172d: mov r11, r13
0x1730: sub r11, r10
0x1733: imul rcx, r11
0x1737: add rcx, r10
0x173a: mov byte ptr [r14 + rax], 0
0x173f: mov rax, r14
0x1742: add rax, rcx
0x1745: clflush byte ptr [rax]
0x1748: mov eax, dword ptr [rbp - 0x8f30]
0x174e: add rax, 1
0x1752: imul r10, rax, 0x1c0
0x1759: mov rcx, r10
0x175c: sub rcx, 0x100
0x1763: mov rax, r14
0x1766: add rax, r10
0x1769: mov qword ptr [rbp - 0x20dc0], rax
0x1770: mov r10, r14
0x1773: add r10, rcx
0x1776: clflush byte ptr [rax]
0x1779: mov eax, dword ptr [rbp - 0x8f2c]
0x177f: add rax, 1
0x1783: imul rax, rax, 0x1c0
0x178a: mov rcx, rax
0x178d: sub rcx, 0x100
0x1794: mov r11, r14
0x1797: add r11, rax
0x179a: mov qword ptr [rbp - 0x20db8], r11
0x17a1: mov rax, r14
0x17a4: add rax, rcx
0x17a7: mov rcx, qword ptr [rbp - 0x205f8]
0x17ae: clflush byte ptr [r11]
0x17b2: mfence
0x17b5: sub rsp, 0x10
0x17b9: mov qword ptr [rsp], r10
0x17bd: mov qword ptr [rsp + 8], rax
0x17c2: call F4
0x17c7: mov rax, qword ptr [rbp - 0x9c40]
0x17ce: mov r10b, byte ptr [rbp - 0x206e1]
0x17d5: mov r8, qword ptr [rbp - 0x206d0]
0x17dc: mov r9, qword ptr [rbp - 0x206c8]
0x17e3: mov r11, qword ptr [rbp - 0x16340]
0x17ea: add rsp, 0x10
0x17ee: mfence
0x17f1: mov cl, byte ptr [rax + 0xa]
0x17f4: shr cl, 3
0x17f7: and cl, 1
0x17fa: mov byte ptr [rbp - 0x20699], cl
0x1800: mov eax, dword ptr [rbp - 0x9970]
0x1806: add rax, 1
0x180a: imul rdx, rax, 0x1c0
0x1811: mov qword ptr [rbp - 0x20698], rdx
0x1818: mov rdi, r14
0x181b: add rdi, rdx
0x181e: mov qword ptr [rbp - 0x20678], rdi
0x1825: mov eax, dword ptr [rbp - 0x996c]
0x182b: add rax, 1
0x182f: imul rsi, rax, 0x1c0
0x1836: mov qword ptr [rbp - 0x20690], rsi
0x183d: mov rax, r14
0x1840: add rax, rsi
0x1843: mov qword ptr [rbp - 0x20638], rax
0x184a: mov rax, rsi
0x184d: sub rax, rdx
0x1850: movzx ecx, cl
0x1853: mov edx, ecx
0x1855: mov rcx, rdx
0x1858: imul rcx, rax
0x185c: mov rax, qword ptr [rbp - 0x20698]
0x1863: add rcx, rax
0x1866: sub rax, rsi
0x1869: imul rdx, rax
0x186d: mov rax, qword ptr [rbp - 0x9c40]
0x1874: add rdx, rsi
0x1877: mov byte ptr [r14 + rcx], 0
0x187c: mov rcx, r14
0x187f: add rcx, rdx
0x1882: clflush byte ptr [rcx]
0x1885: mov al, byte ptr [rax + 0xa]
0x1888: shr al, 4
0x188b: and al, 1
0x188d: mov byte ptr [rbp - 0x20569], al
0x1893: mov ecx, dword ptr [rbp - 0x9968]
0x1899: add rcx, 1
0x189d: imul rcx, rcx, 0x1c0
0x18a4: mov qword ptr [rbp - 0x20568], rcx
0x18ab: mov rdx, r14
0x18ae: add rdx, rcx
0x18b1: mov qword ptr [rbp - 0x20558], rdx
0x18b8: mov edx, dword ptr [rbp - 0x9964]
0x18be: add rdx, 1
0x18c2: imul rsi, rdx, 0x1c0
0x18c9: mov qword ptr [rbp - 0x20560], rsi
0x18d0: mov rdx, r14
0x18d3: add rdx, rsi
0x18d6: mov qword ptr [rbp - 0x20550], rdx
0x18dd: mov rdx, rsi
0x18e0: sub rdx, rcx
0x18e3: movzx eax, al
0x18e6: mov ecx, eax
0x18e8: mov rax, rcx
0x18eb: imul rax, rdx
0x18ef: mov rdx, qword ptr [rbp - 0x20568]
0x18f6: add rax, rdx
0x18f9: sub rdx, rsi
0x18fc: mov rsi, qword ptr [rbp - 0x20638]
0x1903: imul rcx, rdx
0x1907: mov rdx, qword ptr [rbp - 0x20560]
0x190e: add rcx, rdx
0x1911: mov rdx, qword ptr [rbp - 0x20558]
0x1918: mov byte ptr [r14 + rax], 0
0x191d: mov rax, r14
0x1920: add rax, rcx
0x1923: mov rcx, qword ptr [rbp - 0x206d8]
0x192a: clflush byte ptr [rax]
0x192d: mov rax, rcx
0x1930: sub rax, r13
0x1933: movzx r10d, r10b
0x1937: mov r13d, r10d
0x193a: mov r10, r13
0x193d: imul r10, rax
0x1941: mov rax, qword ptr [rbp - 0x206e0]
0x1948: add r10, rax
0x194b: sub rax, rcx
0x194e: mov rcx, qword ptr [rbp - 0x20550]
0x1955: imul r13, rax
0x1959: mov rax, qword ptr [rbp - 0x206d8]
0x1960: add r13, rax
0x1963: mov al, byte ptr [rbp - 0x16349]
0x1969: mov byte ptr [r14 + r10], 0
0x196e: mov r10, r14
0x1971: add r10, r13
0x1974: clflush byte ptr [r10]
0x1978: mov r13, r15
0x197b: sub r13, r12
0x197e: movzx eax, al
0x1981: mov r10d, eax
0x1984: mov rax, r10
0x1987: imul rax, r13
0x198b: add rax, r12
0x198e: sub r12, r15
0x1991: imul r10, r12
0x1995: add r10, r15
0x1998: mov byte ptr [r14 + rax], 0
0x199d: mov rax, r14
0x19a0: add rax, r10
0x19a3: clflush byte ptr [rax]
0x19a6: mov eax, dword ptr [rbp - 0x8f28]
0x19ac: add rax, 1
0x19b0: imul r10, rax, 0x1c0
0x19b7: mov r15, r10
0x19ba: sub r15, 0x100
0x19c1: mov rax, r14
0x19c4: add rax, r10
0x19c7: mov qword ptr [rbp - 0x20db0], rax
0x19ce: mov r10, r14
0x19d1: add r10, r15
0x19d4: clflush byte ptr [rax]
0x19d7: mov eax, dword ptr [rbp - 0x8f24]
0x19dd: add rax, 1
0x19e1: imul rax, rax, 0x1c0
0x19e8: mov r12, rax
0x19eb: sub r12, 0x100
0x19f2: mov r15, r14
0x19f5: add r15, rax
0x19f8: mov qword ptr [rbp - 0x20da8], r15
0x19ff: mov rax, r14
0x1a02: add rax, r12
0x1a05: clflush byte ptr [r15]
0x1a09: mfence
0x1a0c: sub rsp, 0x20
0x1a10: mov qword ptr [rsp], rbx
0x1a14: mov qword ptr [rsp + 8], r11
0x1a19: mov qword ptr [rsp + 0x10], r10
0x1a1e: mov qword ptr [rsp + 0x18], rax
0x1a23: call F5
0x1a28: mov rax, qword ptr [rbp - 0x9c40]
0x1a2f: add rsp, 0x20
0x1a33: mfence
0x1a36: mov cl, byte ptr [rax]
0x1a38: shr cl, 1
0x1a3a: and cl, 1
0x1a3d: mov byte ptr [rbp - 0x1d2b1], cl
0x1a43: mov edx, dword ptr [rbp - 0x9c00]
0x1a49: add rdx, 1
0x1a4d: imul r9, rdx, 0x1c0
0x1a54: mov qword ptr [rbp - 0x1d280], r9
0x1a5b: mov rdi, r14
0x1a5e: add rdi, r9
0x1a61: mov qword ptr [rbp - 0x1d298], rdi
0x1a68: mov edx, dword ptr [rbp - 0x9bfc]
0x1a6e: add rdx, 1
0x1a72: imul r8, rdx, 0x1c0
0x1a79: mov qword ptr [rbp - 0x1d270], r8
0x1a80: mov rsi, r14
0x1a83: add rsi, r8
0x1a86: mov qword ptr [rbp - 0x1d290], rsi
0x1a8d: mov r10, r8
0x1a90: sub r10, r9
0x1a93: movzx ecx, cl
0x1a96: mov edx, ecx
0x1a98: mov rcx, rdx
0x1a9b: imul rcx, r10
0x1a9f: add rcx, r9
0x1aa2: sub r9, r8
0x1aa5: imul rdx, r9
0x1aa9: add rdx, r8
0x1aac: mov byte ptr [r14 + rcx], 0
0x1ab1: mov rcx, r14
0x1ab4: add rcx, rdx
0x1ab7: clflush byte ptr [rcx]
0x1aba: mov r8b, byte ptr [rax]
0x1abd: shr r8b, 6
0x1ac1: and r8b, 1
0x1ac5: mov byte ptr [rbp - 0x21061], r8b
0x1acc: mov ecx, dword ptr [rbp - 0x9bd8]
0x1ad2: add rcx, 1
0x1ad6: imul r11, rcx, 0x1c0
0x1add: mov qword ptr [rbp - 0x21060], r11
0x1ae4: mov rdx, r14
0x1ae7: add rdx, r11
0x1aea: mov qword ptr [rbp - 0x21050], rdx
0x1af1: mov ecx, dword ptr [rbp - 0x9bd4]
0x1af7: add rcx, 1
0x1afb: imul r10, rcx, 0x1c0
0x1b02: mov qword ptr [rbp - 0x21058], r10
0x1b09: mov rcx, r14
0x1b0c: add rcx, r10
0x1b0f: mov qword ptr [rbp - 0x21048], rcx
0x1b16: mov rbx, r10
0x1b19: sub rbx, r11
0x1b1c: movzx r8d, r8b
0x1b20: mov r9d, r8d
0x1b23: mov r8, r9
0x1b26: imul r8, rbx
0x1b2a: add r8, r11
0x1b2d: sub r11, r10
0x1b30: imul r9, r11
0x1b34: add r9, r10
0x1b37: mov byte ptr [r14 + r8], 0
0x1b3c: mov r8, r14
0x1b3f: add r8, r9
0x1b42: clflush byte ptr [r8]
0x1b46: mov al, byte ptr [rax]
0x1b48: and al, 1
0x1b4a: mov byte ptr [rbp - 0x163b9], al
0x1b50: mov r8d, dword ptr [rbp - 0x9c08]
0x1b57: add r8, 1
0x1b5b: imul r12, r8, 0x1c0
0x1b62: mov qword ptr [rbp - 0x16388], r12
0x1b69: mov rbx, r14
0x1b6c: add rbx, r12
0x1b6f: mov qword ptr [rbp - 0x163b8], rbx
0x1b76: mov r8d, dword ptr [rbp - 0x9c04]
0x1b7d: add r8, 1
0x1b81: imul r15, r8, 0x1c0
0x1b88: mov qword ptr [rbp - 0x16378], r15
0x1b8f: mov r9, r14
0x1b92: add r9, r15
0x1b95: mov qword ptr [rbp - 0x163b0], r9
0x1b9c: mov r10, r15
0x1b9f: sub r10, r12
0x1ba2: movzx eax, al
0x1ba5: mov r8d, eax
0x1ba8: mov rax, r8
0x1bab: imul rax, r10
0x1baf: add rax, r12
0x1bb2: mov r10, r12
0x1bb5: sub r10, r15
0x1bb8: imul r8, r10
0x1bbc: add r8, r15
0x1bbf: mov byte ptr [r14 + rax], 0
0x1bc4: mov rax, r14
0x1bc7: add rax, r8
0x1bca: clflush byte ptr [rax]
0x1bcd: mov eax, dword ptr [rbp - 0x8e00]
0x1bd3: add rax, 1
0x1bd7: imul r10, rax, 0x1c0
0x1bde: mov r8, r10
0x1be1: sub r8, 0x100
0x1be8: mov rax, r14
0x1beb: add rax, r10
0x1bee: mov qword ptr [rbp - 0x20d70], rax
0x1bf5: mov r10, r14
0x1bf8: add r10, r8
0x1bfb: clflush byte ptr [rax]
0x1bfe: mov eax, dword ptr [rbp - 0x8dfc]
0x1c04: add rax, 1
0x1c08: imul rax, rax, 0x1c0
0x1c0f: mov r11, rax
0x1c12: sub r11, 0x100
0x1c19: mov r8, r14
0x1c1c: add r8, rax
0x1c1f: mov qword ptr [rbp - 0x20d68], r8
0x1c26: mov rax, r14
0x1c29: add rax, r11
0x1c2c: clflush byte ptr [r8]
0x1c30: mfence
0x1c33: sub rsp, 0x10
0x1c37: mov r8, rbx
0x1c3a: mov qword ptr [rsp], r10
0x1c3e: mov qword ptr [rsp + 8], rax
0x1c43: call F4
0x1c48: mov dl, byte ptr [rbp - 0x21061]
0x1c4e: mov r10, qword ptr [rbp - 0x21060]
0x1c55: mov r9, qword ptr [rbp - 0x21058]
0x1c5c: mov rdi, qword ptr [rbp - 0x21050]
0x1c63: mov rsi, qword ptr [rbp - 0x21048]
0x1c6a: mov al, byte ptr [rbp - 0x163b9]
0x1c70: mov rcx, qword ptr [rbp - 0x163b0]
0x1c77: add rsp, 0x10
0x1c7b: mfence
0x1c7e: mov r11, r9
0x1c81: sub r11, r10
0x1c84: movzx edx, dl
0x1c87: mov r8d, edx
0x1c8a: mov rdx, r8
0x1c8d: imul rdx, r11
0x1c91: add rdx, r10
0x1c94: sub r10, r9
0x1c97: imul r8, r10
0x1c9b: add r8, r9
0x1c9e: mov byte ptr [r14 + rdx], 0
0x1ca3: mov rdx, r14
0x1ca6: add rdx, r8
0x1ca9: clflush byte ptr [rdx]
0x1cac: mov r8, r15
0x1caf: sub r8, r12
0x1cb2: movzx eax, al
0x1cb5: mov edx, eax
0x1cb7: mov rax, rdx
0x1cba: imul rax, r8
0x1cbe: add rax, r12
0x1cc1: mov r8, r12
0x1cc4: sub r8, r15
0x1cc7: imul rdx, r8
0x1ccb: add rdx, r15
0x1cce: mov byte ptr [r14 + rax], 0
0x1cd3: mov rax, r14
0x1cd6: add rax, rdx
0x1cd9: clflush byte ptr [rax]
0x1cdc: mov eax, dword ptr [rbp - 0x8df8]
0x1ce2: add rax, 1
0x1ce6: imul r8, rax, 0x1c0
0x1ced: mov rdx, r8
0x1cf0: sub rdx, 0x100
0x1cf7: mov rax, r14
0x1cfa: add rax, r8
0x1cfd: mov qword ptr [rbp - 0x20d60], rax
0x1d04: mov r8, r14
0x1d07: add r8, rdx
0x1d0a: clflush byte ptr [rax]
0x1d0d: mov eax, dword ptr [rbp - 0x8df4]
0x1d13: add rax, 1
0x1d17: imul r9, rax, 0x1c0
0x1d1e: mov rdx, r9
0x1d21: sub rdx, 0x100
0x1d28: mov rax, r14
0x1d2b: add rax, r9
0x1d2e: mov qword ptr [rbp - 0x20d58], rax
0x1d35: mov r9, r14
0x1d38: add r9, rdx
0x1d3b: clflush byte ptr [rax]
0x1d3e: mfence
0x1d41: mov rdx, rbx
0x1d44: call F3
0x1d49: mov cl, byte ptr [rbp - 0x21061]
0x1d4f: mov r10, qword ptr [rbp - 0x21060]
0x1d56: mov r8, qword ptr [rbp - 0x21058]
0x1d5d: mov rdi, qword ptr [rbp - 0x21050]
0x1d64: mov rsi, qword ptr [rbp - 0x21048]
0x1d6b: mov rax, qword ptr [rbp - 0x9c40]
0x1d72: mov r9, qword ptr [rbp - 0x163b0]
0x1d79: mfence
0x1d7c: mov r11, r8
0x1d7f: sub r11, r10
0x1d82: movzx ecx, cl
0x1d85: mov edx, ecx
0x1d87: mov rcx, rdx
0x1d8a: imul rcx, r11
0x1d8e: add rcx, r10
0x1d91: sub r10, r8
0x1d94: imul rdx, r10
0x1d98: add rdx, r8
0x1d9b: mov byte ptr [r14 + rcx], 0
0x1da0: mov rcx, r14
0x1da3: add rcx, rdx
0x1da6: clflush byte ptr [rcx]
0x1da9: mov r8b, byte ptr [rax]
0x1dac: shr r8b, 5
0x1db0: and r8b, 1
0x1db4: mov byte ptr [rbp - 0x20431], r8b
0x1dbb: mov eax, dword ptr [rbp - 0x9be0]
0x1dc1: add rax, 1
0x1dc5: imul r13, rax, 0x1c0
0x1dcc: mov qword ptr [rbp - 0x20430], r13
0x1dd3: mov rdx, r14
0x1dd6: add rdx, r13
0x1dd9: mov qword ptr [rbp - 0x20420], rdx
0x1de0: mov eax, dword ptr [rbp - 0x9bdc]
0x1de6: add rax, 1
0x1dea: imul r11, rax, 0x1c0
0x1df1: mov qword ptr [rbp - 0x20428], r11
0x1df8: mov rcx, r14
0x1dfb: add rcx, r11
0x1dfe: mov qword ptr [rbp - 0x20418], rcx
0x1e05: mov rax, r11
0x1e08: sub rax, r13
0x1e0b: movzx r8d, r8b
0x1e0f: mov r10d, r8d
0x1e12: mov r8, r10
0x1e15: imul r8, rax
0x1e19: mov al, byte ptr [rbp - 0x163b9]
0x1e1f: add r8, r13
0x1e22: sub r13, r11
0x1e25: imul r10, r13
0x1e29: add r10, r11
0x1e2c: mov byte ptr [r14 + r8], 0
0x1e31: mov r8, r14
0x1e34: add r8, r10
0x1e37: clflush byte ptr [r8]
0x1e3b: mov r10, r15
0x1e3e: sub r10, r12
0x1e41: movzx eax, al
0x1e44: mov r8d, eax
0x1e47: mov rax, r8
0x1e4a: imul rax, r10
0x1e4e: add rax, r12
0x1e51: mov r10, r12
0x1e54: sub r10, r15
0x1e57: imul r8, r10
0x1e5b: add r8, r15
0x1e5e: mov byte ptr [r14 + rax], 0
0x1e63: mov rax, r14
0x1e66: add rax, r8
0x1e69: clflush byte ptr [rax]
0x1e6c: mov eax, dword ptr [rbp - 0x8e18]
0x1e72: add rax, 1
0x1e76: imul r10, rax, 0x1c0
0x1e7d: mov r8, r10
0x1e80: sub r8, 0x100
0x1e87: mov rax, r14
0x1e8a: add rax, r10
0x1e8d: mov qword ptr [rbp - 0x20da0], rax
0x1e94: mov r10, r14
0x1e97: add r10, r8
0x1e9a: clflush byte ptr [rax]
0x1e9d: mov eax, dword ptr [rbp - 0x8e14]
0x1ea3: add rax, 1
0x1ea7: imul rax, rax, 0x1c0
0x1eae: mov r11, rax
0x1eb1: sub r11, 0x100
0x1eb8: mov r8, r14
0x1ebb: add r8, rax
0x1ebe: mov qword ptr [rbp - 0x20d98], r8
0x1ec5: mov rax, r14
0x1ec8: add rax, r11
0x1ecb: clflush byte ptr [r8]
0x1ecf: mfence
0x1ed2: sub rsp, 0x10
0x1ed6: mov r8, rbx
0x1ed9: mov qword ptr [rsp], r10
0x1edd: mov qword ptr [rsp + 8], rax
0x1ee2: call F4
0x1ee7: mov rax, qword ptr [rbp - 0x9c40]
0x1eee: mov cl, byte ptr [rbp - 0x20431]
0x1ef4: mov r10, qword ptr [rbp - 0x20430]
0x1efb: mov r9, qword ptr [rbp - 0x20428]
0x1f02: mov rdx, qword ptr [rbp - 0x20420]
0x1f09: add rsp, 0x10
0x1f0d: mfence
0x1f10: mov r8b, byte ptr [rax]
0x1f13: shr r8b, 2
0x1f17: and r8b, 1
0x1f1b: mov byte ptr [rbp - 0x204c9], r8b
0x1f22: mov eax, dword ptr [rbp - 0x9bf8]
0x1f28: add rax, 1
0x1f2c: imul r11, rax, 0x1c0
0x1f33: mov qword ptr [rbp - 0x204c8], r11
0x1f3a: mov rdi, r14
0x1f3d: add rdi, r11
0x1f40: mov qword ptr [rbp - 0x204f0], rdi
0x1f47: mov eax, dword ptr [rbp - 0x9bf4]
0x1f4d: add rax, 1
0x1f51: imul r13, rax, 0x1c0
0x1f58: mov qword ptr [rbp - 0x204b8], r13
0x1f5f: mov rsi, r14
0x1f62: add rsi, r13
0x1f65: mov qword ptr [rbp - 0x204e8], rsi
0x1f6c: mov rax, r13
0x1f6f: sub rax, r11
0x1f72: movzx r8d, r8b
0x1f76: mov r11d, r8d
0x1f79: mov r8, r11
0x1f7c: imul r8, rax
0x1f80: mov rax, qword ptr [rbp - 0x204c8]
0x1f87: add r8, rax
0x1f8a: sub rax, r13
0x1f8d: imul r11, rax
0x1f91: mov rax, qword ptr [rbp - 0x9c40]
0x1f98: add r11, r13
0x1f9b: mov byte ptr [r14 + r8], 0
0x1fa0: mov r8, r14
0x1fa3: add r8, r11
0x1fa6: clflush byte ptr [r8]
0x1faa: mov r11, r9
0x1fad: sub r11, r10
0x1fb0: movzx ecx, cl
0x1fb3: mov r8d, ecx
0x1fb6: mov rcx, r8
0x1fb9: imul rcx, r11
0x1fbd: add rcx, r10
0x1fc0: sub r10, r9
0x1fc3: imul r8, r10
0x1fc7: add r8, r9
0x1fca: mov byte ptr [r14 + rcx], 0
0x1fcf: mov rcx, r14
0x1fd2: add rcx, r8
0x1fd5: clflush byte ptr [rcx]
0x1fd8: mov al, byte ptr [rax]
0x1fda: shr al, 7
0x1fdd: and al, 1
0x1fdf: mov byte ptr [rbp - 0x20479], al
0x1fe5: mov ecx, dword ptr [rbp - 0x9bd0]
0x1feb: add rcx, 1
0x1fef: imul r13, rcx, 0x1c0
0x1ff6: mov qword ptr [rbp - 0x20478], r13
0x1ffd: mov r8, r14
0x2000: add r8, r13
0x2003: mov qword ptr [rbp - 0x20468], r8
0x200a: mov ecx, dword ptr [rbp - 0x9bcc]
0x2010: add rcx, 1
0x2014: imul r10, rcx, 0x1c0
0x201b: mov qword ptr [rbp - 0x20470], r10
0x2022: mov r9, r14
0x2025: add r9, r10
0x2028: mov qword ptr [rbp - 0x20460], r9
0x202f: mov r11, r10
0x2032: sub r11, r13
0x2035: movzx eax, al
0x2038: mov ecx, eax
0x203a: mov rax, rcx
0x203d: imul rax, r11
0x2041: add rax, r13
0x2044: mov r11, r13
0x2047: sub r11, r10
0x204a: imul rcx, r11
0x204e: add rcx, r10
0x2051: mov byte ptr [r14 + rax], 0
0x2056: mov rax, r14
0x2059: add rax, rcx
0x205c: clflush byte ptr [rax]
0x205f: mov eax, dword ptr [rbp - 0x8de8]
0x2065: add rax, 1
0x2069: imul r10, rax, 0x1c0
0x2070: mov rcx, r10
0x2073: sub rcx, 0x100
0x207a: mov rax, r14
0x207d: add rax, r10
0x2080: mov qword ptr [rbp - 0x20d50], rax
0x2087: mov r10, r14
0x208a: add r10, rcx
0x208d: clflush byte ptr [rax]
0x2090: mov eax, dword ptr [rbp - 0x8de4]
0x2096: add rax, 1
0x209a: imul rax, rax, 0x1c0
0x20a1: mov rcx, rax
0x20a4: sub rcx, 0x100
0x20ab: mov r11, r14
0x20ae: add r11, rax
0x20b1: mov qword ptr [rbp - 0x20d48], r11
0x20b8: mov rax, r14
0x20bb: add rax, rcx
0x20be: mov rcx, qword ptr [rbp - 0x20418]
0x20c5: clflush byte ptr [r11]
0x20c9: mfence
0x20cc: sub rsp, 0x10
0x20d0: mov qword ptr [rsp], r10
0x20d4: mov qword ptr [rsp + 8], rax
0x20d9: call F4
0x20de: mov rax, qword ptr [rbp - 0x9c40]
0x20e5: mov r10b, byte ptr [rbp - 0x20479]
0x20ec: mov r8, qword ptr [rbp - 0x20468]
0x20f3: mov r9, qword ptr [rbp - 0x20460]
0x20fa: mov r11, qword ptr [rbp - 0x163b0]
0x2101: add rsp, 0x10
0x2105: mfence
0x2108: mov cl, byte ptr [rax]
0x210a: shr cl, 3
0x210d: and cl, 1
0x2110: mov byte ptr [rbp - 0x20501], cl
0x2116: mov eax, dword ptr [rbp - 0x9bf0]
0x211c: add rax, 1
0x2120: imul rdx, rax, 0x1c0
0x2127: mov qword ptr [rbp - 0x20500], rdx
0x212e: mov rdi, r14
0x2131: add rdi, rdx
0x2134: mov qword ptr [rbp - 0x204e0], rdi
0x213b: mov eax, dword ptr [rbp - 0x9bec]
0x2141: add rax, 1
0x2145: imul rsi, rax, 0x1c0
0x214c: mov qword ptr [rbp - 0x204f8], rsi
0x2153: mov rax, r14
0x2156: add rax, rsi
0x2159: mov qword ptr [rbp - 0x204a0], rax
0x2160: mov rax, rsi
0x2163: sub rax, rdx
0x2166: movzx ecx, cl
0x2169: mov edx, ecx
0x216b: mov rcx, rdx
0x216e: imul rcx, rax
0x2172: mov rax, qword ptr [rbp - 0x20500]
0x2179: add rcx, rax
0x217c: sub rax, rsi
0x217f: imul rdx, rax
0x2183: mov rax, qword ptr [rbp - 0x9c40]
0x218a: add rdx, rsi
0x218d: mov byte ptr [r14 + rcx], 0
0x2192: mov rcx, r14
0x2195: add rcx, rdx
0x2198: clflush byte ptr [rcx]
0x219b: mov al, byte ptr [rax]
0x219d: shr al, 4
0x21a0: and al, 1
0x21a2: mov byte ptr [rbp - 0x20389], al
0x21a8: mov ecx, dword ptr [rbp - 0x9be8]
0x21ae: add rcx, 1
0x21b2: imul rcx, rcx, 0x1c0
0x21b9: mov qword ptr [rbp - 0x20388], rcx
0x21c0: mov rdx, r14
0x21c3: add rdx, rcx
0x21c6: mov qword ptr [rbp - 0x20378], rdx
0x21cd: mov edx, dword ptr [rbp - 0x9be4]
0x21d3: add rdx, 1
0x21d7: imul rsi, rdx, 0x1c0
0x21de: mov qword ptr [rbp - 0x20380], rsi
0x21e5: mov rdx, r14
0x21e8: add rdx, rsi
0x21eb: mov qword ptr [rbp - 0x20370], rdx
0x21f2: mov rdx, rsi
0x21f5: sub rdx, rcx
0x21f8: movzx eax, al
0x21fb: mov ecx, eax
0x21fd: mov rax, rcx
0x2200: imul rax, rdx
0x2204: mov rdx, qword ptr [rbp - 0x20388]
0x220b: add rax, rdx
0x220e: sub rdx, rsi
0x2211: mov rsi, qword ptr [rbp - 0x204a0]
0x2218: imul rcx, rdx
0x221c: mov rdx, qword ptr [rbp - 0x20380]
0x2223: add rcx, rdx
0x2226: mov rdx, qword ptr [rbp - 0x20378]
0x222d: mov byte ptr [r14 + rax], 0
0x2232: mov rax, r14
0x2235: add rax, rcx
0x2238: mov rcx, qword ptr [rbp - 0x20470]
0x223f: clflush byte ptr [rax]
0x2242: mov rax, rcx
0x2245: sub rax, r13
0x2248: movzx r10d, r10b
0x224c: mov r13d, r10d
0x224f: mov r10, r13
0x2252: imul r10, rax
0x2256: mov rax, qword ptr [rbp - 0x20478]
0x225d: add r10, rax
0x2260: sub rax, rcx
0x2263: mov rcx, qword ptr [rbp - 0x20370]
0x226a: imul r13, rax
0x226e: mov rax, qword ptr [rbp - 0x20470]
0x2275: add r13, rax
0x2278: mov al, byte ptr [rbp - 0x163b9]
0x227e: mov byte ptr [r14 + r10], 0
0x2283: mov r10, r14
0x2286: add r10, r13
0x2289: clflush byte ptr [r10]
0x228d: mov r13, r15
0x2290: sub r13, r12
0x2293: movzx eax, al
0x2296: mov r10d, eax
0x2299: mov rax, r10
0x229c: imul rax, r13
0x22a0: add rax, r12
0x22a3: sub r12, r15
0x22a6: imul r10, r12
0x22aa: add r10, r15
0x22ad: mov byte ptr [r14 + rax], 0
0x22b2: mov rax, r14
0x22b5: add rax, r10
0x22b8: clflush byte ptr [rax]
0x22bb: mov eax, dword ptr [rbp - 0x8de0]
0x22c1: add rax, 1
0x22c5: imul r10, rax, 0x1c0
0x22cc: mov r15, r10
0x22cf: sub r15, 0x100
0x22d6: mov rax, r14
0x22d9: add rax, r10
0x22dc: mov qword ptr [rbp - 0x20d40], rax
0x22e3: mov r10, r14
0x22e6: add r10, r15
0x22e9: clflush byte ptr [rax]
0x22ec: mov eax, dword ptr [rbp - 0x8ddc]
0x22f2: add rax, 1
0x22f6: imul rax, rax, 0x1c0
0x22fd: mov r12, rax
0x2300: sub r12, 0x100
0x2307: mov r15, r14
0x230a: add r15, rax
0x230d: mov qword ptr [rbp - 0x20d38], r15
0x2314: mov rax, r14
0x2317: add rax, r12
0x231a: clflush byte ptr [r15]
0x231e: mfence
0x2321: sub rsp, 0x20
0x2325: mov qword ptr [rsp], rbx
0x2329: mov qword ptr [rsp + 8], r11
0x232e: mov qword ptr [rsp + 0x10], r10
0x2333: mov qword ptr [rsp + 0x18], rax
0x2338: call F5
0x233d: mov rax, qword ptr [rbp - 0x9c40]
0x2344: add rsp, 0x20
0x2348: mfence
0x234b: mov cl, byte ptr [rax + 5]
0x234e: shr cl, 1
0x2350: and cl, 1
0x2353: mov byte ptr [rbp - 0x1d0d9], cl
0x2359: mov edx, dword ptr [rbp - 0x9ac0]
0x235f: add rdx, 1
0x2363: imul r9, rdx, 0x1c0
0x236a: mov qword ptr [rbp - 0x1d0a8], r9
0x2371: mov rdi, r14
0x2374: add rdi, r9
0x2377: mov qword ptr [rbp - 0x1d0c0], rdi
0x237e: mov edx, dword ptr [rbp - 0x9abc]
0x2384: add rdx, 1
0x2388: imul r8, rdx, 0x1c0
0x238f: mov qword ptr [rbp - 0x1d098], r8
0x2396: mov rsi, r14
0x2399: add rsi, r8
0x239c: mov qword ptr [rbp - 0x1d0b8], rsi
0x23a3: mov r10, r8
0x23a6: sub r10, r9
0x23a9: movzx ecx, cl
0x23ac: mov edx, ecx
0x23ae: mov rcx, rdx
0x23b1: imul rcx, r10
0x23b5: add rcx, r9
0x23b8: sub r9, r8
0x23bb: imul rdx, r9
0x23bf: add rdx, r8
0x23c2: mov byte ptr [r14 + rcx], 0
0x23c7: mov rcx, r14
0x23ca: add rcx, rdx
0x23cd: clflush byte ptr [rcx]
0x23d0: mov r8b, byte ptr [rax + 5]
0x23d4: shr r8b, 6
0x23d8: and r8b, 1
0x23dc: mov byte ptr [rbp - 0x21039], r8b
0x23e3: mov ecx, dword ptr [rbp - 0x9a98]
0x23e9: add rcx, 1
0x23ed: imul r11, rcx, 0x1c0
0x23f4: mov qword ptr [rbp - 0x21038], r11
0x23fb: mov rdx, r14
0x23fe: add rdx, r11
0x2401: mov qword ptr [rbp - 0x21028], rdx
0x2408: mov ecx, dword ptr [rbp - 0x9a94]
0x240e: add rcx, 1
0x2412: imul r10, rcx, 0x1c0
0x2419: mov qword ptr [rbp - 0x21030], r10
0x2420: mov rcx, r14
0x2423: add rcx, r10
0x2426: mov qword ptr [rbp - 0x21020], rcx
0x242d: mov rbx, r10
0x2430: sub rbx, r11
0x2433: movzx r8d, r8b
0x2437: mov r9d, r8d
0x243a: mov r8, r9
0x243d: imul r8, rbx
0x2441: add r8, r11
0x2444: sub r11, r10
0x2447: imul r9, r11
0x244b: add r9, r10
0x244e: mov byte ptr [r14 + r8], 0
0x2453: mov r8, r14
0x2456: add r8, r9
0x2459: clflush byte ptr [r8]
0x245d: mov al, byte ptr [rax + 5]
0x2460: and al, 1
0x2462: mov byte ptr [rbp - 0x162d9], al
0x2468: mov r8d, dword ptr [rbp - 0x9ac8]
0x246f: add r8, 1
0x2473: imul r12, r8, 0x1c0
0x247a: mov qword ptr [rbp - 0x162a8], r12
0x2481: mov rbx, r14
0x2484: add rbx, r12
0x2487: mov qword ptr [rbp - 0x162d8], rbx
0x248e: mov r8d, dword ptr [rbp - 0x9ac4]
0x2495: add r8, 1
0x2499: imul r15, r8, 0x1c0
0x24a0: mov qword ptr [rbp - 0x16298], r15
0x24a7: mov r9, r14
0x24aa: add r9, r15
0x24ad: mov qword ptr [rbp - 0x162d0], r9
0x24b4: mov r10, r15
0x24b7: sub r10, r12
0x24ba: movzx eax, al
0x24bd: mov r8d, eax
0x24c0: mov rax, r8
0x24c3: imul rax, r10
0x24c7: add rax, r12
0x24ca: mov r10, r12
0x24cd: sub r10, r15
0x24d0: imul r8, r10
0x24d4: add r8, r15
0x24d7: mov byte ptr [r14 + rax], 0
0x24dc: mov rax, r14
0x24df: add rax, r8
0x24e2: clflush byte ptr [rax]
0x24e5: mov eax, dword ptr [rbp - 0x8cd8]
0x24eb: add rax, 1
0x24ef: imul r10, rax, 0x1c0
0x24f6: mov r8, r10
0x24f9: sub r8, 0x100
0x2500: mov rax, r14
0x2503: add rax, r10
0x2506: mov qword ptr [rbp - 0x20d00], rax
0x250d: mov r10, r14
0x2510: add r10, r8
0x2513: clflush byte ptr [rax]
0x2516: mov eax, dword ptr [rbp - 0x8cd4]
0x251c: add rax, 1
0x2520: imul rax, rax, 0x1c0
0x2527: mov r11, rax
0x252a: sub r11, 0x100
0x2531: mov r8, r14
0x2534: add r8, rax
0x2537: mov qword ptr [rbp - 0x20cf8], r8
0x253e: mov rax, r14
0x2541: add rax, r11
0x2544: clflush byte ptr [r8]
0x2548: mfence
0x254b: sub rsp, 0x10
0x254f: mov r8, rbx
0x2552: mov qword ptr [rsp], r10
0x2556: mov qword ptr [rsp + 8], rax
0x255b: call F4
0x2560: mov dl, byte ptr [rbp - 0x21039]
0x2566: mov r10, qword ptr [rbp - 0x21038]
0x256d: mov r9, qword ptr [rbp - 0x21030]
0x2574: mov rdi, qword ptr [rbp - 0x21028]
0x257b: mov rsi, qword ptr [rbp - 0x21020]
0x2582: mov al, byte ptr [rbp - 0x162d9]
0x2588: mov rcx, qword ptr [rbp - 0x162d0]
0x258f: add rsp, 0x10
0x2593: mfence
0x2596: mov r11, r9
0x2599: sub r11, r10
0x259c: movzx edx, dl
0x259f: mov r8d, edx
0x25a2: mov rdx, r8
0x25a5: imul rdx, r11
0x25a9: add rdx, r10
0x25ac: sub r10, r9
0x25af: imul r8, r10
0x25b3: add r8, r9
0x25b6: mov byte ptr [r14 + rdx], 0
0x25bb: mov rdx, r14
0x25be: add rdx, r8
0x25c1: clflush byte ptr [rdx]
0x25c4: mov r8, r15
0x25c7: sub r8, r12
0x25ca: movzx eax, al
0x25cd: mov edx, eax
0x25cf: mov rax, rdx
0x25d2: imul rax, r8
0x25d6: add rax, r12
0x25d9: mov r8, r12
0x25dc: sub r8, r15
0x25df: imul rdx, r8
0x25e3: add rdx, r15
0x25e6: mov byte ptr [r14 + rax], 0
0x25eb: mov rax, r14
0x25ee: add rax, rdx
0x25f1: clflush byte ptr [rax]
0x25f4: mov eax, dword ptr [rbp - 0x8cd0]
0x25fa: add rax, 1
0x25fe: imul r8, rax, 0x1c0
0x2605: mov rdx, r8
0x2608: sub rdx, 0x100
0x260f: mov rax, r14
0x2612: add rax, r8
0x2615: mov qword ptr [rbp - 0x20cf0], rax
0x261c: mov r8, r14
0x261f: add r8, rdx
0x2622: clflush byte ptr [rax]
0x2625: mov eax, dword ptr [rbp - 0x8ccc]
0x262b: add rax, 1
0x262f: imul r9, rax, 0x1c0
0x2636: mov rdx, r9
0x2639: sub rdx, 0x100
0x2640: mov rax, r14
0x2643: add rax, r9
0x2646: mov qword ptr [rbp - 0x20ce8], rax
0x264d: mov r9, r14
0x2650: add r9, rdx
0x2653: clflush byte ptr [rax]
0x2656: mfence
0x2659: mov rdx, rbx
0x265c: call F3
0x2661: mov cl, byte ptr [rbp - 0x21039]
0x2667: mov r10, qword ptr [rbp - 0x21038]
0x266e: mov r8, qword ptr [rbp - 0x21030]
0x2675: mov rdi, qword ptr [rbp - 0x21028]
0x267c: mov rsi, qword ptr [rbp - 0x21020]
0x2683: mov rax, qword ptr [rbp - 0x9c40]
0x268a: mov r9, qword ptr [rbp - 0x162d0]
0x2691: mfence
0x2694: mov r11, r8
0x2697: sub r11, r10
0x269a: movzx ecx, cl
0x269d: mov edx, ecx
0x269f: mov rcx, rdx
0x26a2: imul rcx, r11
0x26a6: add rcx, r10
0x26a9: sub r10, r8
0x26ac: imul rdx, r10
0x26b0: add rdx, r8
0x26b3: mov byte ptr [r14 + rcx], 0
0x26b8: mov rcx, r14
0x26bb: add rcx, rdx
0x26be: clflush byte ptr [rcx]
0x26c1: mov r8b, byte ptr [rax + 5]
0x26c5: shr r8b, 5
0x26c9: and r8b, 1
0x26cd: mov byte ptr [rbp - 0x20251], r8b
0x26d4: mov eax, dword ptr [rbp - 0x9aa0]
0x26da: add rax, 1
0x26de: imul r13, rax, 0x1c0
0x26e5: mov qword ptr [rbp - 0x20250], r13
0x26ec: mov rdx, r14
0x26ef: add rdx, r13
0x26f2: mov qword ptr [rbp - 0x20240], rdx
0x26f9: mov eax, dword ptr [rbp - 0x9a9c]
0x26ff: add rax, 1
0x2703: imul r11, rax, 0x1c0
0x270a: mov qword ptr [rbp - 0x20248], r11
0x2711: mov rcx, r14
0x2714: add rcx, r11
0x2717: mov qword ptr [rbp - 0x20238], rcx
0x271e: mov rax, r11
0x2721: sub rax, r13
0x2724: movzx r8d, r8b
0x2728: mov r10d, r8d
0x272b: mov r8, r10
0x272e: imul r8, rax
0x2732: mov al, byte ptr [rbp - 0x162d9]
0x2738: add r8, r13
0x273b: sub r13, r11
0x273e: imul r10, r13
0x2742: add r10, r11
0x2745: mov byte ptr [r14 + r8], 0
0x274a: mov r8, r14
0x274d: add r8, r10
0x2750: clflush byte ptr [r8]
0x2754: mov r10, r15
0x2757: sub r10, r12
0x275a: movzx eax, al
0x275d: mov r8d, eax
0x2760: mov rax, r8
0x2763: imul rax, r10
0x2767: add rax, r12
0x276a: mov r10, r12
0x276d: sub r10, r15
0x2770: imul r8, r10
0x2774: add r8, r15
0x2777: mov byte ptr [r14 + rax], 0
0x277c: mov rax, r14
0x277f: add rax, r8
0x2782: clflush byte ptr [rax]
0x2785: mov eax, dword ptr [rbp - 0x8cf0]
0x278b: add rax, 1
0x278f: imul r10, rax, 0x1c0
0x2796: mov r8, r10
0x2799: sub r8, 0x100
0x27a0: mov rax, r14
0x27a3: add rax, r10
0x27a6: mov qword ptr [rbp - 0x20d30], rax
0x27ad: mov r10, r14
0x27b0: add r10, r8
0x27b3: clflush byte ptr [rax]
0x27b6: mov eax, dword ptr [rbp - 0x8cec]
0x27bc: add rax, 1
0x27c0: imul rax, rax, 0x1c0
0x27c7: mov r11, rax
0x27ca: sub r11, 0x100
0x27d1: mov r8, r14
0x27d4: add r8, rax
0x27d7: mov qword ptr [rbp - 0x20d28], r8
0x27de: mov rax, r14
0x27e1: add rax, r11
0x27e4: clflush byte ptr [r8]
0x27e8: mfence
0x27eb: sub rsp, 0x10
0x27ef: mov r8, rbx
0x27f2: mov qword ptr [rsp], r10
0x27f6: mov qword ptr [rsp + 8], rax
0x27fb: call F4
[... 712996 bytes of F0 omitted ...]
0xb0924: add rdi, r13
0xb0927: mov eax, dword ptr [rbp - 0x9434]
0xb092d: add rax, 1
0xb0931: imul r12, rax, 0x1c0
0xb0938: add rsi, r12
0xb093b: mov rax, r12
0xb093e: sub rax, r13
0xb0941: movzx r10d, r10b
0xb0945: mov r15d, r10d
0xb0948: mov r10, r15
0xb094b: imul r10, rax
0xb094f: mov rax, qword ptr [rbp - 0xa970]
0xb0956: add r10, r13
0xb0959: sub r13, r12
0xb095c: imul r15, r13
0xb0960: add r15, r12
0xb0963: mov byte ptr [rax + r10], 0
0xb0968: mov r10, rax
0xb096b: add r10, r15
0xb096e: clflush byte ptr [r10]
0xb0972: mov r10d, dword ptr [rbp - 0x9038]
0xb0979: add r10, 1
0xb097d: imul r10, r10, 0x1c0
0xb0984: mov r12, r10
0xb0987: sub r12, 0x100
0xb098e: mov r15, rax
0xb0991: add r15, r10
0xb0994: mov qword ptr [rbp - 0x9dd0], r15
0xb099b: mov r10, rax
0xb099e: add r10, r12
0xb09a1: clflush byte ptr [r15]
0xb09a5: mov r15d, dword ptr [rbp - 0x9034]
0xb09ac: add r15, 1
0xb09b0: imul r13, r15, 0x1c0
0xb09b7: mov r12, r13
0xb09ba: sub r12, 0x100
0xb09c1: mov r15, rax
0xb09c4: add r15, r13
0xb09c7: mov qword ptr [rbp - 0x9de0], r15
0xb09ce: add rax, r12
0xb09d1: clflush byte ptr [r15]
0xb09d5: mfence
0xb09d8: sub rsp, 0x20
0xb09dc: mov qword ptr [rsp], r14
0xb09e0: mov qword ptr [rsp + 8], r11
0xb09e5: mov qword ptr [rsp + 0x10], r10
0xb09ea: mov qword ptr [rsp + 0x18], rax
0xb09ef: call F5
0xb09f4: mov rdi, qword ptr [rbp - 0xa9d8]
0xb09fb: mov rsi, qword ptr [rbp - 0xa9d0]
0xb0a02: mov rdx, qword ptr [rbp - 0xa9c8]
0xb0a09: mov rcx, qword ptr [rbp - 0xa9c0]
0xb0a10: mov r8, qword ptr [rbp - 0xa9b8]
0xb0a17: mov r9, qword ptr [rbp - 0xa9b0]
0xb0a1e: mov r11, qword ptr [rbp - 0xa9a8]
0xb0a25: mov rax, qword ptr [rbp - 0xa970]
0xb0a2c: add rsp, 0x20
0xb0a30: mfence
0xb0a33: mov r10d, dword ptr [rbp - 0x9030]
0xb0a3a: add r10, 1
0xb0a3e: imul r10, r10, 0x1c0
0xb0a45: mov r15, r10
0xb0a48: sub r15, 0x100
0xb0a4f: mov r14, rax
0xb0a52: add r14, r10
0xb0a55: mov qword ptr [rbp - 0x9db8], r14
0xb0a5c: mov r10, rax
0xb0a5f: add r10, r15
0xb0a62: clflush byte ptr [r14]
0xb0a66: mov r14d, dword ptr [rbp - 0x902c]
0xb0a6d: add r14, 1
0xb0a71: imul r12, r14, 0x1c0
0xb0a78: mov r15, r12
0xb0a7b: sub r15, 0x100
0xb0a82: mov r14, rax
0xb0a85: add r14, r12
0xb0a88: mov qword ptr [rbp - 0x9dc8], r14
0xb0a8f: add rax, r15
0xb0a92: clflush byte ptr [r14]
0xb0a96: mfence
0xb0a99: sub rsp, 0x20
0xb0a9d: mov qword ptr [rsp], rbx
0xb0aa1: mov qword ptr [rsp + 8], r11
0xb0aa6: mov qword ptr [rsp + 0x10], r10
0xb0aab: mov qword ptr [rsp + 0x18], rax
0xb0ab0: call F10
0xb0ab5: mov rdi, qword ptr [rbp - 0xa9a0]
0xb0abc: mov rsi, qword ptr [rbp - 0xa998]
0xb0ac3: mov rdx, qword ptr [rbp - 0xa990]
0xb0aca: mov rcx, qword ptr [rbp - 0xa988]
0xb0ad1: mov r8, qword ptr [rbp - 0xa980]
0xb0ad8: mov r9, qword ptr [rbp - 0xa978]
0xb0adf: mov rax, qword ptr [rbp - 0xa970]
0xb0ae6: add rsp, 0x20
0xb0aea: mfence
0xb0aed: mov r10d, dword ptr [rbp - 0x9028]
0xb0af4: add r10, 1
0xb0af8: imul r10, r10, 0x1c0
0xb0aff: mov rbx, r10
0xb0b02: sub rbx, 0x100
0xb0b09: mov r11, rax
0xb0b0c: add r11, r10
0xb0b0f: mov qword ptr [rbp - 0x9da0], r11
0xb0b16: mov r10, rax
0xb0b19: add r10, rbx
0xb0b1c: clflush byte ptr [r11]
0xb0b20: mov r11d, dword ptr [rbp - 0x9024]
0xb0b27: add r11, 1
0xb0b2b: imul r14, r11, 0x1c0
0xb0b32: mov rbx, r14
0xb0b35: sub rbx, 0x100
0xb0b3c: mov r11, rax
0xb0b3f: add r11, r14
0xb0b42: mov qword ptr [rbp - 0x9db0], r11
0xb0b49: add rax, rbx
0xb0b4c: clflush byte ptr [r11]
0xb0b50: mfence
0xb0b53: sub rsp, 0x10
0xb0b57: mov qword ptr [rsp], r10
0xb0b5b: mov qword ptr [rsp + 8], rax
0xb0b60: call F4
0xb0b65: mov rax, qword ptr [rbp - 0xa970]
0xb0b6c: mov rdi, qword ptr [rbp - 0xa968]
0xb0b73: mov rsi, qword ptr [rbp - 0xa960]
0xb0b7a: mov rdx, qword ptr [rbp - 0xa958]
0xb0b81: mov rcx, qword ptr [rbp - 0xa950]
0xb0b88: mov r8, qword ptr [rbp - 0xa948]
0xb0b8f: mov r9, qword ptr [rbp - 0xa940]
0xb0b96: add rsp, 0x10
0xb0b9a: mfence
0xb0b9d: mov r10d, dword ptr [rbp - 0x9020]
0xb0ba4: add r10, 1
0xb0ba8: imul r10, r10, 0x1c0
0xb0baf: mov rbx, r10
0xb0bb2: sub rbx, 0x100
0xb0bb9: mov r11, rax
0xb0bbc: add r11, r10
0xb0bbf: mov qword ptr [rbp - 0x9d88], r11
0xb0bc6: mov r10, rax
0xb0bc9: add r10, rbx
0xb0bcc: clflush byte ptr [r11]
0xb0bd0: mov r11d, dword ptr [rbp - 0x901c]
0xb0bd7: add r11, 1
0xb0bdb: imul r14, r11, 0x1c0
0xb0be2: mov rbx, r14
0xb0be5: sub rbx, 0x100
0xb0bec: mov r11, rax
0xb0bef: add r11, r14
0xb0bf2: mov qword ptr [rbp - 0x9d98], r11
0xb0bf9: add rax, rbx
0xb0bfc: clflush byte ptr [r11]
0xb0c00: mfence
0xb0c03: sub rsp, 0x10
0xb0c07: mov qword ptr [rsp], r10
0xb0c0b: mov qword ptr [rsp + 8], rax
0xb0c10: call F8
0xb0c15: mov rdi, qword ptr [rbp - 0xa938]
0xb0c1c: add rsp, 0x10
0xb0c20: mfence
0xb0c23: call F2
0xb0c28: mov rdi, qword ptr [rbp - 0xa930]
0xb0c2f: cmp rax, 0xb5
0xb0c35: setb al
0xb0c38: mov byte ptr [rbp - 0x9cc1], al
0xb0c3e: call F2
0xb0c43: mov rdi, qword ptr [rbp - 0xa928]
0xb0c4a: mov cl, byte ptr [rbp - 0x9cc1]
0xb0c50: cmp rax, 0xb5
0xb0c56: setb al
0xb0c59: xor al, cl
0xb0c5b: xor al, 0xff
0xb0c5d: mov byte ptr [rbp - 0x9d41], al
0xb0c63: call F2
0xb0c68: mov rdi, qword ptr [rbp - 0xa920]
0xb0c6f: cmp rax, 0xb5
0xb0c75: setb al
0xb0c78: mov byte ptr [rbp - 0x9cc0], al
0xb0c7e: call F2
0xb0c83: mov rdi, qword ptr [rbp - 0xa918]
0xb0c8a: mov dl, byte ptr [rbp - 0x9cc0]
0xb0c90: mov rcx, rax
0xb0c93: mov al, byte ptr [rbp - 0x9d41]
0xb0c99: cmp rcx, 0xb5
0xb0ca0: setb cl
0xb0ca3: xor cl, dl
0xb0ca5: xor cl, 0xff
0xb0ca8: mov byte ptr [rbp - 0x9d40], cl
0xb0cae: or al, cl
0xb0cb0: mov byte ptr [rbp - 0xa8f9], al
0xb0cb6: call F2
0xb0cbb: mov rdi, qword ptr [rbp - 0xa910]
0xb0cc2: cmp rax, 0xb5
0xb0cc8: setb al
0xb0ccb: mov byte ptr [rbp - 0x9cbf], al
0xb0cd1: call F2
0xb0cd6: mov rdi, qword ptr [rbp - 0xa908]
0xb0cdd: mov dl, byte ptr [rbp - 0x9cbf]
0xb0ce3: mov rcx, rax
0xb0ce6: mov al, byte ptr [rbp - 0xa8f9]
0xb0cec: cmp rcx, 0xb5
0xb0cf3: setb cl
0xb0cf6: xor cl, dl
0xb0cf8: xor cl, 0xff
0xb0cfb: mov byte ptr [rbp - 0x9d3f], cl
0xb0d01: or al, cl
0xb0d03: mov byte ptr [rbp - 0xa8e1], al
0xb0d09: call F2
0xb0d0e: mov rdi, qword ptr [rbp - 0xa8f8]
0xb0d15: cmp rax, 0xb5
0xb0d1b: setb al
0xb0d1e: mov byte ptr [rbp - 0x9cbe], al
0xb0d24: call F2
0xb0d29: mov rdi, qword ptr [rbp - 0xa8f0]
0xb0d30: mov dl, byte ptr [rbp - 0x9cbe]
0xb0d36: mov rcx, rax
0xb0d39: mov al, byte ptr [rbp - 0xa8e1]
0xb0d3f: cmp rcx, 0xb5
0xb0d46: setb cl
0xb0d49: xor cl, dl
0xb0d4b: xor cl, 0xff
0xb0d4e: mov byte ptr [rbp - 0x9d3e], cl
0xb0d54: or al, cl
0xb0d56: mov byte ptr [rbp - 0xa8c9], al
0xb0d5c: call F2
0xb0d61: mov rdi, qword ptr [rbp - 0xa8e0]
0xb0d68: cmp rax, 0xb5
0xb0d6e: setb al
0xb0d71: mov byte ptr [rbp - 0x9cbd], al
0xb0d77: call F2
0xb0d7c: mov rdi, qword ptr [rbp - 0xa8d8]
0xb0d83: mov dl, byte ptr [rbp - 0x9cbd]
0xb0d89: mov rcx, rax
0xb0d8c: mov al, byte ptr [rbp - 0xa8c9]
0xb0d92: cmp rcx, 0xb5
0xb0d99: setb cl
0xb0d9c: xor cl, dl
0xb0d9e: xor cl, 0xff
0xb0da1: mov byte ptr [rbp - 0x9d3d], cl
0xb0da7: or al, cl
0xb0da9: mov byte ptr [rbp - 0xa8b1], al
0xb0daf: call F2
0xb0db4: mov rdi, qword ptr [rbp - 0xa8c8]
0xb0dbb: cmp rax, 0xb5
0xb0dc1: setb al
0xb0dc4: mov byte ptr [rbp - 0x9cbc], al
0xb0dca: call F2
0xb0dcf: mov rdi, qword ptr [rbp - 0xa8c0]
0xb0dd6: mov dl, byte ptr [rbp - 0x9cbc]
0xb0ddc: mov rcx, rax
0xb0ddf: mov al, byte ptr [rbp - 0xa8b1]
0xb0de5: cmp rcx, 0xb5
0xb0dec: setb cl
0xb0def: xor cl, dl
0xb0df1: xor cl, 0xff
0xb0df4: mov byte ptr [rbp - 0x9d3c], cl
0xb0dfa: or al, cl
0xb0dfc: mov byte ptr [rbp - 0xa899], al
0xb0e02: call F2
0xb0e07: mov rdi, qword ptr [rbp - 0xa8b0]
0xb0e0e: cmp rax, 0xb5
0xb0e14: setb al
0xb0e17: mov byte ptr [rbp - 0x9cbb], al
0xb0e1d: call F2
0xb0e22: mov rdi, qword ptr [rbp - 0xa8a8]
0xb0e29: mov dl, byte ptr [rbp - 0x9cbb]
0xb0e2f: mov rcx, rax
0xb0e32: mov al, byte ptr [rbp - 0xa899]
0xb0e38: cmp rcx, 0xb5
0xb0e3f: setb cl
0xb0e42: xor cl, dl
0xb0e44: xor cl, 0xff
0xb0e47: mov byte ptr [rbp - 0x9d3b], cl
0xb0e4d: or al, cl
0xb0e4f: mov byte ptr [rbp - 0xa881], al
0xb0e55: call F2
0xb0e5a: mov rdi, qword ptr [rbp - 0xa898]
0xb0e61: cmp rax, 0xb5
0xb0e67: setb al
0xb0e6a: mov byte ptr [rbp - 0x9cba], al
0xb0e70: call F2
0xb0e75: mov rdi, qword ptr [rbp - 0xa890]
0xb0e7c: mov dl, byte ptr [rbp - 0x9cba]
0xb0e82: mov rcx, rax
0xb0e85: mov al, byte ptr [rbp - 0xa881]
0xb0e8b: cmp rcx, 0xb5
0xb0e92: setb cl
0xb0e95: xor cl, dl
0xb0e97: xor cl, 0xff
0xb0e9a: mov byte ptr [rbp - 0x9d3a], cl
0xb0ea0: or al, cl
0xb0ea2: mov byte ptr [rbp - 0xa869], al
0xb0ea8: call F2
0xb0ead: mov rdi, qword ptr [rbp - 0xa880]
0xb0eb4: cmp rax, 0xb5
0xb0eba: setb al
0xb0ebd: mov byte ptr [rbp - 0x9cb9], al
0xb0ec3: call F2
0xb0ec8: mov rdi, qword ptr [rbp - 0xa878]
0xb0ecf: mov dl, byte ptr [rbp - 0x9cb9]
0xb0ed5: mov rcx, rax
0xb0ed8: mov al, byte ptr [rbp - 0xa869]
0xb0ede: cmp rcx, 0xb5
0xb0ee5: setb cl
0xb0ee8: xor cl, dl
0xb0eea: xor cl, 0xff
0xb0eed: mov byte ptr [rbp - 0x9d39], cl
0xb0ef3: or al, cl
0xb0ef5: mov byte ptr [rbp - 0xa851], al
0xb0efb: call F2
0xb0f00: mov rdi, qword ptr [rbp - 0xa868]
0xb0f07: cmp rax, 0xb5
0xb0f0d: setb al
0xb0f10: mov byte ptr [rbp - 0x9cb8], al
0xb0f16: call F2
0xb0f1b: mov rdi, qword ptr [rbp - 0xa860]
[... 11253 bytes of F0 omitted ...]
0xb3b17: and al, 1
0xb3b19: shl al, 1
0xb3b1b: or cl, al
0xb3b1d: mov al, byte ptr [rbp - 0x9cd7]
0xb3b23: and al, 1
0xb3b25: shl al, 2
0xb3b28: or cl, al
0xb3b2a: mov al, byte ptr [rbp - 0x9cd6]
0xb3b30: and al, 1
0xb3b32: shl al, 3
0xb3b35: or cl, al
0xb3b37: mov al, byte ptr [rbp - 0x9cd5]
0xb3b3d: and al, 1
0xb3b3f: shl al, 4
0xb3b42: or cl, al
0xb3b44: mov al, byte ptr [rbp - 0x9cd4]
0xb3b4a: and al, 1
0xb3b4c: shl al, 5
0xb3b4f: or cl, al
0xb3b51: mov al, byte ptr [rbp - 0x9cd3]
0xb3b57: and al, 1
0xb3b59: shl al, 6
0xb3b5c: or cl, al
0xb3b5e: mov al, byte ptr [rbp - 0x9cd2]
0xb3b64: and al, 1
0xb3b66: shl al, 7
0xb3b69: or cl, al
0xb3b6b: mov rax, qword ptr [rbp - 0x9c28]
0xb3b72: mov byte ptr [rax + 0xd], cl
0xb3b75: mov cl, byte ptr [rbp - 0x9cd1]
0xb3b7b: mov al, byte ptr [rbp - 0x9cd0]
0xb3b81: and cl, 1
0xb3b84: and al, 1
0xb3b86: shl al, 1
0xb3b88: or cl, al
0xb3b8a: mov al, byte ptr [rbp - 0x9ccf]
0xb3b90: and al, 1
0xb3b92: shl al, 2
0xb3b95: or cl, al
0xb3b97: mov al, byte ptr [rbp - 0x9cce]
0xb3b9d: and al, 1
0xb3b9f: shl al, 3
0xb3ba2: or cl, al
0xb3ba4: mov al, byte ptr [rbp - 0x9ccd]
0xb3baa: and al, 1
0xb3bac: shl al, 4
0xb3baf: or cl, al
0xb3bb1: mov al, byte ptr [rbp - 0x9ccc]
0xb3bb7: and al, 1
0xb3bb9: shl al, 5
0xb3bbc: or cl, al
0xb3bbe: mov al, byte ptr [rbp - 0x9ccb]
0xb3bc4: and al, 1
0xb3bc6: shl al, 6
0xb3bc9: or cl, al
0xb3bcb: mov al, byte ptr [rbp - 0x9cca]
0xb3bd1: and al, 1
0xb3bd3: shl al, 7
0xb3bd6: or cl, al
0xb3bd8: mov rax, qword ptr [rbp - 0x9c28]
0xb3bdf: mov byte ptr [rax + 0xe], cl
0xb3be2: mov cl, byte ptr [rbp - 0x9cc9]
0xb3be8: mov al, byte ptr [rbp - 0x9cc8]
0xb3bee: and cl, 1
0xb3bf1: and al, 1
0xb3bf3: shl al, 1
0xb3bf5: or cl, al
0xb3bf7: mov al, byte ptr [rbp - 0x9cc7]
0xb3bfd: and al, 1
0xb3bff: shl al, 2
0xb3c02: or cl, al
0xb3c04: mov al, byte ptr [rbp - 0x9cc6]
0xb3c0a: and al, 1
0xb3c0c: shl al, 3
0xb3c0f: or cl, al
0xb3c11: mov al, byte ptr [rbp - 0x9cc5]
0xb3c17: and al, 1
0xb3c19: shl al, 4
0xb3c1c: or cl, al
0xb3c1e: mov al, byte ptr [rbp - 0x9cc4]
0xb3c24: and al, 1
0xb3c26: shl al, 5
0xb3c29: or cl, al
0xb3c2b: mov al, byte ptr [rbp - 0x9cc3]
0xb3c31: and al, 1
0xb3c33: shl al, 6
0xb3c36: or cl, al
0xb3c38: mov al, byte ptr [rbp - 0x9cc2]
0xb3c3e: and al, 1
0xb3c40: shl al, 7
0xb3c43: or cl, al
0xb3c45: mov rax, qword ptr [rbp - 0x9c28]
0xb3c4c: mov byte ptr [rax + 0xf], cl
0xb3c4f: mov cl, byte ptr [rbp - 0x9cc1]
0xb3c55: mov al, byte ptr [rbp - 0x9cc0]
0xb3c5b: and cl, 1
0xb3c5e: and al, 1
0xb3c60: shl al, 1
0xb3c62: or cl, al
0xb3c64: mov al, byte ptr [rbp - 0x9cbf]
0xb3c6a: and al, 1
0xb3c6c: shl al, 2
0xb3c6f: or cl, al
0xb3c71: mov al, byte ptr [rbp - 0x9cbe]
0xb3c77: and al, 1
0xb3c79: shl al, 3
0xb3c7c: or cl, al
0xb3c7e: mov al, byte ptr [rbp - 0x9cbd]
0xb3c84: and al, 1
0xb3c86: shl al, 4
0xb3c89: or cl, al
0xb3c8b: mov al, byte ptr [rbp - 0x9cbc]
0xb3c91: and al, 1
0xb3c93: shl al, 5
0xb3c96: or cl, al
0xb3c98: mov al, byte ptr [rbp - 0x9cbb]
0xb3c9e: and al, 1
0xb3ca0: shl al, 6
0xb3ca3: or cl, al
0xb3ca5: mov al, byte ptr [rbp - 0x9cba]
0xb3cab: and al, 1
0xb3cad: shl al, 7
0xb3cb0: or cl, al
0xb3cb2: mov rax, qword ptr [rbp - 0x9c30]
0xb3cb9: mov byte ptr [rax], cl
0xb3cbb: mov cl, byte ptr [rbp - 0x9cb9]
0xb3cc1: mov al, byte ptr [rbp - 0x9cb8]
0xb3cc7: and cl, 1
0xb3cca: and al, 1
0xb3ccc: shl al, 1
0xb3cce: or cl, al
0xb3cd0: mov al, byte ptr [rbp - 0x9cb7]
0xb3cd6: and al, 1
0xb3cd8: shl al, 2
0xb3cdb: or cl, al
0xb3cdd: mov al, byte ptr [rbp - 0x9cb6]
0xb3ce3: and al, 1
0xb3ce5: shl al, 3
0xb3ce8: or cl, al
0xb3cea: mov al, byte ptr [rbp - 0x9cb5]
0xb3cf0: and al, 1
0xb3cf2: shl al, 4
0xb3cf5: or cl, al
0xb3cf7: mov al, byte ptr [rbp - 0x9cb4]
0xb3cfd: and al, 1
0xb3cff: shl al, 5
0xb3d02: or cl, al
0xb3d04: mov al, byte ptr [rbp - 0x9cb3]
0xb3d0a: and al, 1
0xb3d0c: shl al, 6
0xb3d0f: or cl, al
0xb3d11: mov al, byte ptr [rbp - 0x9cb2]
0xb3d17: and al, 1
0xb3d19: shl al, 7
0xb3d1c: or cl, al
0xb3d1e: mov rax, qword ptr [rbp - 0x9c30]
0xb3d25: mov byte ptr [rax + 1], cl
0xb3d28: mov cl, byte ptr [rbp - 0x9cb1]
0xb3d2e: mov al, byte ptr [rbp - 0x9cb0]
0xb3d34: and cl, 1
0xb3d37: and al, 1
0xb3d39: shl al, 1
0xb3d3b: or cl, al
0xb3d3d: mov al, byte ptr [rbp - 0x9caf]
0xb3d43: and al, 1
0xb3d45: shl al, 2
0xb3d48: or cl, al
0xb3d4a: mov al, byte ptr [rbp - 0x9cae]
0xb3d50: and al, 1
0xb3d52: shl al, 3
0xb3d55: or cl, al
0xb3d57: mov al, byte ptr [rbp - 0x9cad]
0xb3d5d: and al, 1
0xb3d5f: shl al, 4
0xb3d62: or cl, al
0xb3d64: mov al, byte ptr [rbp - 0x9cac]
0xb3d6a: and al, 1
0xb3d6c: shl al, 5
0xb3d6f: or cl, al
0xb3d71: mov al, byte ptr [rbp - 0x9cab]
0xb3d77: and al, 1
0xb3d79: shl al, 6
0xb3d7c: or cl, al
0xb3d7e: mov al, byte ptr [rbp - 0x9caa]
0xb3d84: and al, 1
0xb3d86: shl al, 7
0xb3d89: or cl, al
0xb3d8b: mov rax, qword ptr [rbp - 0x9c30]
0xb3d92: mov byte ptr [rax + 2], cl
0xb3d95: mov cl, byte ptr [rbp - 0x9ca9]
0xb3d9b: mov al, byte ptr [rbp - 0x9ca8]
0xb3da1: and cl, 1
0xb3da4: and al, 1
0xb3da6: shl al, 1
0xb3da8: or cl, al
0xb3daa: mov al, byte ptr [rbp - 0x9ca7]
0xb3db0: and al, 1
0xb3db2: shl al, 2
0xb3db5: or cl, al
0xb3db7: mov al, byte ptr [rbp - 0x9ca6]
0xb3dbd: and al, 1
0xb3dbf: shl al, 3
0xb3dc2: or cl, al
0xb3dc4: mov al, byte ptr [rbp - 0x9ca5]
0xb3dca: and al, 1
0xb3dcc: shl al, 4
0xb3dcf: or cl, al
0xb3dd1: mov al, byte ptr [rbp - 0x9ca4]
0xb3dd7: and al, 1
0xb3dd9: shl al, 5
0xb3ddc: or cl, al
0xb3dde: mov al, byte ptr [rbp - 0x9ca3]
0xb3de4: and al, 1
0xb3de6: shl al, 6
0xb3de9: or cl, al
0xb3deb: mov al, byte ptr [rbp - 0x9ca2]
0xb3df1: and al, 1
0xb3df3: shl al, 7
0xb3df6: or cl, al
0xb3df8: mov rax, qword ptr [rbp - 0x9c30]
0xb3dff: mov byte ptr [rax + 3], cl
0xb3e02: mov cl, byte ptr [rbp - 0x9ca1]
0xb3e08: mov al, byte ptr [rbp - 0x9ca0]
0xb3e0e: and cl, 1
0xb3e11: and al, 1
0xb3e13: shl al, 1
0xb3e15: or cl, al
0xb3e17: mov al, byte ptr [rbp - 0x9c9f]
0xb3e1d: and al, 1
0xb3e1f: shl al, 2
0xb3e22: or cl, al
0xb3e24: mov al, byte ptr [rbp - 0x9c9e]
0xb3e2a: and al, 1
0xb3e2c: shl al, 3
0xb3e2f: or cl, al
0xb3e31: mov al, byte ptr [rbp - 0x9c9d]
0xb3e37: and al, 1
0xb3e39: shl al, 4
0xb3e3c: or cl, al
0xb3e3e: mov al, byte ptr [rbp - 0x9c9c]
0xb3e44: and al, 1
0xb3e46: shl al, 5
0xb3e49: or cl, al
0xb3e4b: mov al, byte ptr [rbp - 0x9c9b]
0xb3e51: and al, 1
0xb3e53: shl al, 6
0xb3e56: or cl, al
0xb3e58: mov al, byte ptr [rbp - 0x9c9a]
0xb3e5e: and al, 1
0xb3e60: shl al, 7
0xb3e63: or cl, al
0xb3e65: mov rax, qword ptr [rbp - 0x9c30]
0xb3e6c: mov byte ptr [rax + 4], cl
0xb3e6f: mov cl, byte ptr [rbp - 0x9c99]
0xb3e75: mov al, byte ptr [rbp - 0x9c98]
0xb3e7b: and cl, 1
0xb3e7e: and al, 1
0xb3e80: shl al, 1
0xb3e82: or cl, al
0xb3e84: mov al, byte ptr [rbp - 0x9c97]
0xb3e8a: and al, 1
0xb3e8c: shl al, 2
0xb3e8f: or cl, al
0xb3e91: mov al, byte ptr [rbp - 0x9c96]
0xb3e97: and al, 1
0xb3e99: shl al, 3
0xb3e9c: or cl, al
0xb3e9e: mov al, byte ptr [rbp - 0x9c95]
0xb3ea4: and al, 1
0xb3ea6: shl al, 4
0xb3ea9: or cl, al
0xb3eab: mov al, byte ptr [rbp - 0x9c94]
0xb3eb1: and al, 1
0xb3eb3: shl al, 5
0xb3eb6: or cl, al
0xb3eb8: mov al, byte ptr [rbp - 0x9c93]
0xb3ebe: and al, 1
0xb3ec0: shl al, 6
0xb3ec3: or cl, al
0xb3ec5: mov al, byte ptr [rbp - 0x9c92]
0xb3ecb: and al, 1
0xb3ecd: shl al, 7
0xb3ed0: or cl, al
0xb3ed2: mov rax, qword ptr [rbp - 0x9c30]
0xb3ed9: mov byte ptr [rax + 5], cl
0xb3edc: mov cl, byte ptr [rbp - 0x9c91]
0xb3ee2: mov al, byte ptr [rbp - 0x9c90]
0xb3ee8: and cl, 1
0xb3eeb: and al, 1
0xb3eed: shl al, 1
0xb3eef: or cl, al
0xb3ef1: mov al, byte ptr [rbp - 0x9c8f]
0xb3ef7: and al, 1
0xb3ef9: shl al, 2
0xb3efc: or cl, al
0xb3efe: mov al, byte ptr [rbp - 0x9c8e]
0xb3f04: and al, 1
0xb3f06: shl al, 3
0xb3f09: or cl, al
0xb3f0b: mov al, byte ptr [rbp - 0x9c8d]
0xb3f11: and al, 1
0xb3f13: shl al, 4
0xb3f16: or cl, al
0xb3f18: mov al, byte ptr [rbp - 0x9c8c]
0xb3f1e: and al, 1
0xb3f20: shl al, 5
0xb3f23: or cl, al
0xb3f25: mov al, byte ptr [rbp - 0x9c8b]
0xb3f2b: and al, 1
0xb3f2d: shl al, 6
0xb3f30: or cl, al
0xb3f32: mov al, byte ptr [rbp - 0x9c8a]
0xb3f38: and al, 1
0xb3f3a: shl al, 7
0xb3f3d: or cl, al
0xb3f3f: mov rax, qword ptr [rbp - 0x9c30]
0xb3f46: mov byte ptr [rax + 6], cl
0xb3f49: mov cl, byte ptr [rbp - 0x9c89]
0xb3f4f: mov al, byte ptr [rbp - 0x9c88]
0xb3f55: and cl, 1
0xb3f58: and al, 1
0xb3f5a: shl al, 1
0xb3f5c: or cl, al
0xb3f5e: mov al, byte ptr [rbp - 0x9c87]
0xb3f64: and al, 1
0xb3f66: shl al, 2
0xb3f69: or cl, al
0xb3f6b: mov al, byte ptr [rbp - 0x9c86]
0xb3f71: and al, 1
0xb3f73: shl al, 3
0xb3f76: or cl, al
0xb3f78: mov al, byte ptr [rbp - 0x9c85]
0xb3f7e: and al, 1
0xb3f80: shl al, 4
0xb3f83: or cl, al
0xb3f85: mov al, byte ptr [rbp - 0x9c84]
0xb3f8b: and al, 1
0xb3f8d: shl al, 5
0xb3f90: or cl, al
0xb3f92: mov al, byte ptr [rbp - 0x9c83]
0xb3f98: and al, 1
0xb3f9a: shl al, 6
0xb3f9d: or cl, al
0xb3f9f: mov al, byte ptr [rbp - 0x9c82]
0xb3fa5: and al, 1
0xb3fa7: shl al, 7
0xb3faa: or cl, al
0xb3fac: mov rax, qword ptr [rbp - 0x9c30]
0xb3fb3: mov byte ptr [rax + 7], cl
0xb3fb6: mov cl, byte ptr [rbp - 0x9c81]
0xb3fbc: mov al, byte ptr [rbp - 0x9c80]
0xb3fc2: and cl, 1
0xb3fc5: and al, 1
0xb3fc7: shl al, 1
0xb3fc9: or cl, al
0xb3fcb: mov al, byte ptr [rbp - 0x9c7f]
0xb3fd1: and al, 1
0xb3fd3: shl al, 2
0xb3fd6: or cl, al
0xb3fd8: mov al, byte ptr [rbp - 0x9c7e]
0xb3fde: and al, 1
0xb3fe0: shl al, 3
0xb3fe3: or cl, al
0xb3fe5: mov al, byte ptr [rbp - 0x9c7d]
0xb3feb: and al, 1
0xb3fed: shl al, 4
0xb3ff0: or cl, al
0xb3ff2: mov al, byte ptr [rbp - 0x9c7c]
0xb3ff8: and al, 1
0xb3ffa: shl al, 5
0xb3ffd: or cl, al
0xb3fff: mov al, byte ptr [rbp - 0x9c7b]
0xb4005: and al, 1
0xb4007: shl al, 6
0xb400a: or cl, al
0xb400c: mov al, byte ptr [rbp - 0x9c7a]
0xb4012: and al, 1
0xb4014: shl al, 7
0xb4017: or cl, al
0xb4019: mov rax, qword ptr [rbp - 0x9c30]
0xb4020: mov byte ptr [rax + 8], cl
0xb4023: mov cl, byte ptr [rbp - 0x9c79]
0xb4029: mov al, byte ptr [rbp - 0x9c78]
0xb402f: and cl, 1
0xb4032: and al, 1
0xb4034: shl al, 1
0xb4036: or cl, al
0xb4038: mov al, byte ptr [rbp - 0x9c77]
0xb403e: and al, 1
0xb4040: shl al, 2
0xb4043: or cl, al
0xb4045: mov al, byte ptr [rbp - 0x9c76]
0xb404b: and al, 1
0xb404d: shl al, 3
0xb4050: or cl, al
0xb4052: mov al, byte ptr [rbp - 0x9c75]
0xb4058: and al, 1
0xb405a: shl al, 4
0xb405d: or cl, al
0xb405f: mov al, byte ptr [rbp - 0x9c74]
0xb4065: and al, 1
0xb4067: shl al, 5
0xb406a: or cl, al
0xb406c: mov al, byte ptr [rbp - 0x9c73]
0xb4072: and al, 1
0xb4074: shl al, 6
0xb4077: or cl, al
0xb4079: mov al, byte ptr [rbp - 0x9c72]
0xb407f: and al, 1
0xb4081: shl al, 7
0xb4084: or cl, al
0xb4086: mov rax, qword ptr [rbp - 0x9c30]
0xb408d: mov byte ptr [rax + 9], cl
0xb4090: mov cl, byte ptr [rbp - 0x9c71]
0xb4096: mov al, byte ptr [rbp - 0x9c70]
0xb409c: and cl, 1
0xb409f: and al, 1
0xb40a1: shl al, 1
0xb40a3: or cl, al
0xb40a5: mov al, byte ptr [rbp - 0x9c6f]
0xb40ab: and al, 1
0xb40ad: shl al, 2
0xb40b0: or cl, al
0xb40b2: mov al, byte ptr [rbp - 0x9c6e]
0xb40b8: and al, 1
0xb40ba: shl al, 3
0xb40bd: or cl, al
0xb40bf: mov al, byte ptr [rbp - 0x9c6d]
0xb40c5: and al, 1
0xb40c7: shl al, 4
0xb40ca: or cl, al
0xb40cc: mov al, byte ptr [rbp - 0x9c6c]
0xb40d2: and al, 1
0xb40d4: shl al, 5
0xb40d7: or cl, al
0xb40d9: mov al, byte ptr [rbp - 0x9c6b]
0xb40df: and al, 1
0xb40e1: shl al, 6
0xb40e4: or cl, al
0xb40e6: mov al, byte ptr [rbp - 0x9c6a]
0xb40ec: and al, 1
0xb40ee: shl al, 7
0xb40f1: or cl, al
0xb40f3: mov rax, qword ptr [rbp - 0x9c30]
0xb40fa: mov byte ptr [rax + 0xa], cl
0xb40fd: mov cl, byte ptr [rbp - 0x9c69]
0xb4103: mov al, byte ptr [rbp - 0x9c68]
0xb4109: and cl, 1
0xb410c: and al, 1
0xb410e: shl al, 1
0xb4110: or cl, al
0xb4112: mov al, byte ptr [rbp - 0x9c67]
0xb4118: and al, 1
0xb411a: shl al, 2
0xb411d: or cl, al
0xb411f: mov al, byte ptr [rbp - 0x9c66]
0xb4125: and al, 1
0xb4127: shl al, 3
0xb412a: or cl, al
0xb412c: mov al, byte ptr [rbp - 0x9c65]
0xb4132: and al, 1
0xb4134: shl al, 4
0xb4137: or cl, al
0xb4139: mov al, byte ptr [rbp - 0x9c64]
0xb413f: and al, 1
0xb4141: shl al, 5
0xb4144: or cl, al
0xb4146: mov al, byte ptr [rbp - 0x9c63]
0xb414c: and al, 1
0xb414e: shl al, 6
0xb4151: or cl, al
0xb4153: mov al, byte ptr [rbp - 0x9c62]
0xb4159: and al, 1
0xb415b: shl al, 7
0xb415e: or cl, al
0xb4160: mov rax, qword ptr [rbp - 0x9c30]
0xb4167: mov byte ptr [rax + 0xb], cl
0xb416a: mov cl, byte ptr [rbp - 0x9c61]
0xb4170: mov al, byte ptr [rbp - 0x9c60]
0xb4176: and cl, 1
0xb4179: and al, 1
0xb417b: shl al, 1
0xb417d: or cl, al
0xb417f: mov al, byte ptr [rbp - 0x9c5f]
0xb4185: and al, 1
0xb4187: shl al, 2
0xb418a: or cl, al
0xb418c: mov al, byte ptr [rbp - 0x9c5e]
0xb4192: and al, 1
0xb4194: shl al, 3
0xb4197: or cl, al
0xb4199: mov al, byte ptr [rbp - 0x9c5d]
0xb419f: and al, 1
0xb41a1: shl al, 4
0xb41a4: or cl, al
0xb41a6: mov al, byte ptr [rbp - 0x9c5c]
0xb41ac: and al, 1
0xb41ae: shl al, 5
0xb41b1: or cl, al
0xb41b3: mov al, byte ptr [rbp - 0x9c5b]
0xb41b9: and al, 1
0xb41bb: shl al, 6
0xb41be: or cl, al
0xb41c0: mov al, byte ptr [rbp - 0x9c5a]
0xb41c6: and al, 1
0xb41c8: shl al, 7
0xb41cb: or cl, al
0xb41cd: mov rax, qword ptr [rbp - 0x9c30]
0xb41d4: mov byte ptr [rax + 0xc], cl
0xb41d7: mov cl, byte ptr [rbp - 0x9c59]
0xb41dd: mov al, byte ptr [rbp - 0x9c58]
0xb41e3: and cl, 1
0xb41e6: and al, 1
0xb41e8: shl al, 1
0xb41ea: or cl, al
0xb41ec: mov al, byte ptr [rbp - 0x9c57]
0xb41f2: and al, 1
0xb41f4: shl al, 2
0xb41f7: or cl, al
0xb41f9: mov al, byte ptr [rbp - 0x9c56]
0xb41ff: and al, 1
0xb4201: shl al, 3
0xb4204: or cl, al
0xb4206: mov al, byte ptr [rbp - 0x9c55]
0xb420c: and al, 1
0xb420e: shl al, 4
0xb4211: or cl, al
0xb4213: mov al, byte ptr [rbp - 0x9c54]
0xb4219: and al, 1
0xb421b: shl al, 5
0xb421e: or cl, al
0xb4220: mov al, byte ptr [rbp - 0x9c53]
0xb4226: and al, 1
0xb4228: shl al, 6
0xb422b: or cl, al
0xb422d: mov al, byte ptr [rbp - 0x9c52]
0xb4233: and al, 1
0xb4235: shl al, 7
0xb4238: or cl, al
0xb423a: mov rax, qword ptr [rbp - 0x9c30]
0xb4241: mov byte ptr [rax + 0xd], cl
0xb4244: mov cl, byte ptr [rbp - 0x9c51]
0xb424a: mov al, byte ptr [rbp - 0x9c50]
0xb4250: and r14b, 1
0xb4254: and al, 1
0xb4256: shl al, 1
0xb4258: or r14b, al
0xb425b: mov al, byte ptr [rbp - 0x9c4f]
0xb4261: and al, 1
0xb4263: shl al, 2
0xb4266: or r14b, al
0xb4269: mov al, byte ptr [rbp - 0x9c4e]
0xb426f: and al, 1
0xb4271: shl al, 3
0xb4274: or r14b, al
0xb4277: mov al, byte ptr [rbp - 0x9c4d]
0xb427d: and cl, 1
0xb4280: shl cl, 4
0xb4283: or r14b, cl
0xb4286: mov rcx, qword ptr [rbp - 0x9c30]
0xb428d: and r13b, 1
0xb4291: shl r13b, 5
0xb4295: or r14b, r13b
0xb4298: and r12b, 1
0xb429c: shl r12b, 6
0xb42a0: or r14b, r12b
0xb42a3: and r15b, 1
0xb42a7: shl r15b, 7
0xb42ab: or r14b, r15b
0xb42ae: mov byte ptr [rcx + 0xe], r14b
0xb42b2: and dl, 1
0xb42b5: and bl, 1
0xb42b8: shl bl, 1
0xb42ba: or dl, bl
0xb42bc: and r11b, 1
0xb42c0: shl r11b, 2
0xb42c4: or dl, r11b
0xb42c7: and r10b, 1
0xb42cb: shl r10b, 3
0xb42cf: or dl, r10b
0xb42d2: and r9b, 1
0xb42d6: shl r9b, 4
0xb42da: or dl, r9b
0xb42dd: and r8b, 1
0xb42e1: shl r8b, 5
0xb42e5: or dl, r8b
0xb42e8: and dil, 1
0xb42ec: shl dil, 6
0xb42f0: or dl, dil
0xb42f3: and sil, 1
0xb42f7: shl sil, 7
0xb42fb: or dl, sil
0xb42fe: mov byte ptr [rcx + 0xf], dl
0xb4301: and al, 1
0xb4303: movzx eax, al
0xb4306: lea rsp, [rbp - 0x28]
0xb430a: pop rbx
0xb430b: pop r12
0xb430d: pop r13
0xb430f: pop r14
0xb4311: pop r15
0xb4313: pop rbp
0xb4314: ret

== F1  start 0xb4330  length 80 bytes ==
0xb4330: mov rcx, 0x3a99
0xb4337: mov rax, 0x5427
0xb433e: mov rdx, 0x967
0xb4345: div cx
0xb4348: div cx
0xb434b: div cx
0xb434e: div cx
0xb4351: div cx
0xb4354: div cx
0xb4357: div cx
0xb435a: div cx
0xb435d: div cx
0xb4360: div cx
0xb4363: div cx
0xb4366: div cx
0xb4369: div cx
0xb436c: div cx
0xb436f: div cx
0xb4372: div cx
0xb4375: add qword ptr [rsp], rdx
0xb4379: ret
0xb437a: nop word ptr [rax + rax]

== F2  start 0xb4390  length 40 bytes ==
0xb4390: rdtscp
0xb4393: shl rdx, 0x20
0xb4397: mov rsi, rdx
0xb439a: or esi, eax
0xb439c: mov al, byte ptr [rdi]
0xb439e: rdtscp
0xb43a1: shl rdx, 0x20
0xb43a5: or edx, eax
0xb43a7: sub rdx, rsi
0xb43aa: mov rdi, rdx
0xb43ad: mov qword ptr [rsp - 8], rdi
0xb43b2: mov rax, qword ptr [rsp - 8]
0xb43b7: ret

== F3  start 0xb43d0  length 596 bytes ==
0xb43d0: push rbx
0xb43d1: mov rbx, r9
0xb43d4: mov r11, r8
0xb43d7: mov r9, rcx
0xb43da: mov r8, rdx
0xb43dd: call F1
0xb43e2: movzx rdi, byte ptr [rdi]
0xb43e6: movzx rsi, byte ptr [rsi]
0xb43ea: movzx r8, byte ptr [r8]
0xb43ee: movzx r9, byte ptr [r9]
0xb43f2: lea r10, [rbx + rdi]
0xb43f6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb43fe: lea r10, [rbx + rsi]
0xb4402: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb440a: lea r10, [r11 + rdi]
0xb440e: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4416: lea r10, [r11 + rsi]
0xb441a: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4422: nop   [repeated 512 times]
0xb4622: pop rbx
0xb4623: ret

== F4  start 0xb4640  length 694 bytes ==
0xb4640: push r15
0xb4642: push r14
0xb4644: push rbx
0xb4645: mov rbx, r9
0xb4648: mov r11, r8
0xb464b: mov r9, rcx
0xb464e: mov r8, rdx
0xb4651: mov r15, qword ptr [rsp + 0x28]
0xb4656: mov r14, qword ptr [rsp + 0x20]
0xb465b: call F1
0xb4660: movzx rdi, byte ptr [rdi]
0xb4664: movzx rsi, byte ptr [rsi]
0xb4668: movzx r8, byte ptr [r8]
0xb466c: movzx r9, byte ptr [r9]
0xb4670: movzx r11, byte ptr [r11]
0xb4674: movzx rbx, byte ptr [rbx]
0xb4678: lea r10, [r15 + rdi]
0xb467c: add r10, r11
0xb467f: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4687: lea r10, [r15 + rdi]
0xb468b: add r10, rbx
0xb468e: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4696: lea r10, [r15 + rsi]
0xb469a: add r10, rbx
0xb469d: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb46a5: lea r10, [r15 + rsi]
0xb46a9: add r10, r11
0xb46ac: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb46b4: lea r10, [r14 + rdi]
0xb46b8: add r10, rbx
0xb46bb: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb46c3: lea r10, [r14 + rdi]
0xb46c7: add r10, r11
0xb46ca: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb46d2: lea r10, [r14 + rsi]
0xb46d6: add r10, r11
0xb46d9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb46e1: lea r10, [r14 + rsi]
0xb46e5: add r10, rbx
0xb46e8: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb46f0: nop   [repeated 512 times]
0xb48f0: pop rbx
0xb48f1: pop r14
0xb48f3: pop r15
0xb48f5: ret

== F5  start 0xb4910  length 896 bytes ==
0xb4910: push r15
0xb4912: push r14
0xb4914: push r13
0xb4916: push r12
0xb4918: push rbx
0xb4919: mov rbx, r9
0xb491c: mov r11, r8
0xb491f: mov r9, rcx
0xb4922: mov r8, rdx
0xb4925: mov r13, qword ptr [rsp + 0x48]
0xb492a: mov r12, qword ptr [rsp + 0x40]
0xb492f: mov r15, qword ptr [rsp + 0x38]
0xb4934: mov r14, qword ptr [rsp + 0x30]
0xb4939: call F1
0xb493e: movzx rdi, byte ptr [rdi]
0xb4942: movzx rsi, byte ptr [rsi]
0xb4946: movzx r8, byte ptr [r8]
0xb494a: movzx r9, byte ptr [r9]
0xb494e: movzx r11, byte ptr [r11]
0xb4952: movzx rbx, byte ptr [rbx]
0xb4956: movzx r14, byte ptr [r14]
0xb495a: movzx r15, byte ptr [r15]
0xb495e: lea r10, [r13 + rdi]
0xb4963: add r10, r11
0xb4966: add r10, r14
0xb4969: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4971: lea r10, [r13 + rdi]
0xb4976: add r10, rbx
0xb4979: add r10, r15
0xb497c: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4984: lea r10, [r13 + rdi]
0xb4989: add r10, r11
0xb498c: add r10, r15
0xb498f: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4997: lea r10, [r13 + rdi]
0xb499c: add r10, rbx
0xb499f: add r10, r14
0xb49a2: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb49aa: lea r10, [r13 + rsi]
0xb49af: add r10, r11
0xb49b2: add r10, r15
0xb49b5: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb49bd: lea r10, [r13 + rsi]
0xb49c2: add r10, rbx
0xb49c5: add r10, r14
0xb49c8: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb49d0: lea r10, [r13 + rsi]
0xb49d5: add r10, r11
0xb49d8: add r10, r14
0xb49db: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb49e3: lea r10, [r13 + rsi]
0xb49e8: add r10, rbx
0xb49eb: add r10, r15
0xb49ee: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb49f6: lea r10, [r12 + rdi]
0xb49fa: add r10, r11
0xb49fd: add r10, r15
0xb4a00: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4a08: lea r10, [r12 + rdi]
0xb4a0c: add r10, rbx
0xb4a0f: add r10, r14
0xb4a12: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4a1a: lea r10, [r12 + rdi]
0xb4a1e: add r10, r11
0xb4a21: add r10, r14
0xb4a24: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4a2c: lea r10, [r12 + rdi]
0xb4a30: add r10, rbx
0xb4a33: add r10, r15
0xb4a36: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4a3e: lea r10, [r12 + rsi]
0xb4a42: add r10, r11
0xb4a45: add r10, r14
0xb4a48: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4a50: lea r10, [r12 + rsi]
0xb4a54: add r10, rbx
0xb4a57: add r10, r15
0xb4a5a: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb4a62: lea r10, [r12 + rsi]
0xb4a66: add r10, r11
0xb4a69: add r10, r15
0xb4a6c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4a74: lea r10, [r12 + rsi]
0xb4a78: add r10, rbx
0xb4a7b: add r10, r14
0xb4a7e: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb4a86: nop   [repeated 512 times]
0xb4c86: pop rbx
0xb4c87: pop r12
0xb4c89: pop r13
0xb4c8b: pop r14
0xb4c8d: pop r15
0xb4c8f: ret

== F6  start 0xb4ca0  length 606 bytes ==
0xb4ca0: push r15
0xb4ca2: push r14
0xb4ca4: push rbx
0xb4ca5: mov rbx, r9
0xb4ca8: mov r11, r8
0xb4cab: mov r9, rcx
0xb4cae: mov r8, rdx
0xb4cb1: mov r15, qword ptr [rsp + 0x28]
0xb4cb6: mov r14, qword ptr [rsp + 0x20]
0xb4cbb: call F1
0xb4cc0: movzx rdi, byte ptr [rdi]
0xb4cc4: movzx rsi, byte ptr [rsi]
0xb4cc8: mov r10b, byte ptr [r9 + rsi + 0x100]
0xb4cd0: mov r10b, byte ptr [r8 + rdi + 0x100]
0xb4cd8: mov r10b, byte ptr [rbx + rsi + 0x100]
0xb4ce0: mov r10b, byte ptr [r11 + rdi + 0x100]
0xb4ce8: mov r10b, byte ptr [r15 + rsi + 0x100]
0xb4cf0: mov r10b, byte ptr [r14 + rdi + 0x100]
0xb4cf8: nop   [repeated 512 times]
0xb4ef8: pop rbx
0xb4ef9: pop r14
0xb4efb: pop r15
0xb4efd: ret

== F7  start 0xb4f10  length 572 bytes ==
0xb4f10: push rbx
0xb4f11: mov rbx, r9
0xb4f14: mov r11, r8
0xb4f17: mov r9, rcx
0xb4f1a: mov r8, rdx
0xb4f1d: call F1
0xb4f22: movzx rdi, byte ptr [rdi]
0xb4f26: movzx rsi, byte ptr [rsi]
0xb4f2a: mov r10b, byte ptr [r9 + rsi + 0x100]
0xb4f32: mov r10b, byte ptr [r8 + rdi + 0x100]
0xb4f3a: mov r10b, byte ptr [rbx + rsi + 0x100]
0xb4f42: mov r10b, byte ptr [r11 + rdi + 0x100]
0xb4f4a: nop   [repeated 512 times]
0xb514a: pop rbx
0xb514b: ret

== F8  start 0xb5160  length 694 bytes ==
0xb5160: push r15
0xb5162: push r14
0xb5164: push rbx
0xb5165: mov rbx, r9
0xb5168: mov r11, r8
0xb516b: mov r9, rcx
0xb516e: mov r8, rdx
0xb5171: mov r15, qword ptr [rsp + 0x28]
0xb5176: mov r14, qword ptr [rsp + 0x20]
0xb517b: call F1
0xb5180: movzx rdi, byte ptr [rdi]
0xb5184: movzx rsi, byte ptr [rsi]
0xb5188: movzx r8, byte ptr [r8]
0xb518c: movzx r9, byte ptr [r9]
0xb5190: movzx r11, byte ptr [r11]
0xb5194: movzx rbx, byte ptr [rbx]
0xb5198: lea r10, [r15 + rdi]
0xb519c: add r10, rbx
0xb519f: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb51a7: lea r10, [r15 + rdi]
0xb51ab: add r10, r11
0xb51ae: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb51b6: lea r10, [r15 + rsi]
0xb51ba: add r10, r11
0xb51bd: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb51c5: lea r10, [r15 + rsi]
0xb51c9: add r10, rbx
0xb51cc: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb51d4: lea r10, [r14 + rdi]
0xb51d8: add r10, r11
0xb51db: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb51e3: lea r10, [r14 + rdi]
0xb51e7: add r10, rbx
0xb51ea: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb51f2: lea r10, [r14 + rsi]
0xb51f6: add r10, rbx
0xb51f9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5201: lea r10, [r14 + rsi]
0xb5205: add r10, r11
0xb5208: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5210: nop   [repeated 512 times]
0xb5410: pop rbx
0xb5411: pop r14
0xb5413: pop r15
0xb5415: ret

== F9  start 0xb5430  length 642 bytes ==
0xb5430: push r15
0xb5432: push r14
0xb5434: push r13
0xb5436: push r12
0xb5438: push rbx
0xb5439: mov rbx, r9
0xb543c: mov r11, r8
0xb543f: mov r9, rcx
0xb5442: mov r8, rdx
0xb5445: mov r13, qword ptr [rsp + 0x48]
0xb544a: mov r12, qword ptr [rsp + 0x40]
0xb544f: mov r15, qword ptr [rsp + 0x38]
0xb5454: mov r14, qword ptr [rsp + 0x30]
0xb5459: call F1
0xb545e: movzx rdi, byte ptr [rdi]
0xb5462: movzx rsi, byte ptr [rsi]
0xb5466: movzx r8, byte ptr [r8]
0xb546a: movzx r9, byte ptr [r9]
0xb546e: movzx r11, byte ptr [r11]
0xb5472: movzx r14, byte ptr [r14]
0xb5476: lea r10, [r13 + rdi]
0xb547b: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5483: lea r10, [r13 + rsi]
0xb5488: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5490: lea r10, [r12 + rdi]
0xb5494: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb549c: lea r10, [r12 + rsi]
0xb54a0: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb54a8: nop   [repeated 512 times]
0xb56a8: pop rbx
0xb56a9: pop r12
0xb56ab: pop r13
0xb56ad: pop r14
0xb56af: pop r15
0xb56b1: ret

== F10  start 0xb56d0  length 896 bytes ==
0xb56d0: push r15
0xb56d2: push r14
0xb56d4: push r13
0xb56d6: push r12
0xb56d8: push rbx
0xb56d9: mov rbx, r9
0xb56dc: mov r11, r8
0xb56df: mov r9, rcx
0xb56e2: mov r8, rdx
0xb56e5: mov r13, qword ptr [rsp + 0x48]
0xb56ea: mov r12, qword ptr [rsp + 0x40]
0xb56ef: mov r15, qword ptr [rsp + 0x38]
0xb56f4: mov r14, qword ptr [rsp + 0x30]
0xb56f9: call F1
0xb56fe: movzx rdi, byte ptr [rdi]
0xb5702: movzx rsi, byte ptr [rsi]
0xb5706: movzx r8, byte ptr [r8]
0xb570a: movzx r9, byte ptr [r9]
0xb570e: movzx r11, byte ptr [r11]
0xb5712: movzx rbx, byte ptr [rbx]
0xb5716: movzx r14, byte ptr [r14]
0xb571a: movzx r15, byte ptr [r15]
0xb571e: lea r10, [r13 + rdi]
0xb5723: add r10, r11
0xb5726: add r10, r15
0xb5729: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5731: lea r10, [r13 + rdi]
0xb5736: add r10, rbx
0xb5739: add r10, r14
0xb573c: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5744: lea r10, [r13 + rdi]
0xb5749: add r10, r11
0xb574c: add r10, r14
0xb574f: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5757: lea r10, [r13 + rdi]
0xb575c: add r10, rbx
0xb575f: add r10, r15
0xb5762: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb576a: lea r10, [r13 + rsi]
0xb576f: add r10, r11
0xb5772: add r10, r14
0xb5775: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb577d: lea r10, [r13 + rsi]
0xb5782: add r10, rbx
0xb5785: add r10, r15
0xb5788: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5790: lea r10, [r13 + rsi]
0xb5795: add r10, r11
0xb5798: add r10, r15
0xb579b: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb57a3: lea r10, [r13 + rsi]
0xb57a8: add r10, rbx
0xb57ab: add r10, r14
0xb57ae: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb57b6: lea r10, [r12 + rdi]
0xb57ba: add r10, r11
0xb57bd: add r10, r14
0xb57c0: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb57c8: lea r10, [r12 + rdi]
0xb57cc: add r10, rbx
0xb57cf: add r10, r15
0xb57d2: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb57da: lea r10, [r12 + rdi]
0xb57de: add r10, r11
0xb57e1: add r10, r15
0xb57e4: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb57ec: lea r10, [r12 + rdi]
0xb57f0: add r10, rbx
0xb57f3: add r10, r14
0xb57f6: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb57fe: lea r10, [r12 + rsi]
0xb5802: add r10, r11
0xb5805: add r10, r15
0xb5808: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5810: lea r10, [r12 + rsi]
0xb5814: add r10, rbx
0xb5817: add r10, r14
0xb581a: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5822: lea r10, [r12 + rsi]
0xb5826: add r10, r11
0xb5829: add r10, r14
0xb582c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5834: lea r10, [r12 + rsi]
0xb5838: add r10, rbx
0xb583b: add r10, r15
0xb583e: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5846: nop   [repeated 512 times]
0xb5a46: pop rbx
0xb5a47: pop r12
0xb5a49: pop r13
0xb5a4b: pop r14
0xb5a4d: pop r15
0xb5a4f: ret

== F11  start 0xb5a60  length 642 bytes ==
0xb5a60: push r15
0xb5a62: push r14
0xb5a64: push r13
0xb5a66: push r12
0xb5a68: push rbx
0xb5a69: mov rbx, r9
0xb5a6c: mov r11, r8
0xb5a6f: mov r9, rcx
0xb5a72: mov r8, rdx
0xb5a75: mov r13, qword ptr [rsp + 0x48]
0xb5a7a: mov r12, qword ptr [rsp + 0x40]
0xb5a7f: mov r15, qword ptr [rsp + 0x38]
0xb5a84: mov r14, qword ptr [rsp + 0x30]
0xb5a89: call F1
0xb5a8e: movzx rdi, byte ptr [rdi]
0xb5a92: movzx rsi, byte ptr [rsi]
0xb5a96: movzx r8, byte ptr [r8]
0xb5a9a: movzx r9, byte ptr [r9]
0xb5a9e: movzx r11, byte ptr [r11]
0xb5aa2: movzx r14, byte ptr [r14]
0xb5aa6: lea r10, [r13 + rdi]
0xb5aab: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5ab3: lea r10, [r13 + rsi]
0xb5ab8: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5ac0: lea r10, [r12 + rdi]
0xb5ac4: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5acc: lea r10, [r12 + rsi]
0xb5ad0: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5ad8: nop   [repeated 512 times]
0xb5cd8: pop rbx
0xb5cd9: pop r12
0xb5cdb: pop r13
0xb5cdd: pop r14
0xb5cdf: pop r15
0xb5ce1: ret

== F12  start 0xb5d00  length 596 bytes ==
0xb5d00: push rbx
0xb5d01: mov rbx, r9
0xb5d04: mov r11, r8
0xb5d07: mov r9, rcx
0xb5d0a: mov r8, rdx
0xb5d0d: call F1
0xb5d12: movzx rdi, byte ptr [rdi]
0xb5d16: movzx rsi, byte ptr [rsi]
0xb5d1a: movzx r8, byte ptr [r8]
0xb5d1e: movzx r9, byte ptr [r9]
0xb5d22: lea r10, [rbx + rdi]
0xb5d26: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5d2e: lea r10, [rbx + rsi]
0xb5d32: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5d3a: lea r10, [r11 + rdi]
0xb5d3e: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5d46: lea r10, [r11 + rsi]
0xb5d4a: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5d52: nop   [repeated 512 times]
0xb5f52: pop rbx
0xb5f53: ret

== F13  start 0xb5f70  length 736 bytes ==
0xb5f70: push r15
0xb5f72: push r14
0xb5f74: push r13
0xb5f76: push r12
0xb5f78: push rbx
0xb5f79: mov rbx, r9
0xb5f7c: mov r11, r8
0xb5f7f: mov r9, rcx
0xb5f82: mov r8, rdx
0xb5f85: mov r13, qword ptr [rsp + 0x48]
0xb5f8a: mov r12, qword ptr [rsp + 0x40]
0xb5f8f: mov r15, qword ptr [rsp + 0x38]
0xb5f94: mov r14, qword ptr [rsp + 0x30]
0xb5f99: call F1
0xb5f9e: movzx rdi, byte ptr [rdi]
0xb5fa2: movzx rsi, byte ptr [rsi]
0xb5fa6: movzx r8, byte ptr [r8]
0xb5faa: movzx r9, byte ptr [r9]
0xb5fae: movzx r11, byte ptr [r11]
0xb5fb2: movzx rbx, byte ptr [rbx]
0xb5fb6: movzx r14, byte ptr [r14]
0xb5fba: movzx r15, byte ptr [r15]
0xb5fbe: lea r10, [r13 + rdi]
0xb5fc3: add r10, rbx
0xb5fc6: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb5fce: lea r10, [r13 + rsi]
0xb5fd3: add r10, r15
0xb5fd6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb5fde: lea r10, [r13 + rsi]
0xb5fe3: add r10, r11
0xb5fe6: add r10, r14
0xb5fe9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb5ff1: lea r10, [r13 + rsi]
0xb5ff6: add r10, r15
0xb5ff9: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6001: lea r10, [r12 + r8]
0xb6005: add r10, r15
0xb6008: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6010: lea r10, [r12 + r8]
0xb6014: add r10, r14
0xb6017: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb601f: lea r10, [r12 + rdi]
0xb6023: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb602b: lea r10, [r12 + rdi]
0xb602f: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb6037: lea r10, [r12 + rsi]
0xb603b: add r10, r14
0xb603e: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6046: nop   [repeated 512 times]
0xb6246: pop rbx
0xb6247: pop r12
0xb6249: pop r13
0xb624b: pop r14
0xb624d: pop r15
0xb624f: ret

== F14  start 0xb6260  length 576 bytes ==
0xb6260: push rbx
0xb6261: mov rbx, r9
0xb6264: mov r11, r8
0xb6267: mov r9, rcx
0xb626a: mov r8, rdx
0xb626d: call F1
0xb6272: movzx rdi, byte ptr [rdi]
0xb6276: movzx rsi, byte ptr [rsi]
0xb627a: movzx r8, byte ptr [r8]
0xb627e: movzx r9, byte ptr [r9]
0xb6282: lea r10, [rbx + rdi]
0xb6286: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb628e: mov r10b, byte ptr [r11 + r9 + 0x100]
0xb6296: mov r10b, byte ptr [r11 + rsi + 0x100]
0xb629e: nop   [repeated 512 times]
0xb649e: pop rbx
0xb649f: ret

== F15  start 0xb64b0  length 730 bytes ==
0xb64b0: push r15
0xb64b2: push r14
0xb64b4: push r13
0xb64b6: push r12
0xb64b8: push rbx
0xb64b9: mov rbx, r9
0xb64bc: mov r11, r8
0xb64bf: mov r9, rcx
0xb64c2: mov r8, rdx
0xb64c5: mov r13, qword ptr [rsp + 0x48]
0xb64ca: mov r12, qword ptr [rsp + 0x40]
0xb64cf: mov r15, qword ptr [rsp + 0x38]
0xb64d4: mov r14, qword ptr [rsp + 0x30]
0xb64d9: call F1
0xb64de: movzx rdi, byte ptr [rdi]
0xb64e2: movzx rsi, byte ptr [rsi]
0xb64e6: movzx r8, byte ptr [r8]
0xb64ea: movzx r9, byte ptr [r9]
0xb64ee: movzx r11, byte ptr [r11]
0xb64f2: movzx rbx, byte ptr [rbx]
0xb64f6: movzx r14, byte ptr [r14]
0xb64fa: movzx r15, byte ptr [r15]
0xb64fe: lea r10, [r13 + r9]
0xb6503: add r10, r15
0xb6506: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb650e: lea r10, [r13 + rdi]
0xb6513: add r10, r14
0xb6516: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb651e: lea r10, [r13 + rdi]
0xb6523: add r10, r11
0xb6526: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb652e: lea r10, [r13 + rsi]
0xb6533: add r10, r15
0xb6536: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb653e: lea r10, [r12 + r9]
0xb6542: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb654a: lea r10, [r12 + r9]
0xb654e: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6556: lea r10, [r12 + rdi]
0xb655a: add r10, rbx
0xb655d: add r10, r15
0xb6560: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb6568: lea r10, [r12 + rsi]
0xb656c: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb6574: lea r10, [r12 + rsi]
0xb6578: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6580: nop   [repeated 512 times]
0xb6780: pop rbx
0xb6781: pop r12
0xb6783: pop r13
0xb6785: pop r14
0xb6787: pop r15
0xb6789: ret

== F16  start 0xb67a0  length 724 bytes ==
0xb67a0: push r15
0xb67a2: push r14
0xb67a4: push r13
0xb67a6: push r12
0xb67a8: push rbx
0xb67a9: mov rbx, r9
0xb67ac: mov r11, r8
0xb67af: mov r9, rcx
0xb67b2: mov r8, rdx
0xb67b5: mov r13, qword ptr [rsp + 0x48]
0xb67ba: mov r12, qword ptr [rsp + 0x40]
0xb67bf: mov r15, qword ptr [rsp + 0x38]
0xb67c4: mov r14, qword ptr [rsp + 0x30]
0xb67c9: call F1
0xb67ce: movzx rdi, byte ptr [rdi]
0xb67d2: movzx rsi, byte ptr [rsi]
0xb67d6: movzx r8, byte ptr [r8]
0xb67da: movzx r9, byte ptr [r9]
0xb67de: movzx r11, byte ptr [r11]
0xb67e2: movzx rbx, byte ptr [rbx]
0xb67e6: movzx r14, byte ptr [r14]
0xb67ea: movzx r15, byte ptr [r15]
0xb67ee: lea r10, [r13 + rdi]
0xb67f3: add r10, r11
0xb67f6: add r10, r15
0xb67f9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb6801: lea r10, [r13 + rdi]
0xb6806: add r10, rbx
0xb6809: add r10, r15
0xb680c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6814: lea r10, [r13 + rsi]
0xb6819: add r10, r11
0xb681c: add r10, r14
0xb681f: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb6827: lea r10, [r13 + rsi]
0xb682c: add r10, rbx
0xb682f: add r10, r14
0xb6832: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb683a: lea r10, [r12 + r8]
0xb683e: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb6846: lea r10, [r12 + r9]
0xb684a: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6852: lea r10, [r12 + rdi]
0xb6856: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb685e: lea r10, [r12 + rsi]
0xb6862: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb686a: nop   [repeated 512 times]
0xb6a6a: pop rbx
0xb6a6b: pop r12
0xb6a6d: pop r13
0xb6a6f: pop r14
0xb6a71: pop r15
0xb6a73: ret

== F17  start 0xb6a90  length 724 bytes ==
0xb6a90: push r15
0xb6a92: push r14
0xb6a94: push r13
0xb6a96: push r12
0xb6a98: push rbx
0xb6a99: mov rbx, r9
0xb6a9c: mov r11, r8
0xb6a9f: mov r9, rcx
0xb6aa2: mov r8, rdx
0xb6aa5: mov r13, qword ptr [rsp + 0x48]
0xb6aaa: mov r12, qword ptr [rsp + 0x40]
0xb6aaf: mov r15, qword ptr [rsp + 0x38]
0xb6ab4: mov r14, qword ptr [rsp + 0x30]
0xb6ab9: call F1
0xb6abe: movzx rdi, byte ptr [rdi]
0xb6ac2: movzx rsi, byte ptr [rsi]
0xb6ac6: movzx r8, byte ptr [r8]
0xb6aca: movzx r9, byte ptr [r9]
0xb6ace: movzx r11, byte ptr [r11]
0xb6ad2: movzx rbx, byte ptr [rbx]
0xb6ad6: movzx r14, byte ptr [r14]
0xb6ada: movzx r15, byte ptr [r15]
0xb6ade: lea r10, [r13 + rdi]
0xb6ae3: add r10, rbx
0xb6ae6: add r10, r15
0xb6ae9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb6af1: lea r10, [r13 + rdi]
0xb6af6: add r10, r11
0xb6af9: add r10, r15
0xb6afc: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6b04: lea r10, [r13 + rsi]
0xb6b09: add r10, rbx
0xb6b0c: add r10, r14
0xb6b0f: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb6b17: lea r10, [r13 + rsi]
0xb6b1c: add r10, r11
0xb6b1f: add r10, r14
0xb6b22: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6b2a: lea r10, [r12 + r8]
0xb6b2e: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6b36: lea r10, [r12 + r9]
0xb6b3a: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb6b42: lea r10, [r12 + rdi]
0xb6b46: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb6b4e: lea r10, [r12 + rsi]
0xb6b52: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb6b5a: nop   [repeated 512 times]
0xb6d5a: pop rbx
0xb6d5b: pop r12
0xb6d5d: pop r13
0xb6d5f: pop r14
0xb6d61: pop r15
0xb6d63: ret

== F18  start 0xb6d80  length 730 bytes ==
0xb6d80: push r15
0xb6d82: push r14
0xb6d84: push r13
0xb6d86: push r12
0xb6d88: push rbx
0xb6d89: mov rbx, r9
0xb6d8c: mov r11, r8
0xb6d8f: mov r9, rcx
0xb6d92: mov r8, rdx
0xb6d95: mov r13, qword ptr [rsp + 0x48]
0xb6d9a: mov r12, qword ptr [rsp + 0x40]
0xb6d9f: mov r15, qword ptr [rsp + 0x38]
0xb6da4: mov r14, qword ptr [rsp + 0x30]
0xb6da9: call F1
0xb6dae: movzx rdi, byte ptr [rdi]
0xb6db2: movzx rsi, byte ptr [rsi]
0xb6db6: movzx r8, byte ptr [r8]
0xb6dba: movzx r9, byte ptr [r9]
0xb6dbe: movzx r11, byte ptr [r11]
0xb6dc2: movzx rbx, byte ptr [rbx]
0xb6dc6: movzx r14, byte ptr [r14]
0xb6dca: movzx r15, byte ptr [r15]
0xb6dce: lea r10, [r13 + r8]
0xb6dd3: add r10, r14
0xb6dd6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb6dde: lea r10, [r13 + rdi]
0xb6de3: add r10, r14
0xb6de6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb6dee: lea r10, [r13 + rsi]
0xb6df3: add r10, r15
0xb6df6: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6dfe: lea r10, [r13 + rsi]
0xb6e03: add r10, r11
0xb6e06: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6e0e: lea r10, [r12 + r8]
0xb6e12: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb6e1a: lea r10, [r12 + r8]
0xb6e1e: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6e26: lea r10, [r12 + rdi]
0xb6e2a: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb6e32: lea r10, [r12 + rdi]
0xb6e36: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb6e3e: lea r10, [r12 + rsi]
0xb6e42: add r10, rbx
0xb6e45: add r10, r14
0xb6e48: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb6e50: nop   [repeated 512 times]
0xb7050: pop rbx
0xb7051: pop r12
0xb7053: pop r13
0xb7055: pop r14
0xb7057: pop r15
0xb7059: ret

== F19  start 0xb7070  length 736 bytes ==
0xb7070: push r15
0xb7072: push r14
0xb7074: push r13
0xb7076: push r12
0xb7078: push rbx
0xb7079: mov rbx, r9
0xb707c: mov r11, r8
0xb707f: mov r9, rcx
0xb7082: mov r8, rdx
0xb7085: mov r13, qword ptr [rsp + 0x48]
0xb708a: mov r12, qword ptr [rsp + 0x40]
0xb708f: mov r15, qword ptr [rsp + 0x38]
0xb7094: mov r14, qword ptr [rsp + 0x30]
0xb7099: call F1
0xb709e: movzx rdi, byte ptr [rdi]
0xb70a2: movzx rsi, byte ptr [rsi]
0xb70a6: movzx r8, byte ptr [r8]
0xb70aa: movzx r9, byte ptr [r9]
0xb70ae: movzx r11, byte ptr [r11]
0xb70b2: movzx rbx, byte ptr [rbx]
0xb70b6: movzx r14, byte ptr [r14]
0xb70ba: movzx r15, byte ptr [r15]
0xb70be: lea r10, [r13 + rdi]
0xb70c3: add r10, r15
0xb70c6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb70ce: lea r10, [r13 + rsi]
0xb70d3: add r10, r15
0xb70d6: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb70de: lea r10, [r13 + rsi]
0xb70e3: add r10, r11
0xb70e6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb70ee: lea r10, [r13 + rsi]
0xb70f3: add r10, rbx
0xb70f6: add r10, r14
0xb70f9: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7101: lea r10, [r12 + r8]
0xb7105: add r10, r14
0xb7108: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb7110: lea r10, [r12 + r9]
0xb7114: add r10, r14
0xb7117: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb711f: lea r10, [r12 + rdi]
0xb7123: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb712b: lea r10, [r12 + rdi]
0xb712f: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7137: lea r10, [r12 + rsi]
0xb713b: add r10, r15
0xb713e: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb7146: nop   [repeated 512 times]
0xb7346: pop rbx
0xb7347: pop r12
0xb7349: pop r13
0xb734b: pop r14
0xb734d: pop r15
0xb734f: ret

== F20  start 0xb7360  length 736 bytes ==
0xb7360: push r15
0xb7362: push r14
0xb7364: push r13
0xb7366: push r12
0xb7368: push rbx
0xb7369: mov rbx, r9
0xb736c: mov r11, r8
0xb736f: mov r9, rcx
0xb7372: mov r8, rdx
0xb7375: mov r13, qword ptr [rsp + 0x48]
0xb737a: mov r12, qword ptr [rsp + 0x40]
0xb737f: mov r15, qword ptr [rsp + 0x38]
0xb7384: mov r14, qword ptr [rsp + 0x30]
0xb7389: call F1
0xb738e: movzx rdi, byte ptr [rdi]
0xb7392: movzx rsi, byte ptr [rsi]
0xb7396: movzx r8, byte ptr [r8]
0xb739a: movzx r9, byte ptr [r9]
0xb739e: movzx r11, byte ptr [r11]
0xb73a2: movzx rbx, byte ptr [rbx]
0xb73a6: movzx r14, byte ptr [r14]
0xb73aa: movzx r15, byte ptr [r15]
0xb73ae: lea r10, [r13 + rdi]
0xb73b3: add r10, r15
0xb73b6: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb73be: lea r10, [r13 + rsi]
0xb73c3: add r10, r15
0xb73c6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb73ce: lea r10, [r13 + rsi]
0xb73d3: add r10, r11
0xb73d6: add r10, r14
0xb73d9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb73e1: lea r10, [r13 + rsi]
0xb73e6: add r10, rbx
0xb73e9: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb73f1: lea r10, [r12 + r8]
0xb73f5: add r10, r15
0xb73f8: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb7400: lea r10, [r12 + r8]
0xb7404: add r10, r14
0xb7407: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb740f: lea r10, [r12 + rdi]
0xb7413: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb741b: lea r10, [r12 + rdi]
0xb741f: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7427: lea r10, [r12 + rsi]
0xb742b: add r10, r11
0xb742e: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7436: nop   [repeated 512 times]
0xb7636: pop rbx
0xb7637: pop r12
0xb7639: pop r13
0xb763b: pop r14
0xb763d: pop r15
0xb763f: ret

== F21  start 0xb7650  length 730 bytes ==
0xb7650: push r15
0xb7652: push r14
0xb7654: push r13
0xb7656: push r12
0xb7658: push rbx
0xb7659: mov rbx, r9
0xb765c: mov r11, r8
0xb765f: mov r9, rcx
0xb7662: mov r8, rdx
0xb7665: mov r13, qword ptr [rsp + 0x48]
0xb766a: mov r12, qword ptr [rsp + 0x40]
0xb766f: mov r15, qword ptr [rsp + 0x38]
0xb7674: mov r14, qword ptr [rsp + 0x30]
0xb7679: call F1
0xb767e: movzx rdi, byte ptr [rdi]
0xb7682: movzx rsi, byte ptr [rsi]
0xb7686: movzx r8, byte ptr [r8]
0xb768a: movzx r9, byte ptr [r9]
0xb768e: movzx r11, byte ptr [r11]
0xb7692: movzx rbx, byte ptr [rbx]
0xb7696: movzx r14, byte ptr [r14]
0xb769a: movzx r15, byte ptr [r15]
0xb769e: lea r10, [r13 + r9]
0xb76a3: add r10, r15
0xb76a6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb76ae: lea r10, [r13 + rdi]
0xb76b3: add r10, r15
0xb76b6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb76be: lea r10, [r13 + rsi]
0xb76c3: add r10, r14
0xb76c6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb76ce: lea r10, [r13 + rsi]
0xb76d3: add r10, r11
0xb76d6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb76de: lea r10, [r12 + r9]
0xb76e2: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb76ea: lea r10, [r12 + r9]
0xb76ee: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb76f6: lea r10, [r12 + rdi]
0xb76fa: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb7702: lea r10, [r12 + rdi]
0xb7706: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb770e: lea r10, [r12 + rsi]
0xb7712: add r10, rbx
0xb7715: add r10, r15
0xb7718: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7720: nop   [repeated 512 times]
0xb7920: pop rbx
0xb7921: pop r12
0xb7923: pop r13
0xb7925: pop r14
0xb7927: pop r15
0xb7929: ret

== F22  start 0xb7940  length 798 bytes ==
0xb7940: push r15
0xb7942: push r14
0xb7944: push r13
0xb7946: push r12
0xb7948: push rbx
0xb7949: mov rbx, r9
0xb794c: mov r11, r8
0xb794f: mov r9, rcx
0xb7952: mov r8, rdx
0xb7955: mov r13, qword ptr [rsp + 0x48]
0xb795a: mov r12, qword ptr [rsp + 0x40]
0xb795f: mov r15, qword ptr [rsp + 0x38]
0xb7964: mov r14, qword ptr [rsp + 0x30]
0xb7969: call F1
0xb796e: movzx rdi, byte ptr [rdi]
0xb7972: movzx rsi, byte ptr [rsi]
0xb7976: movzx r8, byte ptr [r8]
0xb797a: movzx r9, byte ptr [r9]
0xb797e: movzx r11, byte ptr [r11]
0xb7982: movzx rbx, byte ptr [rbx]
0xb7986: movzx r14, byte ptr [r14]
0xb798a: movzx r15, byte ptr [r15]
0xb798e: lea r10, [r13 + rdi]
0xb7993: add r10, r11
0xb7996: add r10, r14
0xb7999: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb79a1: lea r10, [r13 + rdi]
0xb79a6: add r10, r15
0xb79a9: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb79b1: lea r10, [r13 + rdi]
0xb79b6: add r10, rbx
0xb79b9: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb79c1: lea r10, [r13 + rsi]
0xb79c6: add r10, r15
0xb79c9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb79d1: lea r10, [r13 + rsi]
0xb79d6: add r10, rbx
0xb79d9: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb79e1: lea r10, [r13 + rsi]
0xb79e6: add r10, r11
0xb79e9: add r10, r14
0xb79ec: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb79f4: lea r10, [r12 + rdi]
0xb79f8: add r10, r15
0xb79fb: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7a03: lea r10, [r12 + rdi]
0xb7a07: add r10, rbx
0xb7a0a: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7a12: lea r10, [r12 + rdi]
0xb7a16: add r10, r11
0xb7a19: add r10, r14
0xb7a1c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7a24: lea r10, [r12 + rsi]
0xb7a28: add r10, r11
0xb7a2b: add r10, r14
0xb7a2e: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7a36: lea r10, [r12 + rsi]
0xb7a3a: add r10, r15
0xb7a3d: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7a45: lea r10, [r12 + rsi]
0xb7a49: add r10, rbx
0xb7a4c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7a54: nop   [repeated 512 times]
0xb7c54: pop rbx
0xb7c55: pop r12
0xb7c57: pop r13
0xb7c59: pop r14
0xb7c5b: pop r15
0xb7c5d: ret

== F23  start 0xb7c70  length 773 bytes ==
0xb7c70: push r15
0xb7c72: push r14
0xb7c74: push r13
0xb7c76: push r12
0xb7c78: push rbx
0xb7c79: mov rbx, r9
0xb7c7c: mov r11, r8
0xb7c7f: mov r9, rcx
0xb7c82: mov r8, rdx
0xb7c85: mov r13, qword ptr [rsp + 0x48]
0xb7c8a: mov r12, qword ptr [rsp + 0x40]
0xb7c8f: mov r15, qword ptr [rsp + 0x38]
0xb7c94: mov r14, qword ptr [rsp + 0x30]
0xb7c99: call F1
0xb7c9e: movzx rdi, byte ptr [rdi]
0xb7ca2: movzx rsi, byte ptr [rsi]
0xb7ca6: movzx r8, byte ptr [r8]
0xb7caa: movzx r9, byte ptr [r9]
0xb7cae: movzx r11, byte ptr [r11]
0xb7cb2: movzx rbx, byte ptr [rbx]
0xb7cb6: movzx r14, byte ptr [r14]
0xb7cba: movzx r15, byte ptr [r15]
0xb7cbe: lea r10, [r13 + rbx]
0xb7cc3: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb7ccb: lea r10, [r13 + rdi]
0xb7cd0: add r10, r11
0xb7cd3: add r10, r14
0xb7cd6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7cde: lea r10, [r13 + rdi]
0xb7ce3: add r10, r15
0xb7ce6: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7cee: lea r10, [r13 + rsi]
0xb7cf3: add r10, rbx
0xb7cf6: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7cfe: lea r10, [r13 + rsi]
0xb7d03: add r10, r11
0xb7d06: add r10, r14
0xb7d09: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7d11: lea r10, [r12 + r8]
0xb7d15: add r10, r15
0xb7d18: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb7d20: lea r10, [r12 + r9]
0xb7d24: add r10, r14
0xb7d27: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb7d2f: lea r10, [r12 + rdi]
0xb7d33: add r10, r14
0xb7d36: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb7d3e: lea r10, [r12 + rdi]
0xb7d42: add r10, r14
0xb7d45: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb7d4d: lea r10, [r12 + rsi]
0xb7d51: add r10, r15
0xb7d54: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb7d5c: lea r10, [r12 + rsi]
0xb7d60: add r10, r11
0xb7d63: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb7d6b: nop   [repeated 512 times]
0xb7f6b: pop rbx
0xb7f6c: pop r12
0xb7f6e: pop r13
0xb7f70: pop r14
0xb7f72: pop r15
0xb7f74: ret

== F24  start 0xb7f90  length 773 bytes ==
0xb7f90: push r15
0xb7f92: push r14
0xb7f94: push r13
0xb7f96: push r12
0xb7f98: push rbx
0xb7f99: mov rbx, r9
0xb7f9c: mov r11, r8
0xb7f9f: mov r9, rcx
0xb7fa2: mov r8, rdx
0xb7fa5: mov r13, qword ptr [rsp + 0x48]
0xb7faa: mov r12, qword ptr [rsp + 0x40]
0xb7faf: mov r15, qword ptr [rsp + 0x38]
0xb7fb4: mov r14, qword ptr [rsp + 0x30]
0xb7fb9: call F1
0xb7fbe: movzx rdi, byte ptr [rdi]
0xb7fc2: movzx rsi, byte ptr [rsi]
0xb7fc6: movzx r8, byte ptr [r8]
0xb7fca: movzx r9, byte ptr [r9]
0xb7fce: movzx r11, byte ptr [r11]
0xb7fd2: movzx rbx, byte ptr [rbx]
0xb7fd6: movzx r14, byte ptr [r14]
0xb7fda: movzx r15, byte ptr [r15]
0xb7fde: lea r10, [r13 + r8]
0xb7fe3: add r10, r15
0xb7fe6: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb7fee: lea r10, [r13 + rdi]
0xb7ff3: add r10, r14
0xb7ff6: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb7ffe: lea r10, [r13 + rdi]
0xb8003: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb800b: lea r10, [r13 + rsi]
0xb8010: add r10, r11
0xb8013: add r10, r14
0xb8016: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb801e: lea r10, [r13 + rsi]
0xb8023: add r10, rbx
0xb8026: add r10, r15
0xb8029: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8031: lea r10, [r12 + r9]
0xb8035: add r10, r15
0xb8038: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8040: lea r10, [r12 + rdi]
0xb8044: add r10, r15
0xb8047: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb804f: lea r10, [r12 + rdi]
0xb8053: add r10, r11
0xb8056: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb805e: lea r10, [r12 + rsi]
0xb8062: add r10, r14
0xb8065: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb806d: lea r10, [r12 + rsi]
0xb8071: add r10, r14
0xb8074: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb807c: lea r10, [r12 + rsi]
0xb8080: add r10, rbx
0xb8083: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb808b: nop   [repeated 512 times]
0xb828b: pop rbx
0xb828c: pop r12
0xb828e: pop r13
0xb8290: pop r14
0xb8292: pop r15
0xb8294: ret

== F25  start 0xb82b0  length 712 bytes ==
0xb82b0: push r15
0xb82b2: push r14
0xb82b4: push r13
0xb82b6: push r12
0xb82b8: push rbx
0xb82b9: mov rbx, r9
0xb82bc: mov r11, r8
0xb82bf: mov r9, rcx
0xb82c2: mov r8, rdx
0xb82c5: mov r13, qword ptr [rsp + 0x48]
0xb82ca: mov r12, qword ptr [rsp + 0x40]
0xb82cf: mov r15, qword ptr [rsp + 0x38]
0xb82d4: mov r14, qword ptr [rsp + 0x30]
0xb82d9: call F1
0xb82de: movzx rdi, byte ptr [rdi]
0xb82e2: movzx rsi, byte ptr [rsi]
0xb82e6: movzx r8, byte ptr [r8]
0xb82ea: movzx r9, byte ptr [r9]
0xb82ee: movzx r11, byte ptr [r11]
0xb82f2: movzx rbx, byte ptr [rbx]
0xb82f6: movzx r14, byte ptr [r14]
0xb82fa: movzx r15, byte ptr [r15]
0xb82fe: lea r10, [r13 + r8]
0xb8303: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb830b: lea r10, [r13 + rsi]
0xb8310: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb8318: lea r10, [r13 + rsi]
0xb831d: add r10, r11
0xb8320: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8328: lea r10, [r13 + rsi]
0xb832d: add r10, rbx
0xb8330: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8338: lea r10, [r12 + r8]
0xb833c: add r10, r14
0xb833f: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb8347: lea r10, [r12 + r9]
0xb834b: add r10, r14
0xb834e: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8356: lea r10, [r12 + rdi]
0xb835a: mov r10b, byte ptr [r10 + r14 + 0x100]
0xb8362: lea r10, [r12 + rdi]
0xb8366: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb836e: nop   [repeated 512 times]
0xb856e: pop rbx
0xb856f: pop r12
0xb8571: pop r13
0xb8573: pop r14
0xb8575: pop r15
0xb8577: ret

== F26  start 0xb8590  length 718 bytes ==
0xb8590: push r15
0xb8592: push r14
0xb8594: push r13
0xb8596: push r12
0xb8598: push rbx
0xb8599: mov rbx, r9
0xb859c: mov r11, r8
0xb859f: mov r9, rcx
0xb85a2: mov r8, rdx
0xb85a5: mov r13, qword ptr [rsp + 0x48]
0xb85aa: mov r12, qword ptr [rsp + 0x40]
0xb85af: mov r15, qword ptr [rsp + 0x38]
0xb85b4: mov r14, qword ptr [rsp + 0x30]
0xb85b9: call F1
0xb85be: movzx rdi, byte ptr [rdi]
0xb85c2: movzx rsi, byte ptr [rsi]
0xb85c6: movzx r8, byte ptr [r8]
0xb85ca: movzx r9, byte ptr [r9]
0xb85ce: movzx r11, byte ptr [r11]
0xb85d2: movzx rbx, byte ptr [rbx]
0xb85d6: movzx r14, byte ptr [r14]
0xb85da: movzx r15, byte ptr [r15]
0xb85de: lea r10, [r13 + r9]
0xb85e3: add r10, r14
0xb85e6: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb85ee: lea r10, [r13 + rdi]
0xb85f3: add r10, r11
0xb85f6: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb85fe: lea r10, [r13 + rsi]
0xb8603: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb860b: lea r10, [r13 + rsi]
0xb8610: add r10, r15
0xb8613: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb861b: lea r10, [r12 + r8]
0xb861f: add r10, r14
0xb8622: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb862a: lea r10, [r12 + rdi]
0xb862e: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb8636: lea r10, [r12 + rdi]
0xb863a: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8642: lea r10, [r12 + rsi]
0xb8646: add r10, r11
0xb8649: add r10, r15
0xb864c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8654: nop   [repeated 512 times]
0xb8854: pop rbx
0xb8855: pop r12
0xb8857: pop r13
0xb8859: pop r14
0xb885b: pop r15
0xb885d: ret

== F27  start 0xb8870  length 718 bytes ==
0xb8870: push r15
0xb8872: push r14
0xb8874: push r13
0xb8876: push r12
0xb8878: push rbx
0xb8879: mov rbx, r9
0xb887c: mov r11, r8
0xb887f: mov r9, rcx
0xb8882: mov r8, rdx
0xb8885: mov r13, qword ptr [rsp + 0x48]
0xb888a: mov r12, qword ptr [rsp + 0x40]
0xb888f: mov r15, qword ptr [rsp + 0x38]
0xb8894: mov r14, qword ptr [rsp + 0x30]
0xb8899: call F1
0xb889e: movzx rdi, byte ptr [rdi]
0xb88a2: movzx rsi, byte ptr [rsi]
0xb88a6: movzx r8, byte ptr [r8]
0xb88aa: movzx r9, byte ptr [r9]
0xb88ae: movzx r11, byte ptr [r11]
0xb88b2: movzx rbx, byte ptr [rbx]
0xb88b6: movzx r14, byte ptr [r14]
0xb88ba: movzx r15, byte ptr [r15]
0xb88be: lea r10, [r13 + r9]
0xb88c3: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb88cb: lea r10, [r13 + rdi]
0xb88d0: add r10, r15
0xb88d3: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb88db: lea r10, [r13 + rsi]
0xb88e0: add r10, r14
0xb88e3: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb88eb: lea r10, [r13 + rsi]
0xb88f0: add r10, r11
0xb88f3: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb88fb: lea r10, [r12 + r9]
0xb88ff: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8907: lea r10, [r12 + rdi]
0xb890b: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8913: lea r10, [r12 + rdi]
0xb8917: add r10, r14
0xb891a: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8922: lea r10, [r12 + rsi]
0xb8926: add r10, rbx
0xb8929: add r10, r15
0xb892c: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8934: nop   [repeated 512 times]
0xb8b34: pop rbx
0xb8b35: pop r12
0xb8b37: pop r13
0xb8b39: pop r14
0xb8b3b: pop r15
0xb8b3d: ret

== F28  start 0xb8b50  length 734 bytes ==
0xb8b50: push r15
0xb8b52: push r14
0xb8b54: push r13
0xb8b56: push r12
0xb8b58: push rbx
0xb8b59: mov rbx, r9
0xb8b5c: mov r11, r8
0xb8b5f: mov r9, rcx
0xb8b62: mov r8, rdx
0xb8b65: mov r13, qword ptr [rsp + 0x48]
0xb8b6a: mov r12, qword ptr [rsp + 0x40]
0xb8b6f: mov r15, qword ptr [rsp + 0x38]
0xb8b74: mov r14, qword ptr [rsp + 0x30]
0xb8b79: call F1
0xb8b7e: movzx rdi, byte ptr [rdi]
0xb8b82: movzx rsi, byte ptr [rsi]
0xb8b86: movzx r8, byte ptr [r8]
0xb8b8a: movzx r9, byte ptr [r9]
0xb8b8e: movzx r11, byte ptr [r11]
0xb8b92: movzx rbx, byte ptr [rbx]
0xb8b96: movzx r14, byte ptr [r14]
0xb8b9a: movzx r15, byte ptr [r15]
0xb8b9e: lea r10, [r13 + rbx]
0xb8ba3: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb8bab: lea r10, [r13 + r9]
0xb8bb0: add r10, r14
0xb8bb3: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8bbb: lea r10, [r13 + rdi]
0xb8bc0: add r10, rbx
0xb8bc3: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8bcb: lea r10, [r13 + rsi]
0xb8bd0: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb8bd8: lea r10, [r13 + rsi]
0xb8bdd: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8be5: lea r10, [r12 + r8]
0xb8be9: add r10, r14
0xb8bec: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8bf4: lea r10, [r12 + rdi]
0xb8bf8: add r10, r15
0xb8bfb: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8c03: lea r10, [r12 + rdi]
0xb8c07: add r10, rbx
0xb8c0a: add r10, r14
0xb8c0d: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8c15: lea r10, [r12 + rsi]
0xb8c19: add r10, r14
0xb8c1c: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8c24: nop   [repeated 512 times]
0xb8e24: pop rbx
0xb8e25: pop r12
0xb8e27: pop r13
0xb8e29: pop r14
0xb8e2b: pop r15
0xb8e2d: ret

== F29  start 0xb8e40  length 731 bytes ==
0xb8e40: push r15
0xb8e42: push r14
0xb8e44: push r13
0xb8e46: push r12
0xb8e48: push rbx
0xb8e49: mov rbx, r9
0xb8e4c: mov r11, r8
0xb8e4f: mov r9, rcx
0xb8e52: mov r8, rdx
0xb8e55: mov r13, qword ptr [rsp + 0x48]
0xb8e5a: mov r12, qword ptr [rsp + 0x40]
0xb8e5f: mov r15, qword ptr [rsp + 0x38]
0xb8e64: mov r14, qword ptr [rsp + 0x30]
0xb8e69: call F1
0xb8e6e: movzx rdi, byte ptr [rdi]
0xb8e72: movzx rsi, byte ptr [rsi]
0xb8e76: movzx r8, byte ptr [r8]
0xb8e7a: movzx r9, byte ptr [r9]
0xb8e7e: movzx r11, byte ptr [r11]
0xb8e82: movzx rbx, byte ptr [rbx]
0xb8e86: movzx r14, byte ptr [r14]
0xb8e8a: movzx r15, byte ptr [r15]
0xb8e8e: lea r10, [r13 + rbx]
0xb8e93: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb8e9b: lea r10, [r13 + r9]
0xb8ea0: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb8ea8: lea r10, [r13 + rdi]
0xb8ead: add r10, r11
0xb8eb0: add r10, r14
0xb8eb3: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8ebb: lea r10, [r13 + rsi]
0xb8ec0: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb8ec8: lea r10, [r13 + rsi]
0xb8ecd: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8ed5: lea r10, [r12 + r8]
0xb8ed9: add r10, r15
0xb8edc: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb8ee4: lea r10, [r12 + rdi]
0xb8ee8: add r10, r14
0xb8eeb: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb8ef3: lea r10, [r12 + rdi]
0xb8ef7: add r10, r14
0xb8efa: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb8f02: lea r10, [r12 + rsi]
0xb8f06: add r10, r11
0xb8f09: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb8f11: nop   [repeated 512 times]
0xb9111: pop rbx
0xb9112: pop r12
0xb9114: pop r13
0xb9116: pop r14
0xb9118: pop r15
0xb911a: ret

== F30  start 0xb9130  length 734 bytes ==
0xb9130: push r15
0xb9132: push r14
0xb9134: push r13
0xb9136: push r12
0xb9138: push rbx
0xb9139: mov rbx, r9
0xb913c: mov r11, r8
0xb913f: mov r9, rcx
0xb9142: mov r8, rdx
0xb9145: mov r13, qword ptr [rsp + 0x48]
0xb914a: mov r12, qword ptr [rsp + 0x40]
0xb914f: mov r15, qword ptr [rsp + 0x38]
0xb9154: mov r14, qword ptr [rsp + 0x30]
0xb9159: call F1
0xb915e: movzx rdi, byte ptr [rdi]
0xb9162: movzx rsi, byte ptr [rsi]
0xb9166: movzx r8, byte ptr [r8]
0xb916a: movzx r9, byte ptr [r9]
0xb916e: movzx r11, byte ptr [r11]
0xb9172: movzx rbx, byte ptr [rbx]
0xb9176: movzx r14, byte ptr [r14]
0xb917a: movzx r15, byte ptr [r15]
0xb917e: lea r10, [r13 + r8]
0xb9183: add r10, r14
0xb9186: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb918e: lea r10, [r13 + r9]
0xb9193: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb919b: lea r10, [r13 + rdi]
0xb91a0: add r10, rbx
0xb91a3: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb91ab: lea r10, [r13 + rsi]
0xb91b0: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb91b8: lea r10, [r13 + rsi]
0xb91bd: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb91c5: lea r10, [r12 + r8]
0xb91c9: add r10, r14
0xb91cc: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb91d4: lea r10, [r12 + rdi]
0xb91d8: add r10, r15
0xb91db: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb91e3: lea r10, [r12 + rdi]
0xb91e7: add r10, r11
0xb91ea: add r10, r14
0xb91ed: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb91f5: lea r10, [r12 + rsi]
0xb91f9: add r10, r14
0xb91fc: mov r10b, byte ptr [r10 + rbx + 0x100]
0xb9204: nop   [repeated 512 times]
0xb9404: pop rbx
0xb9405: pop r12
0xb9407: pop r13
0xb9409: pop r14
0xb940b: pop r15
0xb940d: ret

== F31  start 0xb9420  length 734 bytes ==
0xb9420: push r15
0xb9422: push r14
0xb9424: push r13
0xb9426: push r12
0xb9428: push rbx
0xb9429: mov rbx, r9
0xb942c: mov r11, r8
0xb942f: mov r9, rcx
0xb9432: mov r8, rdx
0xb9435: mov r13, qword ptr [rsp + 0x48]
0xb943a: mov r12, qword ptr [rsp + 0x40]
0xb943f: mov r15, qword ptr [rsp + 0x38]
0xb9444: mov r14, qword ptr [rsp + 0x30]
0xb9449: call F1
0xb944e: movzx rdi, byte ptr [rdi]
0xb9452: movzx rsi, byte ptr [rsi]
0xb9456: movzx r8, byte ptr [r8]
0xb945a: movzx r9, byte ptr [r9]
0xb945e: movzx r11, byte ptr [r11]
0xb9462: movzx rbx, byte ptr [rbx]
0xb9466: movzx r14, byte ptr [r14]
0xb946a: movzx r15, byte ptr [r15]
0xb946e: lea r10, [r13 + rbx]
0xb9473: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb947b: lea r10, [r13 + r9]
0xb9480: add r10, r14
0xb9483: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb948b: lea r10, [r13 + rdi]
0xb9490: mov r10b, byte ptr [r10 + r15 + 0x100]
0xb9498: lea r10, [r13 + rdi]
0xb949d: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb94a5: lea r10, [r13 + rsi]
0xb94aa: add r10, rbx
0xb94ad: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb94b5: lea r10, [r12 + r8]
0xb94b9: add r10, r14
0xb94bc: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb94c4: lea r10, [r12 + rdi]
0xb94c8: add r10, r14
0xb94cb: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb94d3: lea r10, [r12 + rsi]
0xb94d7: add r10, r15
0xb94da: mov r10b, byte ptr [r10 + r11 + 0x100]
0xb94e2: lea r10, [r12 + rsi]
0xb94e6: add r10, rbx
0xb94e9: add r10, r14
0xb94ec: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb94f4: nop   [repeated 512 times]
0xb96f4: pop rbx
0xb96f5: pop r12
0xb96f7: pop r13
0xb96f9: pop r14
0xb96fb: pop r15
0xb96fd: ret

== F32  start 0xb9710  length 614 bytes ==
0xb9710: push r15
0xb9712: push r14
0xb9714: push rbx
0xb9715: mov rbx, r9
0xb9718: mov r11, r8
0xb971b: mov r9, rcx
0xb971e: mov r8, rdx
0xb9721: mov r15, qword ptr [rsp + 0x28]
0xb9726: mov r14, qword ptr [rsp + 0x20]
0xb972b: call F1
0xb9730: movzx rdi, byte ptr [rdi]
0xb9734: movzx rsi, byte ptr [rsi]
0xb9738: movzx r8, byte ptr [r8]
0xb973c: movzx r9, byte ptr [r9]
0xb9740: lea r10, [r15 + rdi]
0xb9744: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb974c: lea r10, [r15 + rsi]
0xb9750: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb9758: lea r10, [r14 + rdi]
0xb975c: mov r10b, byte ptr [r10 + r9 + 0x100]
0xb9764: lea r10, [r14 + rsi]
0xb9768: mov r10b, byte ptr [r10 + r8 + 0x100]
0xb9770: nop   [repeated 512 times]
0xb9970: pop rbx
0xb9971: pop r14
0xb9973: pop r15
0xb9975: ret
```

