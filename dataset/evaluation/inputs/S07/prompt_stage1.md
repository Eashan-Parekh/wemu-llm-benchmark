You are analyzing one low-level program function. Sample ID: S07.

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
  "sample_id": "S07",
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

== F0  start 0x1000  length 1134087 bytes ==
0x1000: 55 48 89 e5 41 57 41 56 41 55 41 54 53 48 81 ec b8 3d 03 00 48 89 bd b0 fc fe ff 48 89 b5 b8 fc
0x1020: fe ff 48 89 95 c0 fc fe ff 48 89 8d c8 fc fe ff e8 cb ef 8f 00 89 85 d4 fc fe ff 31 c0 89 85 d0
0x1040: fc fe ff 8b 8d d0 fc fe ff 48 63 c1 89 8c 85 d8 fc fe ff 83 c1 01 31 c0 81 f9 c0 40 00 00 89 8d
0x1060: d0 fc fe ff 89 85 ac fc fe ff 0f 85 d3 ff ff ff 8b 95 ac fc fe ff 89 95 a4 fc fe ff 8b 85 d4 fc
0x1080: fe ff 89 85 a8 fc fe ff b9 c0 40 00 00 29 d1 31 d2 f7 f1 8b 85 a4 fc fe ff 89 d6 8b 95 a8 fc fe
0x10a0: ff 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 95 d4 fc fe ff 48 63 d0 8b b4 95 d8 fc fe
0x10c0: ff 48 63 d1 8b 94 95 d8 fc fe ff 48 63 c9 89 b4 8d d8 fc fe ff 48 63 c8 89 94 8d d8 fc fe ff 83
0x10e0: c0 01 3d bf 40 00 00 89 85 ac fc fe ff 0f 85 7d ff ff ff 48 8b 85 b8 fc fe ff 49 89 e4 49 81 c4
0x1100: 40 ae 8e ff 4c 89 a5 50 f9 fe ff 4c 89 e4 8a 48 01 d0 e9 80 e1 01 88 8d 8f 09 fd ff 8b 95 30 fe
0x1120: fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d c0 09 fd ff 4c 89 e7 4c 01 cf 48 89 bd 98 09 fd
0x1140: ff 8b 95 34 fe fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89 85 90 09 fd ff 4c 89 e6 4c 01 c6 48
0x1160: 89 b5 a0 09 fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f
0x1180: af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39 44 8a 40 04 41 c0 e8 06 41 80 e0 01 44
0x11a0: 88 85 77 d4 fc ff 8b 8d 18 ff fe ff 48 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d a8 d4 fc ff 4c 89
0x11c0: e2 4c 01 da 48 89 95 78 d4 fc ff 8b 8d 1c ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 b8
0x11e0: d4 fc ff 4c 89 e1 4c 01 d1 48 89 8d 80 d4 fc ff 4c 89 d3 4c 29 db 45 0f b6 c0 45 89 c1 4d 89 c8
0x1200: 4c 0f af c3 4d 01 d8 4d 29 d3 4d 0f af cb 4d 01 d1 43 c6 04 04 00 4d 89 e0 4d 01 c8 41 0f ae 38
0x1220: 8a 40 06 c0 e8 05 24 01 88 85 17 cb fc ff 44 8b 85 90 ff fe ff 49 83 c0 01 4d 69 f0 c0 01 00 00
0x1240: 4d 89 e0 4d 01 f0 4c 89 85 e0 ca fc ff 44 8b 8d 94 ff fe ff 49 83 c1 01 4d 69 e9 c0 01 00 00 4d
0x1260: 89 e1 4d 01 e9 4c 89 8d e8 ca fc ff 4d 89 eb 4d 29 f3 0f b6 c0 41 89 c2 4c 89 d0 49 0f af c3 4c
0x1280: 01 f0 4d 89 f3 4d 29 eb 4d 0f af d3 4d 01 ea 41 c6 04 04 00 4c 89 e0 4c 01 d0 0f ae 38 8b 85 d0
0x12a0: 04 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 4c 89 e0 4c 01 d0 48 89
0x12c0: 85 88 c3 fc ff 4d 89 e2 4d 01 da 0f ae 38 8b 85 d4 04 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 48
0x12e0: 89 c3 48 81 eb 00 01 00 00 4d 89 e3 49 01 c3 4c 89 9d 90 c3 fc ff 4c 89 e0 48 01 d8 41 0f ae 3b
0x1300: 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 ab 4b 11 00 48 8b 85 b8 fc fe ff 48 83 c4 10
0x1320: 0f ae f0 8a 48 01 80 e1 01 88 8d 47 09 fd ff 8b 95 28 fe fe ff 48 83 c2 01 4c 69 ca c0 01 00 00
0x1340: 4c 89 8d 78 09 fd ff 4c 89 e7 4c 01 cf 48 89 bd 50 09 fd ff 8b 95 2c fe fe ff 48 83 c2 01 4c 69
0x1360: c2 c0 01 00 00 4c 89 85 48 09 fd ff 4c 89 e6 4c 01 c6 48 89 b5 58 09 fd ff 4d 89 c2 4d 29 ca 0f
0x1380: b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1
0x13a0: 48 01 d1 0f ae 39 44 8a 40 04 41 c0 e8 05 41 80 e0 01 44 88 85 cf d9 fc ff 8b 8d 10 ff fe ff 48
0x13c0: 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d 90 d9 fc ff 4c 89 e2 4c 01 da 48 89 95 a0 d9 fc ff 8b 8d
0x13e0: 14 ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 98 d9 fc ff 4c 89 e1 4c 01 d1 48 89 8d d0
0x1400: d9 fc ff 4c 89 d3 4c 29 db 45 0f b6 c0 45 89 c1 4d 89 c8 4c 0f af c3 4d 01 d8 4d 29 d3 4d 0f af
0x1420: cb 4d 01 d1 43 c6 04 04 00 4d 89 e0 4d 01 c8 41 0f ae 38 8a 40 06 c0 e8 04 24 01 88 85 cf c7 fc
0x1440: ff 44 8b 85 88 ff fe ff 49 83 c0 01 49 69 d8 c0 01 00 00 48 89 9d d0 c7 fc ff 4d 89 e0 49 01 d8
0x1460: 4c 89 85 e0 c7 fc ff 44 8b 8d 8c ff fe ff 49 83 c1 01 4d 69 d9 c0 01 00 00 4c 89 9d d8 c7 fc ff
0x1480: 4d 89 e1 4d 01 d9 4c 89 8d e8 c7 fc ff 4d 89 df 49 29 df 0f b6 c0 41 89 c2 4c 89 d0 49 0f af c7
0x14a0: 48 01 d8 4c 29 db 4c 0f af d3 4d 01 da 41 c6 04 04 00 4c 89 e0 4c 01 d0 0f ae 38 8b 85 d8 04 ff
0x14c0: ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 4c 89 e0 4c 01 d0 48 89 85 98
0x14e0: c3 fc ff 4d 89 e2 4d 01 da 0f ae 38 8b 85 dc 04 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 48 89 c3
0x1500: 48 81 eb 00 01 00 00 4d 89 e3 49 01 c3 4c 89 9d a0 c3 fc ff 4c 89 e0 48 01 d8 41 0f ae 3b 0f ae
0x1520: f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 8d 49 11 00 48 8b 85 b8 fc fe ff 48 83 c4 10 0f ae
0x1540: f0 8a 48 01 c0 e9 02 80 e1 01 88 8d b7 06 fd ff 8b 95 38 fe fe ff 48 83 c2 01 4c 69 ca c0 01 00
0x1560: 00 4c 89 8d e8 06 fd ff 4c 89 e7 4c 01 cf 48 89 bd c0 06 fd ff 8b 95 3c fe fe ff 48 83 c2 01 4c
0x1580: 69 c2 c0 01 00 00 4c 89 85 b8 06 fd ff 4c 89 e6 4c 01 c6 48 89 b5 c8 06 fd ff 4d 89 c2 4d 29 ca
0x15a0: 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89
0x15c0: e1 48 01 d1 0f ae 39 44 8a 40 04 41 c0 e8 07 41 80 e0 01 44 88 85 ff d2 fc ff 8b 8d 20 ff fe ff
0x15e0: 48 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d 30 d3 fc ff 4c 89 e2 4c 01 da 48 89 95 00 d3 fc ff 8b
0x1600: 8d 24 ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 40 d3 fc ff 4c 89 e1 4c 01 d1 48 89 8d
0x1620: 08 d3 fc ff 4c 89 d3 4c 29 db 45 0f b6 c0 45 89 c1 4d 89 c8 4c 0f af c3 4d 01 d8 4d 29 d3 4d 0f
0x1640: af cb 4d 01 d1 43 c6 04 04 00 4d 89 e0 4d 01 c8 41 0f ae 38 8a 40 06 c0 e8 06 24 01 88 85 4f c8
0x1660: fc ff 44 8b 85 98 ff fe ff 49 83 c0 01 49 69 d8 c0 01 00 00 48 89 9d 80 c8 fc ff 4d 89 e0 49 01
0x1680: d8 4c 89 85 50 c8 fc ff 44 8b 8d 9c ff fe ff 49 83 c1 01 4d 69 d9 c0 01 00 00 4c 89 9d 90 c8 fc
0x16a0: ff 4d 89 e1 4d 01 d9 4c 89 8d 58 c8 fc ff 4d 89 df 49 29 df 0f b6 c0 41 89 c2 4c 89 d0 49 0f af
0x16c0: c7 48 01 d8 4c 29 db 4c 0f af d3 4d 01 da 41 c6 04 04 00 4c 89 e0 4c 01 d0 0f ae 38 8b 85 f0 04
0x16e0: ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 4c 89 e0 4c 01 d0 48 89 85
0x1700: a8 c3 fc ff 4d 89 e2 4d 01 da 0f ae 38 8b 85 f4 04 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 48 89
0x1720: c3 48 81 eb 00 01 00 00 4d 89 e3 49 01 c3 4c 89 9d b0 c3 fc ff 4c 89 e0 48 01 d8 41 0f ae 3b 0f
0x1740: ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 6c 47 11 00 48 8b 85 b8 fc fe ff 48 83 c4 10 0f
0x1760: ae f0 8a 48 01 c0 e9 07 80 e1 01 88 8d b7 08 fd ff 8b 95 60 fe fe ff 48 83 c2 01 4c 69 ca c0 01
0x1780: 00 00 4c 89 8d e8 08 fd ff 4c 89 e7 4c 01 cf 48 89 bd c0 08 fd ff 8b 95 64 fe fe ff 48 83 c2 01
0x17a0: 4c 69 c2 c0 01 00 00 4c 89 85 b8 08 fd ff 4c 89 e6 4c 01 c6 48 89 b5 c8 08 fd ff 4d 89 c2 4d 29
0x17c0: ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c
0x17e0: 89 e1 48 01 d1 0f ae 39 44 8a 40 05 41 c0 e8 04 41 80 e0 01 44 88 85 a7 db fc ff 8b 8d 48 ff fe
0x1800: ff 48 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d 68 db fc ff 4c 89 e2 4c 01 da 48 89 95 78 db fc ff
0x1820: 8b 8d 4c ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 70 db fc ff 4c 89 e1 4c 01 d1 48 89
0x1840: 8d a8 db fc ff 4c 89 d3 4c 29 db 45 0f b6 c0 45 89 c1 4d 89 c8 4c 0f af c3 4d 01 d8 4d 29 d3 4d
0x1860: 0f af cb 4d 01 d1 43 c6 04 04 00 4d 89 e0 4d 01 c8 41 0f ae 38 8a 40 07 c0 e8 03 24 01 88 85 ff
0x1880: c9 fc ff 44 8b 85 c0 ff fe ff 49 83 c0 01 49 69 d8 c0 01 00 00 48 89 9d 00 ca fc ff 4d 89 e0 49
0x18a0: 01 d8 4c 89 85 10 ca fc ff 44 8b 8d c4 ff fe ff 49 83 c1 01 4d 69 d9 c0 01 00 00 4c 89 9d 08 ca
0x18c0: fc ff 4d 89 e1 4d 01 d9 4c 89 8d 18 ca fc ff 4d 89 df 49 29 df 0f b6 c0 41 89 c2 4c 89 d0 49 0f
0x18e0: af c7 48 01 d8 4c 29 db 4c 0f af d3 4d 01 da 41 c6 04 04 00 4c 89 e0 4c 01 d0 0f ae 38 8b 85 f8
0x1900: 04 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 4c 89 e0 4c 01 d0 48 89
0x1920: 85 b8 c3 fc ff 4d 89 e2 4d 01 da 0f ae 38 8b 85 fc 04 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 48
0x1940: 89 c3 48 81 eb 00 01 00 00 4d 89 e3 49 01 c3 4c 89 9d c0 c3 fc ff 4c 89 e0 48 01 d8 41 0f ae 3b
0x1960: 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 4b 45 11 00 48 8b 85 b8 fc fe ff 48 83 c4 10
0x1980: 0f ae f0 8a 48 01 c0 e9 03 80 e1 01 88 8d 27 06 fd ff 8b 95 40 fe fe ff 48 83 c2 01 4c 69 ca c0
0x19a0: 01 00 00 4c 89 8d 58 06 fd ff 4c 89 e7 4c 01 cf 48 89 bd 30 06 fd ff 8b 95 44 fe fe ff 48 83 c2
0x19c0: 01 4c 69 c2 c0 01 00 00 4c 89 85 28 06 fd ff 4c 89 e6 4c 01 c6 48 89 b5 38 06 fd ff 4d 89 c2 4d
0x19e0: 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00
0x1a00: 4c 89 e1 48 01 d1 0f ae 39 8a 40 05 24 01 88 85 8f d3 fc ff 8b 8d 28 ff fe ff 48 83 c1 01 4c 69
0x1a20: d1 c0 01 00 00 4c 89 95 c0 d3 fc ff 4c 89 e2 4c 01 d2 48 89 95 90 d3 fc ff 8b 8d 2c ff fe ff 48
0x1a40: 83 c1 01 4c 69 c9 c0 01 00 00 4c 89 8d d0 d3 fc ff 4c 89 e1 4c 01 c9 48 89 8d 98 d3 fc ff 4d 89
0x1a60: cb 4d 29 d3 0f b6 c0 41 89 c0 4c 89 c0 49 0f af c3 4c 01 d0 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6
0x1a80: 04 04 00 4c 89 e0 4c 01 c0 0f ae 38 8b 85 30 05 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c1
0x1aa0: 49 81 e9 00 01 00 00 4c 89 e0 4c 01 c0 48 89 85 28 c2 fc ff 4d 89 e0 4d 01 c8 0f ae 38 8b 85 34
0x1ac0: 05 ff ff 48 83 c0 01 4c 69 c8 c0 01 00 00 4d 89 ca 49 81 ea 00 01 00 00 4c 89 e0 4c 01 c8 48 89
0x1ae0: 85 30 c2 fc ff 4d 89 e1 4d 01 d1 0f ae 38 0f ae f0 e8 9a 46 11 00 48 8b 85 b8 fc fe ff 0f ae f0
0x1b00: 8a 08 80 e1 01 88 8d d7 09 fd ff 8b 95 e8 fd fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 08
0x1b20: 0a fd ff 4c 89 e7 4c 01 cf 48 89 bd e0 09 fd ff 8b 95 ec fd fe ff 48 83 c2 01 4c 69 c2 c0 01 00
0x1b40: 00 4c 89 85 d8 09 fd ff 4c 89 e6 4c 01 c6 48 89 b5 e8 09 fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca
0x1b60: 48 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f
0x1b80: ae 39 44 8a 40 05 41 c0 e8 05 41 80 e0 01 44 88 85 ff db fc ff 8b 8d 50 ff fe ff 48 83 c1 01 4c
0x1ba0: 69 d9 c0 01 00 00 4c 89 9d c0 db fc ff 4c 89 e2 4c 01 da 48 89 95 d0 db fc ff 8b 8d 54 ff fe ff
0x1bc0: 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95 c8 db fc ff 4c 89 e1 4c 01 d1 48 89 8d 00 dc fc ff 4c
0x1be0: 89 d3 4c 29 db 45 0f b6 c0 45 89 c1 4d 89 c8 4c 0f af c3 4d 01 d8 4d 29 d3 4d 0f af cb 4d 01 d1
0x1c00: 43 c6 04 04 00 4d 89 e0 4d 01 c8 41 0f ae 38 8a 40 07 c0 e8 04 24 01 88 85 c7 ca fc ff 44 8b 85
0x1c20: c8 ff fe ff 49 83 c0 01 49 69 d8 c0 01 00 00 48 89 9d 00 cb fc ff 4d 89 e0 49 01 d8 4c 89 85 d8
0x1c40: ca fc ff 44 8b 8d cc ff fe ff 49 83 c1 01 4d 69 d9 c0 01 00 00 4c 89 9d f8 ca fc ff 4d 89 e1 4d
0x1c60: 01 d9 4c 89 8d 18 cb fc ff 4d 89 df 49 29 df 0f b6 c0 41 89 c2 4c 89 d0 49 0f af c7 48 01 d8 4c
0x1c80: 29 db 4c 0f af d3 4d 01 da 41 c6 04 04 00 4c 89 e0 4c 01 d0 0f ae 38 8b 85 38 05 ff ff 48 83 c0
0x1ca0: 01 4c 69 d0 c0 01 00 00 4d 89 d3 49 81 eb 00 01 00 00 4c 89 e0 4c 01 d0 48 89 85 e0 c3 fc ff 4d
0x1cc0: 89 e2 4d 01 da 0f ae 38 8b 85 3c 05 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 48 89 c3 48 81 eb 00
0x1ce0: 01 00 00 4d 89 e3 49 01 c3 4c 89 9d e8 c3 fc ff 4c 89 e0 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec
0x1d00: 10 4c 89 14 24 48 89 44 24 08 e8 b1 41 11 00 48 8b 85 b8 fc fe ff 48 83 c4 10 0f ae f0 8a 08 d0
0x1d20: e9 80 e1 01 88 8d ff 06 fd ff 8b 95 f0 fd fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 30 07
0x1d40: fd ff 4c 89 e7 4c 01 cf 48 89 bd 08 07 fd ff 8b 95 f4 fd fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00
0x1d60: 4c 89 85 00 07 fd ff 4c 89 e6 4c 01 c6 48 89 b5 10 07 fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48
0x1d80: 89 d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae
0x1da0: 39 8a 40 05 c0 e8 06 24 01 88 85 7f da fc ff 8b 8d 58 ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00
0x1dc0: 4c 89 95 40 da fc ff 4c 89 e2 4c 01 d2 48 89 95 50 da fc ff 8b 8d 5c ff fe ff 48 83 c1 01 4c 69
0x1de0: c9 c0 01 00 00 4c 89 8d 48 da fc ff 4c 89 e1 4c 01 c9 48 89 8d 80 da fc ff 4d 89 cb 4d 29 d3 0f
0x1e00: b6 c0 41 89 c0 4c 89 c0 49 0f af c3 4c 01 d0 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 04 00 4c 89
0x1e20: e0 4c 01 c0 0f ae 38 8b 85 80 05 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c1 49 81 e9 00 01
0x1e40: 00 00 4c 89 e0 4c 01 c0 48 89 85 38 c2 fc ff 4d 89 e0 4d 01 c8 0f ae 38 8b 85 84 05 ff ff 48 83
0x1e60: c0 01 4c 69 c8 c0 01 00 00 4d 89 ca 49 81 ea 00 01 00 00 4c 89 e0 4c 01 c8 48 89 85 40 c2 fc ff
0x1e80: 4d 89 e1 4d 01 d1 0f ae 38 0f ae f0 e8 ff 42 11 00 48 8b 85 b8 fc fe ff 0f ae f0 8a 08 c0 e9 06
0x1ea0: 80 e1 01 88 8d 67 0a fd ff 8b 95 18 fe fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 98 0a fd
0x1ec0: ff 4c 89 e7 4c 01 cf 48 89 bd 70 0a fd ff 8b 95 1c fe fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c
0x1ee0: 89 85 68 0a fd ff 4c 89 e6 4c 01 c6 48 89 b5 78 0a fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89
0x1f00: d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39
0x1f20: 8a 40 04 c0 e8 03 24 01 88 85 17 d2 fc ff 8b 8d 00 ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c
0x1f40: 89 95 48 d2 fc ff 4c 89 e2 4c 01 d2 48 89 95 18 d2 fc ff 8b 8d 04 ff fe ff 48 83 c1 01 4c 69 c9
0x1f60: c0 01 00 00 4c 89 8d 58 d2 fc ff 4c 89 e1 4c 01 c9 48 89 8d 20 d2 fc ff 4d 89 cb 4d 29 d3 0f b6
0x1f80: c0 41 89 c0 4c 89 c0 49 0f af c3 4c 01 d0 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 04 00 4c 89 e0
0x1fa0: 4c 01 c0 0f ae 38 8b 85 f0 05 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c1 49 81 e9 00 01 00
0x1fc0: 00 4c 89 e0 4c 01 c0 48 89 85 48 c2 fc ff 4d 89 e0 4d 01 c8 0f ae 38 8b 85 f4 05 ff ff 48 83 c0
0x1fe0: 01 4c 69 c8 c0 01 00 00 4d 89 ca 49 81 ea 00 01 00 00 4c 89 e0 4c 01 c8 48 89 85 50 c2 fc ff 4d
0x2000: 89 e1 4d 01 d1 0f ae 38 0f ae f0 e8 80 41 11 00 48 8b 85 b8 fc fe ff 0f ae f0 8a 48 01 c0 e9 05
0x2020: 80 e1 01 88 8d 47 07 fd ff 8b 95 50 fe fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 78 07 fd
0x2040: ff 4c 89 e7 4c 01 cf 48 89 bd 48 07 fd ff 8b 95 54 fe fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c
0x2060: 89 85 88 07 fd ff 4c 89 e6 4c 01 c6 48 89 b5 50 07 fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89
0x2080: d1 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39
0x20a0: 8a 40 05 c0 e8 02 24 01 88 85 27 da fc ff 8b 8d 38 ff fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c
0x20c0: 89 95 e8 d9 fc ff 4c 89 e2 4c 01 d2 48 89 95 f8 d9 fc ff 8b 8d 3c ff fe ff 48 83 c1 01 4c 69 c9
0x20e0: c0 01 00 00 4c 89 8d f0 d9 fc ff 4c 89 e1 4c 01 c9 48 89 8d 28 da fc ff 4d 89 cb 4d 29 d3 0f b6
0x2100: c0 41 89 c0 4c 89 c0 49 0f af c3 4c 01 d0 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 04 00 4c 89 e0
0x2120: 4c 01 c0 0f ae 38 8b 85 f8 05 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c1 49 81 e9 00 01 00
0x2140: 00 4c 89 e0 4c 01 c0 48 89 85 58 c2 fc ff 4d 89 e0 4d 01 c8 0f ae 38 8b 85 fc 05 ff ff 48 83 c0
0x2160: 01 4c 69 c8 c0 01 00 00 4d 89 ca 49 81 ea 00 01 00 00 4c 89 e0 4c 01 c8 48 89 85 60 c2 fc ff 4d
0x2180: 89 e1 4d 01 d1 0f ae 38 0f ae f0 e8 00 40 11 00 48 8b 85 b8 fc fe ff 0f ae f0 8a 08 c0 e9 04 80
0x21a0: e1 01 88 8d ff 08 fd ff 8b 95 08 fe fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d 30 09 fd ff
0x21c0: 4c 89 e7 4c 01 cf 48 89 bd 08 09 fd ff 8b 95 0c fe fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89
0x21e0: 85 00 09 fd ff 4c 89 e6 4c 01 c6 48 89 b5 10 09 fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1
0x2200: 49 0f af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39 8a
0x2220: 40 04 d0 e8 24 01 88 85 47 d0 fc ff 8b 8d f0 fe fe ff 48 83 c1 01 4c 69 d1 c0 01 00 00 4c 89 95
0x2240: 78 d0 fc ff 4c 89 e2 4c 01 d2 48 89 95 48 d0 fc ff 8b 8d f4 fe fe ff 48 83 c1 01 4c 69 c9 c0 01
0x2260: 00 00 4c 89 8d 88 d0 fc ff 4c 89 e1 4c 01 c9 48 89 8d 50 d0 fc ff 4d 89 cb 4d 29 d3 0f b6 c0 41
0x2280: 89 c0 4c 89 c0 49 0f af c3 4c 01 d0 4d 29 ca 4d 0f af c2 4d 01 c8 41 c6 04 04 00 4c 89 e0 4c 01
0x22a0: c0 0f ae 38 8b 85 28 06 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c1 49 81 e9 00 01 00 00 4c
0x22c0: 89 e0 4c 01 c0 48 89 85 68 c2 fc ff 4d 89 e0 4d 01 c8 0f ae 38 8b 85 2c 06 ff ff 48 83 c0 01 4c
0x22e0: 69 c8 c0 01 00 00 4d 89 ca 49 81 ea 00 01 00 00 4c 89 e0 4c 01 c8 48 89 85 70 c2 fc ff 4d 89 e1
0x2300: 4d 01 d1 0f ae 38 0f ae f0 e8 82 3e 11 00 48 8b 85 b8 fc fe ff 0f ae f0 8a 08 c0 e9 03 80 e1 01
0x2320: 88 8d 6f 08 fd ff 8b 95 00 fe fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d a0 08 fd ff 4c 89
0x2340: e7 4c 01 cf 48 89 bd 78 08 fd ff 8b 95 04 fe fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89 85 70
0x2360: 08 fd ff 4c 89 e6 4c 01 c6 48 89 b5 80 08 fd ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f
0x2380: af ca 4c 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39 44 8a 40
0x23a0: 04 41 80 e0 01 44 88 85 57 d9 fc ff 8b 8d e8 fe fe ff 48 83 c1 01 4c 69 d9 c0 01 00 00 4c 89 9d
0x23c0: 18 d9 fc ff 4c 89 e2 4c 01 da 48 89 95 28 d9 fc ff 8b 8d ec fe fe ff 48 83 c1 01 4c 69 d1 c0 01
0x23e0: 00 00 4c 89 95 20 d9 fc ff 4c 89 e1 4c 01 d1 48 89 8d 58 d9 fc ff 4c 89 d3 4c 29 db 45 0f b6 c0
0x2400: 45 89 c1 4d 89 c8 4c 0f af c3 4d 01 d8 4d 29 d3 4d 0f af cb 4d 01 d1 43 c6 04 04 00 4d 89 e0 4d
0x2420: 01 c8 41 0f ae 38 8a 40 07 c0 e8 07 24 01 88 85 9f c8 fc ff 44 8b 85 e0 ff fe ff 49 83 c0 01 49
0x2440: 69 d8 c0 01 00 00 48 89 9d a0 c8 fc ff 4d 89 e0 49 01 d8 4c 89 85 68 c8 fc ff 44 8b 8d e4 ff fe
0x2460: ff 49 83 c1 01 4d 69 d9 c0 01 00 00 4c 89 9d b0 c8 fc ff 4d 89 e1 4d 01 d9 4c 89 8d 70 c8 fc ff
0x2480: 4d 89 df 49 29 df 0f b6 c0 41 89 c2 4c 89 d0 49 0f af c7 48 01 d8 4c 29 db 4c 0f af d3 4d 01 da
0x24a0: 41 c6 04 04 00 4c 89 e0 4c 01 d0 0f ae 38 8b 85 48 07 ff ff 48 83 c0 01 4c 69 d0 c0 01 00 00 4d
0x24c0: 89 d3 49 81 eb 00 01 00 00 4c 89 e0 4c 01 d0 48 89 85 b0 c4 fc ff 4d 89 e2 4d 01 da 0f ae 38 8b
0x24e0: 85 4c 07 ff ff 48 83 c0 01 48 69 c0 c0 01 00 00 48 89 c3 48 81 eb 00 01 00 00 4d 89 e3 49 01 c3
0x2500: 4c 89 9d b8 c4 fc ff 4c 89 e0 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24
0x2520: 08 e8 9a 39 11 00 48 8b 85 b0 fc fe ff 48 83 c4 10 0f ae f0 8a 48 02 c0 e9 02 80 e1 01 8b 95 78
0x2540: fd fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 e7 4c 01 cf 8b 95 7c fd fe ff 48 83 c2 01 4c 69
0x2560: c2 c0 01 00 00 4c 89 e6 4c 01 c6 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c 01 c9
0x2580: 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39 8a 08 80 e1 01 88 8d 27
0x25a0: d0 fc ff 8b 95 e8 fc fe ff 48 83 c2 01 4c 69 ca c0 01 00 00 4c 89 8d e8 cf fc ff 4c 89 e2 4c 01
0x25c0: ca 48 89 95 f8 cf fc ff 8b 95 ec fc fe ff 48 83 c2 01 4c 69 c2 c0 01 00 00 4c 89 85 f0 cf fc ff
0x25e0: 4c 89 e2 4c 01 c2 48 89 95 28 d0 fc ff 4d 89 c2 4d 29 ca 0f b6 c9 89 ca 48 89 d1 49 0f af ca 4c
0x2600: 01 c9 4d 29 c1 49 0f af d1 4c 01 c2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39 8a 48 01 c0 e9 02
0x2620: 80 e1 01 88 8d 0f d1 fc ff 8b 95 38 fd fe ff 48 83 c2 01 4c 69 da c0 01 00 00 4c 89 9d d0 d0 fc
0x2640: ff 4d 89 e0 4d 01 d8 4c 89 85 e0 d0 fc ff 8b 95 3c fd fe ff 48 83 c2 01 4c 69 d2 c0 01 00 00 4c
0x2660: 89 95 d8 d0 fc ff 4d 89 e1 4d 01 d1 4c 89 8d 10 d1 fc ff 4c 89 d3 4c 29 db 0f b6 c9 89 ca 48 89
0x2680: d1 48 0f af cb 4c 01 d9 4d 29 d3 49 0f af d3 4c 01 d2 41 c6 04 0c 00 4c 89 e1 48 01 d1 0f ae 39
0x26a0: 8a 00 d0 e8 24 01 88 85 97 d0 fc ff 8b 8d f0 fc fe ff 48 83 c1 01 48 69 d9 c0 01 00 00 48 89 9d
0x26c0: 98 d0 fc ff 4d 89 e3 49 01 db 4c 89 9d 58 d0 fc ff 8b 8d f4 fc fe ff 48 83 c1 01 4c 69 f9 c0 01
0x26e0: 00 00 4c 89 bd a8 d0 fc ff 4c 89 e1 4c 01 f9 48 89 8d b8 d0 fc ff 4c 89 fa 48 29 da 0f b6 c0 89
0x2700: c1 48 89 c8 48 0f af c2 48 01 d8 48 89 da 4c 29 fa 48 0f af ca 4c 01 f9 41 c6 04 04 00 4c 89 e0
0x2720: 48 01 c8 0f ae 38 8b 85 a0 13 ff ff 48 83 c0 01 48 69 d0 c0 01 00 00 48 89 d1 48 81 e9 00 01 00
0x2740: 00 4c 89 e0 48 01 d0 48 89 85 78 c2 fc ff 4d 89 e2 49 01 ca 0f ae 38 8b 85 a4 13 ff ff 48 83 c0
0x2760: 01 48 69 d0 c0 01 00 00 48 89 d1 48 81 e9 00 01 00 00 4c 89 e0 48 01 d0 48 8b 95 f8 cf fc ff 48
0x2780: 89 85 80 c2 fc ff 4c 89 e0 48 01 c8 48 8b 8d 80 c2 fc ff 0f ae 39 48 8b 8d 28 d0 fc ff 0f ae f0
0x27a0: 48 83 ec 20 4c 89 1c 24 4c 8b 9d b8 d0 fc ff 4c 89 5c 24 08 4c 89 54 24 10 48 89 44 24 18 e8 3d
0x27c0: 3c 11 00 48 8b 85 b0 fc fe ff 4c 8b 8d d0 d0 fc ff 4c 8b 85 d8 d0 fc ff 48 83 c4 20 0f ae f0 8a
0x27e0: 50 03 c0 ea 04 80 e2 01 8b 85 c8 fd fe ff 48 83 c0 01 48 69 c0 c0 01 00 00 4c 89 e7 48 01 c7
[... 1123699 bytes of F0 omitted ...]
0x114d72: 48 83 c0 01 4c 69 d8 c0 01 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 98 f9
0x114d92: fe ff 4d 01 d1 0f ae 38 0f ae f0 e8 ae 24 00 00 48 8b bd d0 f8 fe ff 48 8b b5 d8 f8 fe ff 48 8b
0x114db2: 95 e0 f8 fe ff 48 8b 8d e8 f8 fe ff 4c 8b 8d 50 f9 fe ff 0f ae f0 8b 85 00 00 ff ff 48 83 c0 01
0x114dd2: 4c 69 c0 c0 01 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 b8 f9 fe ff 4d 89
0x114df2: c8 4d 01 d0 0f ae 38 8b 85 04 00 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4d 89 da 49 81 ea 00 01
0x114e12: 00 00 4c 89 c8 4c 01 d8 48 89 85 a8 f9 fe ff 4d 01 d1 0f ae 38 0f ae f0 e8 21 24 00 00 48 8b bd
0x114e32: f0 f8 fe ff 48 8b b5 f8 f8 fe ff 48 8b 95 00 f9 fe ff 48 8b 8d 08 f9 fe ff 4c 8b 8d 50 f9 fe ff
0x114e52: 0f ae f0 8b 85 08 00 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89
0x114e72: c8 4c 01 c0 48 89 85 d0 f9 fe ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 0c 00 ff ff 48 83 c0 01 4c 69
0x114e92: d8 c0 01 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 c0 f9 fe ff 4d 01 d1 0f
0x114eb2: ae 38 0f ae f0 e8 94 23 00 00 48 8b bd 10 f9 fe ff 48 8b b5 18 f9 fe ff 48 8b 95 20 f9 fe ff 48
0x114ed2: 8b 8d 28 f9 fe ff 4c 8b 8d 50 f9 fe ff 0f ae f0 8b 85 10 00 ff ff 48 83 c0 01 4c 69 c0 c0 01 00
0x114ef2: 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 e8 f9 fe ff 4d 89 c8 4d 01 d0 0f ae
0x114f12: 38 8b 85 14 00 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c
0x114f32: 01 d8 48 89 85 d8 f9 fe ff 4d 01 d1 0f ae 38 0f ae f0 e8 07 23 00 00 48 8b bd 30 f9 fe ff 48 8b
0x114f52: b5 38 f9 fe ff 48 8b 95 40 f9 fe ff 48 8b 8d 48 f9 fe ff 4c 8b 8d 50 f9 fe ff 0f ae f0 8b 85 18
0x114f72: 00 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c2 49 81 ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89
0x114f92: 85 00 fa fe ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 1c 00 ff ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4d
0x114fb2: 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 f0 f9 fe ff 4d 01 d1 0f ae 38 0f ae f0 e8
0x114fd2: 7a 22 00 00 4c 8b 8d 50 f9 fe ff 48 8b bd 58 f9 fe ff 48 8b b5 60 f9 fe ff 48 8b 95 68 f9 fe ff
0x114ff2: 48 8b 8d 70 f9 fe ff 0f ae f0 8b 85 20 00 ff ff 48 83 c0 01 4c 69 c0 c0 01 00 00 4d 89 c2 49 81
0x115012: ea 00 01 00 00 4c 89 c8 4c 01 c0 48 89 85 18 fa fe ff 4d 89 c8 4d 01 d0 0f ae 38 8b 85 24 00 ff
0x115032: ff 48 83 c0 01 4c 69 d8 c0 01 00 00 4d 89 da 49 81 ea 00 01 00 00 4c 89 c8 4c 01 d8 48 89 85 08
0x115052: fa fe ff 4d 01 d1 0f ae 38 0f ae f0 e8 ed 21 00 00 48 8b bd 78 f9 fe ff 0f ae f0 e8 0e 0e 00 00
0x115072: 48 8b bd 80 f9 fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 8f fc fe ff e8 f3 0d 00 00 48 8b bd 88 f9
0x115092: fe ff 8a 8d 8f fc fe ff 48 3d b5 00 00 00 0f 92 c0 30 c8 34 ff 88 85 6f fc fe ff e8 ce 0d 00 00
0x1150b2: 48 8b bd 90 f9 fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 90 fc fe ff e8 b3 0d 00 00 48 8b bd 98 f9
0x1150d2: fe ff 8a 95 90 fc fe ff 48 89 c1 8a 85 6f fc fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff
0x1150f2: 88 8d 70 fc fe ff 08 c8 88 85 b7 f9 fe ff e8 7b 0d 00 00 48 8b bd a0 f9 fe ff 48 3d b5 00 00 00
0x115112: 0f 92 c0 88 85 91 fc fe ff e8 60 0d 00 00 48 8b bd a8 f9 fe ff 8a 95 91 fc fe ff 48 89 c1 8a 85
0x115132: b7 f9 fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 71 fc fe ff 08 c8 88 85 cf f9 fe
0x115152: ff e8 28 0d 00 00 48 8b bd b8 f9 fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 92 fc fe ff e8 0d 0d 00
0x115172: 00 48 8b bd c0 f9 fe ff 8a 95 92 fc fe ff 48 89 c1 8a 85 cf f9 fe ff 48 81 f9 b5 00 00 00 0f 92
0x115192: c1 30 d1 80 f1 ff 88 8d 72 fc fe ff 08 c8 88 85 e7 f9 fe ff e8 d5 0c 00 00 48 8b bd d0 f9 fe ff
0x1151b2: 48 3d b5 00 00 00 0f 92 c0 88 85 93 fc fe ff e8 ba 0c 00 00 48 8b bd d8 f9 fe ff 8a 95 93 fc fe
0x1151d2: ff 48 89 c1 8a 85 e7 f9 fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 73 fc fe ff 08
0x1151f2: c8 88 85 ff f9 fe ff e8 82 0c 00 00 48 8b bd e8 f9 fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 94 fc
0x115212: fe ff e8 67 0c 00 00 48 8b bd f0 f9 fe ff 8a 95 94 fc fe ff 48 89 c1 8a 85 ff f9 fe ff 48 81 f9
0x115232: b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 74 fc fe ff 08 c8 88 85 17 fa fe ff e8 2f 0c 00 00 48
0x115252: 8b bd 00 fa fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 95 fc fe ff e8 14 0c 00 00 48 8b bd 08 fa fe
0x115272: ff 8a 95 95 fc fe ff 48 89 c1 8a 85 17 fa fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88
0x115292: 8d 75 fc fe ff 08 c8 88 85 2f fa fe ff e8 dc 0b 00 00 48 8b bd 18 fa fe ff 48 3d b5 00 00 00 0f
0x1152b2: 92 c0 88 85 96 fc fe ff e8 c1 0b 00 00 48 8b bd 20 fa fe ff 8a 95 96 fc fe ff 48 89 c1 8a 85 2f
0x1152d2: fa fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 76 fc fe ff 08 c8 88 85 47 fa fe ff
0x1152f2: e8 89 0b 00 00 48 8b bd 30 fa fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 97 fc fe ff e8 6e 0b 00 00
0x115312: 48 8b bd 38 fa fe ff 8a 95 97 fc fe ff 48 89 c1 8a 85 47 fa fe ff 48 81 f9 b5 00 00 00 0f 92 c1
0x115332: 30 d1 80 f1 ff 88 8d 77 fc fe ff 08 c8 88 85 5f fa fe ff e8 36 0b 00 00 48 8b bd 48 fa fe ff 48
0x115352: 3d b5 00 00 00 0f 92 c0 88 85 98 fc fe ff e8 1b 0b 00 00 48 8b bd 50 fa fe ff
[... 669 bytes of F0 omitted ...]
0x115609: 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 80 fc fe ff 08 c8 88 85 37 fb fe ff e8 55 08
0x115629: 00 00 48 8b bd 20 fb fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 a1 fc fe ff e8 3a 08 00 00 48 8b bd
0x115649: 28 fb fe ff 8a 95 a1 fc fe ff 48 89 c1 8a 85 37 fb fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80
0x115669: f1 ff 88 8d 81 fc fe ff 08 c8 88 85 4f fb fe ff e8 02 08 00 00 48 8b bd 38 fb fe ff 48 3d b5 00
0x115689: 00 00 0f 92 c0 88 85 a2 fc fe ff e8 e7 07 00 00 48 8b bd 40 fb fe ff 8a 95 a2 fc fe ff 48 89 c1
0x1156a9: 8a 85 4f fb fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 82 fc fe ff 08 c8 88 85 67
0x1156c9: fb fe ff e8 af 07 00 00 48 8b bd 50 fb fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 9f fc fe ff e8 94
0x1156e9: 07 00 00 48 8b bd 58 fb fe ff 8a 95 9f fc fe ff 48 89 c1 8a 85 67 fb fe ff 48 81 f9 b5 00 00 00
0x115709: 0f 92 c1 30 d1 80 f1 ff 88 8d 83 fc fe ff 08 c8 88 85 7f fb fe ff e8 5c 07 00 00 48 8b bd 68 fb
0x115729: fe ff 48 3d b5 00 00 00 41 0f 92 c5 e8 46 07 00 00 48 8b bd 70 fb fe ff 48 89 c1 8a 85 7f fb fe
0x115749: ff 48 81 f9 b5 00 00 00 0f 92 c1 44 30 e9 80 f1 ff 88 8d 84 fc fe ff 08 c8 88 85 97 fb fe ff e8
0x115769: 13 07 00 00 48 8b bd 80 fb fe ff 48 3d b5 00 00 00 41 0f 92 c4 e8 fd 06 00 00 48 8b bd 88 fb fe
0x115789: ff 48 89 c1 8a 85 97 fb fe ff 48 81 f9 b5 00 00 00 0f 92 c1 44 30 e1 80 f1 ff 88 8d 85 fc fe ff
0x1157a9: 08 c8 88 85 af fb fe ff e8 ca 06 00 00 48 8b bd 98 fb fe ff 48 3d b5 00 00 00 41 0f 92 c7 e8 b4
0x1157c9: 06 00 00 48 8b bd a0 fb fe ff 48 89 c1 8a 85 af fb fe ff 48 81 f9 b5 00 00 00 0f 92 c1 44 30 f9
0x1157e9: 80 f1 ff 88 8d 86 fc fe ff 08 c8 88 85 c7 fb fe ff e8 81 06 00 00 48 8b bd b0 fb fe ff 48 3d b5
0x115809: 00 00 00 0f 92 c0 88 85 67 fc fe ff e8 66 06 00 00 48 8b bd b8 fb fe ff 8a 95 67 fc fe ff 48 89
0x115829: c1 8a 85 c7 fb fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 87 fc fe ff 08 c8 88 85
0x115849: df fb fe ff e8 2e 06 00 00 48 8b bd c8 fb fe ff 48 3d b5 00 00 00 0f 92 c3 e8 19 06 00 00 48 8b
0x115869: bd d0 fb fe ff 48 89 c1 8a 85 df fb fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d9 80 f1 ff 88 8d 88
0x115889: fc fe ff 08 c8 88 85 f7 fb fe ff e8 e7 05 00 00 48 8b bd e0 fb fe ff 48 3d b5 00 00 00 0f 92 c0
0x1158a9: 88 85 68 fc fe ff e8 cc 05 00 00 48 8b bd e8 fb fe ff 8a 95 68 fc fe ff 48 89 c1 8a 85 f7 fb fe
0x1158c9: ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 89 fc fe ff 08 c8 88 85 0f fc fe ff e8 94
0x1158e9: 05 00 00 48 8b bd f8 fb fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 69 fc fe ff e8 79 05 00 00 48 8b
0x115909: bd 00 fc fe ff 8a 95 69 fc fe ff 48 89 c1 8a 85 0f fc fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1
0x115929: 80 f1 ff 88 8d 8a fc fe ff 08 c8 88 85 27 fc fe ff e8 41 05 00 00 48 8b bd 10 fc fe ff 48 3d b5
0x115949: 00 00 00 0f 92 c0 88 85 6a fc fe ff e8 26 05 00 00 48 8b bd 18 fc fe ff 8a 95 6a fc fe ff 48 89
0x115969: c1 8a 85 27 fc fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 8b fc fe ff 08 c8 88 85
0x115989: 3f fc fe ff e8 ee 04 00 00 48 8b bd 28 fc fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 6b fc fe ff e8
0x1159a9: d3 04 00 00 48 8b bd 30 fc fe ff 8a 95 6b fc fe ff 48 89 c1 8a 85 3f fc fe ff 48 81 f9 b5 00 00
0x1159c9: 00 0f 92 c1 30 d1 80 f1 ff 88 8d 8c fc fe ff 08 c8 88 85 57 fc fe ff e8 9b 04 00 00 48 8b bd 40
0x1159e9: fc fe ff 48 3d b5 00 00 00 0f 92 c0 88 85 6c fc fe ff e8 80 04 00 00 48 8b bd 48 fc fe ff 8a 95
0x115a09: 6c fc fe ff 48 89 c1 8a 85 57 fc fe ff 48 81 f9 b5 00 00 00 0f 92 c1 30 d1 80 f1 ff 88 8d 8d fc
0x115a29: fe ff 08 c8 88 85 6e fc fe ff e8 48 04 00 00 48 8b bd 58 fc fe ff 48 3d b5 00 00 00 0f 92 c0 88
0x115a49: 85 6d fc fe ff e8 2d 04 00 00 8a 95 67 fc fe ff 44 8a 9d 68 fc fe ff 44 8a 95 69 fc fe ff 44 8a
0x115a69: 8d 6a fc fe ff 44 8a 85 6b fc fe ff 40 8a bd 6c fc fe ff 40 8a b5 6d fc fe ff 48 89 c1 8a 85 6e
0x115a89: fc fe ff 48 81 f9 b5 00 00 00 0f 92 c1 40 30 f1 80 f1 ff 88 8d 8e fc fe ff 08 c8 8a 8d 6f fc fe
0x115aa9: ff 88 85 a3 fc fe ff 8a 85 70 fc fe ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 71 fc fe ff 24 01 c0 e0
0x115ac9: 02 08 c1 8a 85 72 fc fe ff 24 01 c0 e0 03 08 c1 8a 85 73 fc fe ff 24 01 c0 e0 04 08 c1 8a 85 74
0x115ae9: fc fe ff 24 01 c0 e0 05 08 c1 8a 85 75 fc fe ff 24 01 c0 e0 06 08 c1 8a 85 76 fc fe ff 24 01 c0
0x115b09: e0 07 08 c1 48 8b 85 c8 fc fe ff 88 08 8a 8d 77 fc fe ff 8a 85 78 fc fe ff 80 e1 01 24 01 d0 e0
0x115b29: 08 c1 8a 85 79 fc fe ff 24 01 c0 e0 02 08 c1 8a 85 7a fc fe ff 24 01 c0 e0 03 08 c1 8a 85 7b fc
0x115b49: fe ff 24 01 c0 e0 04 08 c1 8a 85 7c fc fe ff 24 01 c0 e0 05 08 c1 8a 85 7d fc fe ff 24 01 c0 e0
0x115b69: 06 08 c1 8a 85 7e fc fe ff 24 01 c0 e0 07 08 c1 48 8b 85 c8 fc fe ff 88 48 01 8a 8d 7f fc fe ff
0x115b89: 8a 85 80 fc fe ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 81 fc fe ff 24 01 c0 e0 02 08 c1 8a 85 82 fc
0x115ba9: fe ff 24 01 c0 e0 03 08 c1 8a 85 83 fc fe ff 24 01 c0 e0 04 08 c1 8a 85 84 fc fe ff 24 01 c0 e0
0x115bc9: 05 08 c1 8a 85 85 fc fe ff 24 01 c0 e0 06 08 c1 8a 85 86 fc fe ff 24 01 c0 e0 07 08 c1 48 8b 85
0x115be9: c8 fc fe ff 88 48 02 8a 8d 87 fc fe ff 8a 85 88 fc fe ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 89 fc
0x115c09: fe ff 24 01 c0 e0 02 08 c1 8a 85 8a fc fe ff 24 01 c0 e0 03 08 c1 8a 85 8b fc fe ff 24 01 c0 e0
0x115c29: 04 08 c1 8a 85 8c fc fe ff 24 01 c0 e0 05 08 c1 8a 85 8d fc fe ff 24 01 c0 e0 06 08 c1 8a 85 8e
0x115c49: fc fe ff 24 01 c0 e0 07 08 c1 48 8b 85 c8 fc fe ff 88 48 03 8a 8d 8f fc fe ff 8a 85 90 fc fe ff
0x115c69: 80 e1 01 24 01 d0 e0 08 c1 8a 85 91 fc fe ff 24 01 c0 e0 02 08 c1 8a 85 92 fc fe ff 24 01 c0 e0
0x115c89: 03 08 c1 8a 85 93 fc fe ff 24 01 c0 e0 04 08 c1 8a 85 94 fc fe ff 24 01 c0 e0 05 08 c1 8a 85 95
0x115ca9: fc fe ff 24 01 c0 e0 06 08 c1 8a 85 96 fc fe ff 24 01 c0 e0 07 08 c1 48 8b 85 c0 fc fe ff 88 08
0x115cc9: 8a 8d 97 fc fe ff 8a 85 98 fc fe ff 80 e1 01 24 01 d0 e0 08 c1 8a 85 99 fc fe ff 24 01 c0 e0 02
0x115ce9: 08 c1 8a 85 9a fc fe ff 24 01 c0 e0 03 08 c1 8a 85 9b fc fe ff 24 01 c0 e0 04 08 c1 8a 85 9c fc
0x115d09: fe ff 24 01 c0 e0 05 08 c1 8a 85 9d fc fe ff 24 01 c0 e0 06 08 c1 8a 85 9e fc fe ff 24 01 c0 e0
0x115d29: 07 08 c1 48 8b 85 c0 fc fe ff 88 48 01 8a 8d 9f fc fe ff 8a 85 a0 fc fe ff 41 80 e6 01 24 01 d0
0x115d49: e0 41 08 c6 8a 85 a1 fc fe ff 24 01 c0 e0 02 41 08 c6 8a 85 a2 fc fe ff 24 01 c0 e0 03 41 08 c6
0x115d69: 8a 85 a3 fc fe ff 80 e1 01 c0 e1 04 41 08 ce 48 8b 8d c0 fc fe ff 41 80 e5 01 41 c0 e5 05 45 08
0x115d89: ee 41 80 e4 01 41 c0 e4 06 45 08 e6 41 80 e7 01 41 c0 e7 07 45 08 fe 44 88 71 02 80 e2 01 80 e3
0x115da9: 01 d0 e3 08 da 41 80 e3 01 41 c0 e3 02 44 08 da 41 80 e2 01 41 c0 e2 03 44 08 d2 41 80 e1 01 41
0x115dc9: c0 e1 04 44 08 ca 41 80 e0 01 41 c0 e0 05 44 08 c2 40 80 e7 01 40 c0 e7 06 40 08 fa 40 80 e6 01
0x115de9: 40 c0 e6 07 40 08 f2 88 51 03 24 01 0f b6 c0 48 8d 65 d8 5b 41 5c 41 5d 41 5e 41 5f 5d c3

== F1  start 0x115e20  length 80 bytes ==
0x115e20: 48 c7 c1 99 3a 00 00 48 c7 c0 1b 14 00 00 48 c7 c2 f2 06 00 00 66 f7 f1 66 f7 f1 66 f7 f1 66 f7
0x115e40: f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 48
0x115e60: 01 14 24 c3 66 66 66 2e 0f 1f 84 00 00 00 00 00

== F2  start 0x115e80  length 40 bytes ==
0x115e80: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0x115ea0: 24 f8 48 8b 44 24 f8 c3

== F3  start 0x115ec0  length 694 bytes ==
0x115ec0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 40 ff ff ff
0x115ee0: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 4d 01 da 47
0x115f00: 8a 94 02 00 01 00 00 4d 8d 14 3f 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 37 49 01 da 47 8a 94
0x115f20: 02 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 49 01 da 47 8a 94 02 00
0x115f40: 01 00 00 4d 8d 14 3e 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 4d 01 da 47 8a 94 02 00 01 00
0x115f60: 00 4d 8d 14 36 49 01 da 47 8a 94 0a 00 01 00 00
0x115f70: [byte 90 repeated 512 times]
0x116170: 5b 41 5e 41 5f c3

== F4  start 0x116190  length 596 bytes ==
0x116190: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 7e fc ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x1161b0: b6 09 4c 8d 14 3b 47 8a 94 02 00 01 00 00 4c 8d 14 33 47 8a 94 0a 00 01 00 00 4d 8d 14 3b 47 8a
0x1161d0: 94 0a 00 01 00 00 4d 8d 14 33 47 8a 94 02 00 01 00 00
0x1161e2: [byte 90 repeated 512 times]
0x1163e2: 5b c3

== F5  start 0x116400  length 798 bytes ==
0x116400: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x116420: 8b 7c 24 38 4c 8b 74 24 30 e8 f2 f9 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x116440: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d
0x116460: 54 3d 00 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00
0x116480: 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 0a
0x1164a0: 00 01 00 00 4d 8d 54 35 00 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 49 01 da 4d 01 fa 47 8a
0x1164c0: 94 02 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 47 8a 94 0a
0x1164e0: 00 01 00 00 4d 8d 14 34 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 02 00 01
0x116500: 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00
0x116514: [byte 90 repeated 512 times]
0x116714: 5b 41 5c 41 5d 41 5e 41 5f c3

== F6  start 0x116730  length 572 bytes ==
0x116730: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 de f6 ff ff 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01
0x116750: 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00 45 8a 94 3b 00 01 00 00
0x11676a: [byte 90 repeated 512 times]
0x11696a: 5b c3

== F7  start 0x116980  length 606 bytes ==
0x116980: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 80 f4 ff ff
0x1169a0: 48 0f b6 3f 48 0f b6 36 45 8a 94 31 00 01 00 00 45 8a 94 38 00 01 00 00 44 8a 94 33 00 01 00 00
0x1169c0: 45 8a 94 3b 00 01 00 00 45 8a 94 37 00 01 00 00 45 8a 94 3e 00 01 00 00
0x1169d8: [byte 90 repeated 512 times]
0x116bd8: 5b 41 5e 41 5f c3

== F8  start 0x116bf0  length 694 bytes ==
0x116bf0: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 10 f2 ff ff
0x116c10: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 49 01 da 47
0x116c30: 8a 94 02 00 01 00 00 4d 8d 14 3f 4d 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 37 4d 01 da 47 8a 94
0x116c50: 02 00 01 00 00 4d 8d 14 37 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3e 4d 01 da 47 8a 94 02 00
0x116c70: 01 00 00 4d 8d 14 3e 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 36 49 01 da 47 8a 94 02 00 01 00
0x116c90: 00 4d 8d 14 36 4d 01 da 47 8a 94 0a 00 01 00 00
0x116ca0: [byte 90 repeated 512 times]
0x116ea0: 5b 41 5e 41 5f c3

== F9  start 0x116ec0  length 896 bytes ==
0x116ec0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x116ee0: 8b 7c 24 38 4c 8b 74 24 30 e8 32 ef ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x116f00: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x116f20: 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47
0x116f40: 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d
0x116f60: 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0x116f80: 4d 8d 54 35 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a
0x116fa0: 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d
0x116fc0: 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c
0x116fe0: 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00 00
0x117000: 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 0a
0x117020: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00
0x117036: [byte 90 repeated 512 times]
0x117236: 5b 41 5c 41 5d 41 5e 41 5f c3

== F10  start 0x117250  length 596 bytes ==
0x117250: 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 e8 be eb ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f
0x117270: b6 09 4c 8d 14 3b 47 8a 94 0a 00 01 00 00 4c 8d 14 33 47 8a 94 02 00 01 00 00 4d 8d 14 3b 47 8a
0x117290: 94 02 00 01 00 00 4d 8d 14 33 47 8a 94 0a 00 01 00 00
0x1172a2: [byte 90 repeated 512 times]
0x1174a2: 5b c3

== F11  start 0x1174c0  length 724 bytes ==
0x1174c0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x1174e0: 8b 7c 24 38 4c 8b 74 24 30 e8 32 e9 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x117500: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x117520: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47
0x117540: 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4f 8d 14 1c 47 8a
0x117560: 94 3a 00 01 00 00 4d 8d 14 1c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47 8a 94 0a 00 01 00 00 4d 8d
0x117580: 14 34 47 8a 94 02 00 01 00 00
0x11758a: [byte 90 repeated 512 times]
0x11778a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F12  start 0x1177b0  length 896 bytes ==
0x1177b0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x1177d0: 8b 7c 24 38 4c 8b 74 24 30 e8 42 e6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x1177f0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x117810: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47
0x117830: 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d
0x117850: 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a 94 02 00 01 00 00
0x117870: 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a
0x117890: 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d
0x1178b0: 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c
0x1178d0: 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00
0x1178f0: 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 fa 47 8a 94 0a
0x117910: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0x117926: [byte 90 repeated 512 times]
0x117b26: 5b 41 5c 41 5d 41 5e 41 5f c3

== F13  start 0x117b40  length 798 bytes ==
0x117b40: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x117b60: 8b 7c 24 38 4c 8b 74 24 30 e8 b2 e2 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x117b80: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d
0x117ba0: 54 3d 00 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00
0x117bc0: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 0a
0x117be0: 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a
0x117c00: 94 02 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 0a
0x117c20: 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 02 00 01
0x117c40: 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00
0x117c54: [byte 90 repeated 512 times]
0x117e54: 5b 41 5c 41 5d 41 5e 41 5f c3

== F14  start 0x117e70  length 798 bytes ==
0x117e70: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x117e90: 8b 7c 24 38 4c 8b 74 24 30 e8 82 df ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x117eb0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00
0x117ed0: 00 4d 8d 54 3d 00 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 49 01 da 47 8a 94 0a 00 01 00
0x117ef0: 00 4d 8d 54 35 00 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 47 8a 94 02 00 01 00
0x117f10: 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 fa 47 8a 94 02 00
0x117f30: 01 00 00 4d 8d 14 3c 49 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 4d 01 da 4d 01 f2 47 8a 94 0a
0x117f50: 00 01 00 00 4d 8d 14 34 4d 01 da 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 fa 47 8a 94
0x117f70: 0a 00 01 00 00 4d 8d 14 34 49 01 da 47 8a 94 0a 00 01 00 00
0x117f84: [byte 90 repeated 512 times]
0x118184: 5b 41 5c 41 5d 41 5e 41 5f c3

== F15  start 0x1181a0  length 724 bytes ==
0x1181a0: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x1181c0: 8b 7c 24 38 4c 8b 74 24 30 e8 52 dc ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x1181e0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00
0x118200: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47
0x118220: 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4f 8d 14 1c 47 8a
0x118240: 94 3a 00 01 00 00 4d 8d 14 1c 47 8a 94 32 00 01 00 00 4d 8d 14 3c 47 8a 94 02 00 01 00 00 4d 8d
0x118260: 14 34 47 8a 94 0a 00 01 00 00
0x11826a: [byte 90 repeated 512 times]
0x11846a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F16  start 0x118490  length 724 bytes ==
0x118490: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x1184b0: 8b 7c 24 38 4c 8b 74 24 30 e8 62 d9 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x1184d0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x1184f0: 00 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47
0x118510: 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 04 47 8a
0x118530: 94 1a 00 01 00 00 4f 8d 14 0c 45 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d
0x118550: 14 34 47 8a 94 3a 00 01 00 00
0x11855a: [byte 90 repeated 512 times]
0x11875a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F17  start 0x118780  length 724 bytes ==
0x118780: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x1187a0: 8b 7c 24 38 4c 8b 74 24 30 e8 72 d6 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x1187c0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 4d 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x1187e0: 00 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 54 35 00 4d 01 da 4d 01 f2 47
0x118800: 8a 94 02 00 01 00 00 4d 8d 54 35 00 49 01 da 4d 01 f2 47 8a 94 0a 00 01 00 00 4f 8d 14 04 45 8a
0x118820: 94 1a 00 01 00 00 4f 8d 14 0c 47 8a 94 1a 00 01 00 00 4d 8d 14 3c 47 8a 94 32 00 01 00 00 4d 8d
0x118840: 14 34 47 8a 94 3a 00 01 00 00
0x11884a: [byte 90 repeated 512 times]
0x118a4a: 5b 41 5c 41 5d 41 5e 41 5f c3

== F18  start 0x118a70  length 798 bytes ==
0x118a70: 41 57 41 56 41 55 41 54 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 6c 24 48 4c 8b 64 24 40 4c
0x118a90: 8b 7c 24 38 4c 8b 74 24 30 e8 82 d3 ff ff 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f
0x118ab0: b6 1b 48 0f b6 1b 4d 0f b6 36 4d 0f b6 3f 4d 8d 54 3d 00 49 01 da 4d 01 fa 47 8a 94 02 00 01 00
0x118ad0: 00 4d 8d 54 3d 00 4d 01 f2 47 8a 94 0a 00 01 00 00 4d 8d 54 3d 00 4d 01 da 47 8a 94 0a 00 01 00
0x118af0: 00 4d 8d 54 35 00 4d 01 f2 47 8a 94 02 00 01 00 00 4d 8d 54 35 00 4d 01 da 47 8a 94 02 00 01 00
0x118b10: 00 4d 8d 54 35 00 49 01 da 4d 01 fa 47 8a 94 0a 00 01 00 00 4d 8d 14 3c 4d 01 f2 47 8a 94 02 00
0x118b30: 01 00 00 4d 8d 14 3c 4d 01 da 47 8a 94 02 00 01 00 00 4d 8d 14 3c 49 01 da 4d 01 fa 47 8a 94 0a
0x118b50: 00 01 00 00 4d 8d 14 34 49 01 da 4d 01 fa 47 8a 94 02 00 01 00 00 4d 8d 14 34 4d 01 f2 47 8a 94
0x118b70: 0a 00 01 00 00 4d 8d 14 34 4d 01 da 47 8a 94 0a 00 01 00 00
0x118b84: [byte 90 repeated 512 times]
0x118d84: 5b 41 5c 41 5d 41 5e 41 5f c3
```

### disassembly.txt

```
== F0  start 0x1000  length 1134087 bytes ==
0x1000: push rbp
0x1001: mov rbp, rsp
0x1004: push r15
0x1006: push r14
0x1008: push r13
0x100a: push r12
0x100c: push rbx
0x100d: sub rsp, 0x33db8
0x1014: mov qword ptr [rbp - 0x10350], rdi
0x101b: mov qword ptr [rbp - 0x10348], rsi
0x1022: mov qword ptr [rbp - 0x10340], rdx
0x1029: mov qword ptr [rbp - 0x10338], rcx
0x1030: call import:rand
0x1035: mov dword ptr [rbp - 0x1032c], eax
0x103b: xor eax, eax
0x103d: mov dword ptr [rbp - 0x10330], eax
0x1043: mov ecx, dword ptr [rbp - 0x10330]
0x1049: movsxd rax, ecx
0x104c: mov dword ptr [rbp + rax*4 - 0x10328], ecx
0x1053: add ecx, 1
0x1056: xor eax, eax
0x1058: cmp ecx, 0x40c0
0x105e: mov dword ptr [rbp - 0x10330], ecx
0x1064: mov dword ptr [rbp - 0x10354], eax
0x106a: jne 0x1043
0x1070: mov edx, dword ptr [rbp - 0x10354]
0x1076: mov dword ptr [rbp - 0x1035c], edx
0x107c: mov eax, dword ptr [rbp - 0x1032c]
0x1082: mov dword ptr [rbp - 0x10358], eax
0x1088: mov ecx, 0x40c0
0x108d: sub ecx, edx
0x108f: xor edx, edx
0x1091: div ecx
0x1093: mov eax, dword ptr [rbp - 0x1035c]
0x1099: mov esi, edx
0x109b: mov edx, dword ptr [rbp - 0x10358]
0x10a1: mov ecx, eax
0x10a3: add ecx, esi
0x10a5: imul edx, edx, 0x19660d
0x10ab: add edx, 0x3c6ef35f
0x10b1: mov dword ptr [rbp - 0x1032c], edx
0x10b7: movsxd rdx, eax
0x10ba: mov esi, dword ptr [rbp + rdx*4 - 0x10328]
0x10c1: movsxd rdx, ecx
0x10c4: mov edx, dword ptr [rbp + rdx*4 - 0x10328]
0x10cb: movsxd rcx, ecx
0x10ce: mov dword ptr [rbp + rcx*4 - 0x10328], esi
0x10d5: movsxd rcx, eax
0x10d8: mov dword ptr [rbp + rcx*4 - 0x10328], edx
0x10df: add eax, 1
0x10e2: cmp eax, 0x40bf
0x10e7: mov dword ptr [rbp - 0x10354], eax
0x10ed: jne 0x1070
0x10f3: mov rax, qword ptr [rbp - 0x10348]
0x10fa: mov r12, rsp
0x10fd: add r12, -0x7151c0
0x1104: mov qword ptr [rbp - 0x106b0], r12
0x110b: mov rsp, r12
0x110e: mov cl, byte ptr [rax + 1]
0x1111: shr cl, 1
0x1113: and cl, 1
0x1116: mov byte ptr [rbp - 0x2f671], cl
0x111c: mov edx, dword ptr [rbp - 0x101d0]
0x1122: add rdx, 1
0x1126: imul r9, rdx, 0x1c0
0x112d: mov qword ptr [rbp - 0x2f640], r9
0x1134: mov rdi, r12
0x1137: add rdi, r9
0x113a: mov qword ptr [rbp - 0x2f668], rdi
0x1141: mov edx, dword ptr [rbp - 0x101cc]
0x1147: add rdx, 1
0x114b: imul r8, rdx, 0x1c0
0x1152: mov qword ptr [rbp - 0x2f670], r8
0x1159: mov rsi, r12
0x115c: add rsi, r8
0x115f: mov qword ptr [rbp - 0x2f660], rsi
0x1166: mov r10, r8
0x1169: sub r10, r9
0x116c: movzx ecx, cl
0x116f: mov edx, ecx
0x1171: mov rcx, rdx
0x1174: imul rcx, r10
0x1178: add rcx, r9
0x117b: sub r9, r8
0x117e: imul rdx, r9
0x1182: add rdx, r8
0x1185: mov byte ptr [r12 + rcx], 0
0x118a: mov rcx, r12
0x118d: add rcx, rdx
0x1190: clflush byte ptr [rcx]
0x1193: mov r8b, byte ptr [rax + 4]
0x1197: shr r8b, 6
0x119b: and r8b, 1
0x119f: mov byte ptr [rbp - 0x32b89], r8b
0x11a6: mov ecx, dword ptr [rbp - 0x100e8]
0x11ac: add rcx, 1
0x11b0: imul r11, rcx, 0x1c0
0x11b7: mov qword ptr [rbp - 0x32b58], r11
0x11be: mov rdx, r12
0x11c1: add rdx, r11
0x11c4: mov qword ptr [rbp - 0x32b88], rdx
0x11cb: mov ecx, dword ptr [rbp - 0x100e4]
0x11d1: add rcx, 1
0x11d5: imul r10, rcx, 0x1c0
0x11dc: mov qword ptr [rbp - 0x32b48], r10
0x11e3: mov rcx, r12
0x11e6: add rcx, r10
0x11e9: mov qword ptr [rbp - 0x32b80], rcx
0x11f0: mov rbx, r10
0x11f3: sub rbx, r11
0x11f6: movzx r8d, r8b
0x11fa: mov r9d, r8d
0x11fd: mov r8, r9
0x1200: imul r8, rbx
0x1204: add r8, r11
0x1207: sub r11, r10
0x120a: imul r9, r11
0x120e: add r9, r10
0x1211: mov byte ptr [r12 + r8], 0
0x1216: mov r8, r12
0x1219: add r8, r9
0x121c: clflush byte ptr [r8]
0x1220: mov al, byte ptr [rax + 6]
0x1223: shr al, 5
0x1226: and al, 1
0x1228: mov byte ptr [rbp - 0x334e9], al
0x122e: mov r8d, dword ptr [rbp - 0x10070]
0x1235: add r8, 1
0x1239: imul r14, r8, 0x1c0
0x1240: mov r8, r12
0x1243: add r8, r14
0x1246: mov qword ptr [rbp - 0x33520], r8
0x124d: mov r9d, dword ptr [rbp - 0x1006c]
0x1254: add r9, 1
0x1258: imul r13, r9, 0x1c0
0x125f: mov r9, r12
0x1262: add r9, r13
0x1265: mov qword ptr [rbp - 0x33518], r9
0x126c: mov r11, r13
0x126f: sub r11, r14
0x1272: movzx eax, al
0x1275: mov r10d, eax
0x1278: mov rax, r10
0x127b: imul rax, r11
0x127f: add rax, r14
0x1282: mov r11, r14
0x1285: sub r11, r13
0x1288: imul r10, r11
0x128c: add r10, r13
0x128f: mov byte ptr [r12 + rax], 0
0x1294: mov rax, r12
0x1297: add rax, r10
0x129a: clflush byte ptr [rax]
0x129d: mov eax, dword ptr [rbp - 0xfb30]
0x12a3: add rax, 1
0x12a7: imul r10, rax, 0x1c0
0x12ae: mov r11, r10
0x12b1: sub r11, 0x100
0x12b8: mov rax, r12
0x12bb: add rax, r10
0x12be: mov qword ptr [rbp - 0x33c78], rax
0x12c5: mov r10, r12
0x12c8: add r10, r11
0x12cb: clflush byte ptr [rax]
0x12ce: mov eax, dword ptr [rbp - 0xfb2c]
0x12d4: add rax, 1
0x12d8: imul rax, rax, 0x1c0
0x12df: mov rbx, rax
0x12e2: sub rbx, 0x100
0x12e9: mov r11, r12
0x12ec: add r11, rax
0x12ef: mov qword ptr [rbp - 0x33c70], r11
0x12f6: mov rax, r12
0x12f9: add rax, rbx
0x12fc: clflush byte ptr [r11]
0x1300: mfence
0x1303: sub rsp, 0x10
0x1307: mov qword ptr [rsp], r10
0x130b: mov qword ptr [rsp + 8], rax
0x1310: call F3
0x1315: mov rax, qword ptr [rbp - 0x10348]
0x131c: add rsp, 0x10
0x1320: mfence
0x1323: mov cl, byte ptr [rax + 1]
0x1326: and cl, 1
0x1329: mov byte ptr [rbp - 0x2f6b9], cl
0x132f: mov edx, dword ptr [rbp - 0x101d8]
0x1335: add rdx, 1
0x1339: imul r9, rdx, 0x1c0
0x1340: mov qword ptr [rbp - 0x2f688], r9
0x1347: mov rdi, r12
0x134a: add rdi, r9
0x134d: mov qword ptr [rbp - 0x2f6b0], rdi
0x1354: mov edx, dword ptr [rbp - 0x101d4]
0x135a: add rdx, 1
0x135e: imul r8, rdx, 0x1c0
0x1365: mov qword ptr [rbp - 0x2f6b8], r8
0x136c: mov rsi, r12
0x136f: add rsi, r8
0x1372: mov qword ptr [rbp - 0x2f6a8], rsi
0x1379: mov r10, r8
0x137c: sub r10, r9
0x137f: movzx ecx, cl
0x1382: mov edx, ecx
0x1384: mov rcx, rdx
0x1387: imul rcx, r10
0x138b: add rcx, r9
0x138e: sub r9, r8
0x1391: imul rdx, r9
0x1395: add rdx, r8
0x1398: mov byte ptr [r12 + rcx], 0
0x139d: mov rcx, r12
0x13a0: add rcx, rdx
0x13a3: clflush byte ptr [rcx]
0x13a6: mov r8b, byte ptr [rax + 4]
0x13aa: shr r8b, 5
0x13ae: and r8b, 1
0x13b2: mov byte ptr [rbp - 0x32631], r8b
0x13b9: mov ecx, dword ptr [rbp - 0x100f0]
0x13bf: add rcx, 1
0x13c3: imul r11, rcx, 0x1c0
0x13ca: mov qword ptr [rbp - 0x32670], r11
0x13d1: mov rdx, r12
0x13d4: add rdx, r11
0x13d7: mov qword ptr [rbp - 0x32660], rdx
0x13de: mov ecx, dword ptr [rbp - 0x100ec]
0x13e4: add rcx, 1
0x13e8: imul r10, rcx, 0x1c0
0x13ef: mov qword ptr [rbp - 0x32668], r10
0x13f6: mov rcx, r12
0x13f9: add rcx, r10
0x13fc: mov qword ptr [rbp - 0x32630], rcx
0x1403: mov rbx, r10
0x1406: sub rbx, r11
0x1409: movzx r8d, r8b
0x140d: mov r9d, r8d
0x1410: mov r8, r9
0x1413: imul r8, rbx
0x1417: add r8, r11
0x141a: sub r11, r10
0x141d: imul r9, r11
0x1421: add r9, r10
0x1424: mov byte ptr [r12 + r8], 0
0x1429: mov r8, r12
0x142c: add r8, r9
0x142f: clflush byte ptr [r8]
0x1433: mov al, byte ptr [rax + 6]
0x1436: shr al, 4
0x1439: and al, 1
0x143b: mov byte ptr [rbp - 0x33831], al
0x1441: mov r8d, dword ptr [rbp - 0x10078]
0x1448: add r8, 1
0x144c: imul rbx, r8, 0x1c0
0x1453: mov qword ptr [rbp - 0x33830], rbx
0x145a: mov r8, r12
0x145d: add r8, rbx
0x1460: mov qword ptr [rbp - 0x33820], r8
0x1467: mov r9d, dword ptr [rbp - 0x10074]
0x146e: add r9, 1
0x1472: imul r11, r9, 0x1c0
0x1479: mov qword ptr [rbp - 0x33828], r11
0x1480: mov r9, r12
0x1483: add r9, r11
0x1486: mov qword ptr [rbp - 0x33818], r9
0x148d: mov r15, r11
0x1490: sub r15, rbx
0x1493: movzx eax, al
0x1496: mov r10d, eax
0x1499: mov rax, r10
0x149c: imul rax, r15
0x14a0: add rax, rbx
0x14a3: sub rbx, r11
0x14a6: imul r10, rbx
0x14aa: add r10, r11
0x14ad: mov byte ptr [r12 + rax], 0
0x14b2: mov rax, r12
0x14b5: add rax, r10
0x14b8: clflush byte ptr [rax]
0x14bb: mov eax, dword ptr [rbp - 0xfb28]
0x14c1: add rax, 1
0x14c5: imul r10, rax, 0x1c0
0x14cc: mov r11, r10
0x14cf: sub r11, 0x100
0x14d6: mov rax, r12
0x14d9: add rax, r10
0x14dc: mov qword ptr [rbp - 0x33c68], rax
0x14e3: mov r10, r12
0x14e6: add r10, r11
0x14e9: clflush byte ptr [rax]
0x14ec: mov eax, dword ptr [rbp - 0xfb24]
0x14f2: add rax, 1
0x14f6: imul rax, rax, 0x1c0
0x14fd: mov rbx, rax
0x1500: sub rbx, 0x100
0x1507: mov r11, r12
0x150a: add r11, rax
0x150d: mov qword ptr [rbp - 0x33c60], r11
0x1514: mov rax, r12
0x1517: add rax, rbx
0x151a: clflush byte ptr [r11]
0x151e: mfence
0x1521: sub rsp, 0x10
0x1525: mov qword ptr [rsp], r10
0x1529: mov qword ptr [rsp + 8], rax
0x152e: call F3
0x1533: mov rax, qword ptr [rbp - 0x10348]
0x153a: add rsp, 0x10
0x153e: mfence
0x1541: mov cl, byte ptr [rax + 1]
0x1544: shr cl, 2
0x1547: and cl, 1
0x154a: mov byte ptr [rbp - 0x2f949], cl
0x1550: mov edx, dword ptr [rbp - 0x101c8]
0x1556: add rdx, 1
0x155a: imul r9, rdx, 0x1c0
0x1561: mov qword ptr [rbp - 0x2f918], r9
0x1568: mov rdi, r12
0x156b: add rdi, r9
0x156e: mov qword ptr [rbp - 0x2f940], rdi
0x1575: mov edx, dword ptr [rbp - 0x101c4]
0x157b: add rdx, 1
0x157f: imul r8, rdx, 0x1c0
0x1586: mov qword ptr [rbp - 0x2f948], r8
0x158d: mov rsi, r12
0x1590: add rsi, r8
0x1593: mov qword ptr [rbp - 0x2f938], rsi
0x159a: mov r10, r8
0x159d: sub r10, r9
0x15a0: movzx ecx, cl
0x15a3: mov edx, ecx
0x15a5: mov rcx, rdx
0x15a8: imul rcx, r10
0x15ac: add rcx, r9
0x15af: sub r9, r8
0x15b2: imul rdx, r9
0x15b6: add rdx, r8
0x15b9: mov byte ptr [r12 + rcx], 0
0x15be: mov rcx, r12
0x15c1: add rcx, rdx
0x15c4: clflush byte ptr [rcx]
0x15c7: mov r8b, byte ptr [rax + 4]
0x15cb: shr r8b, 7
0x15cf: and r8b, 1
0x15d3: mov byte ptr [rbp - 0x32d01], r8b
0x15da: mov ecx, dword ptr [rbp - 0x100e0]
0x15e0: add rcx, 1
0x15e4: imul r11, rcx, 0x1c0
0x15eb: mov qword ptr [rbp - 0x32cd0], r11
0x15f2: mov rdx, r12
0x15f5: add rdx, r11
0x15f8: mov qword ptr [rbp - 0x32d00], rdx
0x15ff: mov ecx, dword ptr [rbp - 0x100dc]
0x1605: add rcx, 1
0x1609: imul r10, rcx, 0x1c0
0x1610: mov qword ptr [rbp - 0x32cc0], r10
0x1617: mov rcx, r12
0x161a: add rcx, r10
0x161d: mov qword ptr [rbp - 0x32cf8], rcx
0x1624: mov rbx, r10
0x1627: sub rbx, r11
0x162a: movzx r8d, r8b
0x162e: mov r9d, r8d
0x1631: mov r8, r9
0x1634: imul r8, rbx
0x1638: add r8, r11
0x163b: sub r11, r10
0x163e: imul r9, r11
0x1642: add r9, r10
0x1645: mov byte ptr [r12 + r8], 0
0x164a: mov r8, r12
0x164d: add r8, r9
0x1650: clflush byte ptr [r8]
0x1654: mov al, byte ptr [rax + 6]
0x1657: shr al, 6
0x165a: and al, 1
0x165c: mov byte ptr [rbp - 0x337b1], al
0x1662: mov r8d, dword ptr [rbp - 0x10068]
0x1669: add r8, 1
0x166d: imul rbx, r8, 0x1c0
0x1674: mov qword ptr [rbp - 0x33780], rbx
0x167b: mov r8, r12
0x167e: add r8, rbx
0x1681: mov qword ptr [rbp - 0x337b0], r8
0x1688: mov r9d, dword ptr [rbp - 0x10064]
0x168f: add r9, 1
0x1693: imul r11, r9, 0x1c0
0x169a: mov qword ptr [rbp - 0x33770], r11
0x16a1: mov r9, r12
0x16a4: add r9, r11
0x16a7: mov qword ptr [rbp - 0x337a8], r9
0x16ae: mov r15, r11
0x16b1: sub r15, rbx
0x16b4: movzx eax, al
0x16b7: mov r10d, eax
0x16ba: mov rax, r10
0x16bd: imul rax, r15
0x16c1: add rax, rbx
0x16c4: sub rbx, r11
0x16c7: imul r10, rbx
0x16cb: add r10, r11
0x16ce: mov byte ptr [r12 + rax], 0
0x16d3: mov rax, r12
0x16d6: add rax, r10
0x16d9: clflush byte ptr [rax]
0x16dc: mov eax, dword ptr [rbp - 0xfb10]
0x16e2: add rax, 1
0x16e6: imul r10, rax, 0x1c0
0x16ed: mov r11, r10
0x16f0: sub r11, 0x100
0x16f7: mov rax, r12
0x16fa: add rax, r10
0x16fd: mov qword ptr [rbp - 0x33c58], rax
0x1704: mov r10, r12
0x1707: add r10, r11
0x170a: clflush byte ptr [rax]
0x170d: mov eax, dword ptr [rbp - 0xfb0c]
0x1713: add rax, 1
0x1717: imul rax, rax, 0x1c0
0x171e: mov rbx, rax
0x1721: sub rbx, 0x100
0x1728: mov r11, r12
0x172b: add r11, rax
0x172e: mov qword ptr [rbp - 0x33c50], r11
0x1735: mov rax, r12
0x1738: add rax, rbx
0x173b: clflush byte ptr [r11]
0x173f: mfence
0x1742: sub rsp, 0x10
0x1746: mov qword ptr [rsp], r10
0x174a: mov qword ptr [rsp + 8], rax
0x174f: call F3
0x1754: mov rax, qword ptr [rbp - 0x10348]
0x175b: add rsp, 0x10
0x175f: mfence
0x1762: mov cl, byte ptr [rax + 1]
0x1765: shr cl, 7
0x1768: and cl, 1
0x176b: mov byte ptr [rbp - 0x2f749], cl
0x1771: mov edx, dword ptr [rbp - 0x101a0]
0x1777: add rdx, 1
0x177b: imul r9, rdx, 0x1c0
0x1782: mov qword ptr [rbp - 0x2f718], r9
0x1789: mov rdi, r12
0x178c: add rdi, r9
0x178f: mov qword ptr [rbp - 0x2f740], rdi
0x1796: mov edx, dword ptr [rbp - 0x1019c]
0x179c: add rdx, 1
0x17a0: imul r8, rdx, 0x1c0
0x17a7: mov qword ptr [rbp - 0x2f748], r8
0x17ae: mov rsi, r12
0x17b1: add rsi, r8
0x17b4: mov qword ptr [rbp - 0x2f738], rsi
0x17bb: mov r10, r8
0x17be: sub r10, r9
0x17c1: movzx ecx, cl
0x17c4: mov edx, ecx
0x17c6: mov rcx, rdx
0x17c9: imul rcx, r10
0x17cd: add rcx, r9
0x17d0: sub r9, r8
0x17d3: imul rdx, r9
0x17d7: add rdx, r8
0x17da: mov byte ptr [r12 + rcx], 0
0x17df: mov rcx, r12
0x17e2: add rcx, rdx
0x17e5: clflush byte ptr [rcx]
0x17e8: mov r8b, byte ptr [rax + 5]
0x17ec: shr r8b, 4
0x17f0: and r8b, 1
0x17f4: mov byte ptr [rbp - 0x32459], r8b
0x17fb: mov ecx, dword ptr [rbp - 0x100b8]
0x1801: add rcx, 1
0x1805: imul r11, rcx, 0x1c0
0x180c: mov qword ptr [rbp - 0x32498], r11
0x1813: mov rdx, r12
0x1816: add rdx, r11
0x1819: mov qword ptr [rbp - 0x32488], rdx
0x1820: mov ecx, dword ptr [rbp - 0x100b4]
0x1826: add rcx, 1
0x182a: imul r10, rcx, 0x1c0
0x1831: mov qword ptr [rbp - 0x32490], r10
0x1838: mov rcx, r12
0x183b: add rcx, r10
0x183e: mov qword ptr [rbp - 0x32458], rcx
0x1845: mov rbx, r10
0x1848: sub rbx, r11
0x184b: movzx r8d, r8b
0x184f: mov r9d, r8d
0x1852: mov r8, r9
0x1855: imul r8, rbx
0x1859: add r8, r11
0x185c: sub r11, r10
0x185f: imul r9, r11
0x1863: add r9, r10
0x1866: mov byte ptr [r12 + r8], 0
0x186b: mov r8, r12
0x186e: add r8, r9
0x1871: clflush byte ptr [r8]
0x1875: mov al, byte ptr [rax + 7]
0x1878: shr al, 3
0x187b: and al, 1
0x187d: mov byte ptr [rbp - 0x33601], al
0x1883: mov r8d, dword ptr [rbp - 0x10040]
0x188a: add r8, 1
0x188e: imul rbx, r8, 0x1c0
0x1895: mov qword ptr [rbp - 0x33600], rbx
0x189c: mov r8, r12
0x189f: add r8, rbx
0x18a2: mov qword ptr [rbp - 0x335f0], r8
0x18a9: mov r9d, dword ptr [rbp - 0x1003c]
0x18b0: add r9, 1
0x18b4: imul r11, r9, 0x1c0
0x18bb: mov qword ptr [rbp - 0x335f8], r11
0x18c2: mov r9, r12
0x18c5: add r9, r11
0x18c8: mov qword ptr [rbp - 0x335e8], r9
0x18cf: mov r15, r11
0x18d2: sub r15, rbx
0x18d5: movzx eax, al
0x18d8: mov r10d, eax
0x18db: mov rax, r10
0x18de: imul rax, r15
0x18e2: add rax, rbx
0x18e5: sub rbx, r11
0x18e8: imul r10, rbx
0x18ec: add r10, r11
0x18ef: mov byte ptr [r12 + rax], 0
0x18f4: mov rax, r12
0x18f7: add rax, r10
0x18fa: clflush byte ptr [rax]
0x18fd: mov eax, dword ptr [rbp - 0xfb08]
0x1903: add rax, 1
0x1907: imul r10, rax, 0x1c0
0x190e: mov r11, r10
0x1911: sub r11, 0x100
0x1918: mov rax, r12
0x191b: add rax, r10
0x191e: mov qword ptr [rbp - 0x33c48], rax
0x1925: mov r10, r12
0x1928: add r10, r11
0x192b: clflush byte ptr [rax]
0x192e: mov eax, dword ptr [rbp - 0xfb04]
0x1934: add rax, 1
0x1938: imul rax, rax, 0x1c0
0x193f: mov rbx, rax
0x1942: sub rbx, 0x100
0x1949: mov r11, r12
0x194c: add r11, rax
0x194f: mov qword ptr [rbp - 0x33c40], r11
0x1956: mov rax, r12
0x1959: add rax, rbx
0x195c: clflush byte ptr [r11]
0x1960: mfence
0x1963: sub rsp, 0x10
0x1967: mov qword ptr [rsp], r10
0x196b: mov qword ptr [rsp + 8], rax
0x1970: call F3
0x1975: mov rax, qword ptr [rbp - 0x10348]
0x197c: add rsp, 0x10
0x1980: mfence
0x1983: mov cl, byte ptr [rax + 1]
0x1986: shr cl, 3
0x1989: and cl, 1
0x198c: mov byte ptr [rbp - 0x2f9d9], cl
0x1992: mov edx, dword ptr [rbp - 0x101c0]
0x1998: add rdx, 1
0x199c: imul r9, rdx, 0x1c0
0x19a3: mov qword ptr [rbp - 0x2f9a8], r9
0x19aa: mov rdi, r12
0x19ad: add rdi, r9
0x19b0: mov qword ptr [rbp - 0x2f9d0], rdi
0x19b7: mov edx, dword ptr [rbp - 0x101bc]
0x19bd: add rdx, 1
0x19c1: imul r8, rdx, 0x1c0
0x19c8: mov qword ptr [rbp - 0x2f9d8], r8
0x19cf: mov rsi, r12
0x19d2: add rsi, r8
0x19d5: mov qword ptr [rbp - 0x2f9c8], rsi
0x19dc: mov r10, r8
0x19df: sub r10, r9
0x19e2: movzx ecx, cl
0x19e5: mov edx, ecx
0x19e7: mov rcx, rdx
0x19ea: imul rcx, r10
0x19ee: add rcx, r9
0x19f1: sub r9, r8
0x19f4: imul rdx, r9
0x19f8: add rdx, r8
0x19fb: mov byte ptr [r12 + rcx], 0
0x1a00: mov rcx, r12
0x1a03: add rcx, rdx
0x1a06: clflush byte ptr [rcx]
0x1a09: mov al, byte ptr [rax + 5]
0x1a0c: and al, 1
0x1a0e: mov byte ptr [rbp - 0x32c71], al
0x1a14: mov ecx, dword ptr [rbp - 0x100d8]
0x1a1a: add rcx, 1
0x1a1e: imul r10, rcx, 0x1c0
0x1a25: mov qword ptr [rbp - 0x32c40], r10
0x1a2c: mov rdx, r12
0x1a2f: add rdx, r10
0x1a32: mov qword ptr [rbp - 0x32c70], rdx
0x1a39: mov ecx, dword ptr [rbp - 0x100d4]
0x1a3f: add rcx, 1
0x1a43: imul r9, rcx, 0x1c0
0x1a4a: mov qword ptr [rbp - 0x32c30], r9
0x1a51: mov rcx, r12
0x1a54: add rcx, r9
0x1a57: mov qword ptr [rbp - 0x32c68], rcx
0x1a5e: mov r11, r9
0x1a61: sub r11, r10
0x1a64: movzx eax, al
0x1a67: mov r8d, eax
0x1a6a: mov rax, r8
0x1a6d: imul rax, r11
0x1a71: add rax, r10
0x1a74: sub r10, r9
0x1a77: imul r8, r10
0x1a7b: add r8, r9
0x1a7e: mov byte ptr [r12 + rax], 0
0x1a83: mov rax, r12
0x1a86: add rax, r8
0x1a89: clflush byte ptr [rax]
0x1a8c: mov eax, dword ptr [rbp - 0xfad0]
0x1a92: add rax, 1
0x1a96: imul r8, rax, 0x1c0
0x1a9d: mov r9, r8
0x1aa0: sub r9, 0x100
0x1aa7: mov rax, r12
0x1aaa: add rax, r8
0x1aad: mov qword ptr [rbp - 0x33dd8], rax
0x1ab4: mov r8, r12
0x1ab7: add r8, r9
0x1aba: clflush byte ptr [rax]
0x1abd: mov eax, dword ptr [rbp - 0xfacc]
0x1ac3: add rax, 1
0x1ac7: imul r9, rax, 0x1c0
0x1ace: mov r10, r9
0x1ad1: sub r10, 0x100
0x1ad8: mov rax, r12
0x1adb: add rax, r9
0x1ade: mov qword ptr [rbp - 0x33dd0], rax
0x1ae5: mov r9, r12
0x1ae8: add r9, r10
0x1aeb: clflush byte ptr [rax]
0x1aee: mfence
0x1af1: call F4
0x1af6: mov rax, qword ptr [rbp - 0x10348]
0x1afd: mfence
0x1b00: mov cl, byte ptr [rax]
0x1b02: and cl, 1
0x1b05: mov byte ptr [rbp - 0x2f629], cl
0x1b0b: mov edx, dword ptr [rbp - 0x10218]
0x1b11: add rdx, 1
0x1b15: imul r9, rdx, 0x1c0
0x1b1c: mov qword ptr [rbp - 0x2f5f8], r9
0x1b23: mov rdi, r12
0x1b26: add rdi, r9
0x1b29: mov qword ptr [rbp - 0x2f620], rdi
0x1b30: mov edx, dword ptr [rbp - 0x10214]
0x1b36: add rdx, 1
0x1b3a: imul r8, rdx, 0x1c0
0x1b41: mov qword ptr [rbp - 0x2f628], r8
0x1b48: mov rsi, r12
0x1b4b: add rsi, r8
0x1b4e: mov qword ptr [rbp - 0x2f618], rsi
0x1b55: mov r10, r8
0x1b58: sub r10, r9
0x1b5b: movzx ecx, cl
0x1b5e: mov edx, ecx
0x1b60: mov rcx, rdx
0x1b63: imul rcx, r10
0x1b67: add rcx, r9
0x1b6a: sub r9, r8
0x1b6d: imul rdx, r9
0x1b71: add rdx, r8
0x1b74: mov byte ptr [r12 + rcx], 0
0x1b79: mov rcx, r12
0x1b7c: add rcx, rdx
0x1b7f: clflush byte ptr [rcx]
0x1b82: mov r8b, byte ptr [rax + 5]
0x1b86: shr r8b, 5
0x1b8a: and r8b, 1
0x1b8e: mov byte ptr [rbp - 0x32401], r8b
0x1b95: mov ecx, dword ptr [rbp - 0x100b0]
0x1b9b: add rcx, 1
0x1b9f: imul r11, rcx, 0x1c0
0x1ba6: mov qword ptr [rbp - 0x32440], r11
0x1bad: mov rdx, r12
0x1bb0: add rdx, r11
0x1bb3: mov qword ptr [rbp - 0x32430], rdx
0x1bba: mov ecx, dword ptr [rbp - 0x100ac]
0x1bc0: add rcx, 1
0x1bc4: imul r10, rcx, 0x1c0
0x1bcb: mov qword ptr [rbp - 0x32438], r10
0x1bd2: mov rcx, r12
0x1bd5: add rcx, r10
0x1bd8: mov qword ptr [rbp - 0x32400], rcx
0x1bdf: mov rbx, r10
0x1be2: sub rbx, r11
0x1be5: movzx r8d, r8b
0x1be9: mov r9d, r8d
0x1bec: mov r8, r9
0x1bef: imul r8, rbx
0x1bf3: add r8, r11
0x1bf6: sub r11, r10
0x1bf9: imul r9, r11
0x1bfd: add r9, r10
0x1c00: mov byte ptr [r12 + r8], 0
0x1c05: mov r8, r12
0x1c08: add r8, r9
0x1c0b: clflush byte ptr [r8]
0x1c0f: mov al, byte ptr [rax + 7]
0x1c12: shr al, 4
0x1c15: and al, 1
0x1c17: mov byte ptr [rbp - 0x33539], al
0x1c1d: mov r8d, dword ptr [rbp - 0x10038]
0x1c24: add r8, 1
0x1c28: imul rbx, r8, 0x1c0
0x1c2f: mov qword ptr [rbp - 0x33500], rbx
0x1c36: mov r8, r12
0x1c39: add r8, rbx
0x1c3c: mov qword ptr [rbp - 0x33528], r8
0x1c43: mov r9d, dword ptr [rbp - 0x10034]
0x1c4a: add r9, 1
0x1c4e: imul r11, r9, 0x1c0
0x1c55: mov qword ptr [rbp - 0x33508], r11
0x1c5c: mov r9, r12
0x1c5f: add r9, r11
0x1c62: mov qword ptr [rbp - 0x334e8], r9
0x1c69: mov r15, r11
0x1c6c: sub r15, rbx
0x1c6f: movzx eax, al
0x1c72: mov r10d, eax
0x1c75: mov rax, r10
0x1c78: imul rax, r15
0x1c7c: add rax, rbx
0x1c7f: sub rbx, r11
0x1c82: imul r10, rbx
0x1c86: add r10, r11
0x1c89: mov byte ptr [r12 + rax], 0
0x1c8e: mov rax, r12
0x1c91: add rax, r10
0x1c94: clflush byte ptr [rax]
0x1c97: mov eax, dword ptr [rbp - 0xfac8]
0x1c9d: add rax, 1
0x1ca1: imul r10, rax, 0x1c0
0x1ca8: mov r11, r10
0x1cab: sub r11, 0x100
0x1cb2: mov rax, r12
0x1cb5: add rax, r10
0x1cb8: mov qword ptr [rbp - 0x33c20], rax
0x1cbf: mov r10, r12
0x1cc2: add r10, r11
0x1cc5: clflush byte ptr [rax]
0x1cc8: mov eax, dword ptr [rbp - 0xfac4]
0x1cce: add rax, 1
0x1cd2: imul rax, rax, 0x1c0
0x1cd9: mov rbx, rax
0x1cdc: sub rbx, 0x100
0x1ce3: mov r11, r12
0x1ce6: add r11, rax
0x1ce9: mov qword ptr [rbp - 0x33c18], r11
0x1cf0: mov rax, r12
0x1cf3: add rax, rbx
0x1cf6: clflush byte ptr [r11]
0x1cfa: mfence
0x1cfd: sub rsp, 0x10
0x1d01: mov qword ptr [rsp], r10
0x1d05: mov qword ptr [rsp + 8], rax
0x1d0a: call F3
0x1d0f: mov rax, qword ptr [rbp - 0x10348]
0x1d16: add rsp, 0x10
0x1d1a: mfence
0x1d1d: mov cl, byte ptr [rax]
0x1d1f: shr cl, 1
0x1d21: and cl, 1
0x1d24: mov byte ptr [rbp - 0x2f901], cl
0x1d2a: mov edx, dword ptr [rbp - 0x10210]
0x1d30: add rdx, 1
0x1d34: imul r9, rdx, 0x1c0
0x1d3b: mov qword ptr [rbp - 0x2f8d0], r9
0x1d42: mov rdi, r12
0x1d45: add rdi, r9
0x1d48: mov qword ptr [rbp - 0x2f8f8], rdi
0x1d4f: mov edx, dword ptr [rbp - 0x1020c]
0x1d55: add rdx, 1
0x1d59: imul r8, rdx, 0x1c0
0x1d60: mov qword ptr [rbp - 0x2f900], r8
0x1d67: mov rsi, r12
0x1d6a: add rsi, r8
0x1d6d: mov qword ptr [rbp - 0x2f8f0], rsi
0x1d74: mov r10, r8
0x1d77: sub r10, r9
0x1d7a: movzx ecx, cl
0x1d7d: mov edx, ecx
0x1d7f: mov rcx, rdx
0x1d82: imul rcx, r10
0x1d86: add rcx, r9
0x1d89: sub r9, r8
0x1d8c: imul rdx, r9
0x1d90: add rdx, r8
0x1d93: mov byte ptr [r12 + rcx], 0
0x1d98: mov rcx, r12
0x1d9b: add rcx, rdx
0x1d9e: clflush byte ptr [rcx]
0x1da1: mov al, byte ptr [rax + 5]
0x1da4: shr al, 6
0x1da7: and al, 1
0x1da9: mov byte ptr [rbp - 0x32581], al
0x1daf: mov ecx, dword ptr [rbp - 0x100a8]
0x1db5: add rcx, 1
0x1db9: imul r10, rcx, 0x1c0
0x1dc0: mov qword ptr [rbp - 0x325c0], r10
0x1dc7: mov rdx, r12
0x1dca: add rdx, r10
0x1dcd: mov qword ptr [rbp - 0x325b0], rdx
0x1dd4: mov ecx, dword ptr [rbp - 0x100a4]
0x1dda: add rcx, 1
0x1dde: imul r9, rcx, 0x1c0
0x1de5: mov qword ptr [rbp - 0x325b8], r9
0x1dec: mov rcx, r12
0x1def: add rcx, r9
0x1df2: mov qword ptr [rbp - 0x32580], rcx
0x1df9: mov r11, r9
0x1dfc: sub r11, r10
0x1dff: movzx eax, al
0x1e02: mov r8d, eax
0x1e05: mov rax, r8
0x1e08: imul rax, r11
0x1e0c: add rax, r10
0x1e0f: sub r10, r9
0x1e12: imul r8, r10
0x1e16: add r8, r9
0x1e19: mov byte ptr [r12 + rax], 0
0x1e1e: mov rax, r12
0x1e21: add rax, r8
0x1e24: clflush byte ptr [rax]
0x1e27: mov eax, dword ptr [rbp - 0xfa80]
0x1e2d: add rax, 1
0x1e31: imul r8, rax, 0x1c0
0x1e38: mov r9, r8
0x1e3b: sub r9, 0x100
0x1e42: mov rax, r12
0x1e45: add rax, r8
0x1e48: mov qword ptr [rbp - 0x33dc8], rax
0x1e4f: mov r8, r12
0x1e52: add r8, r9
0x1e55: clflush byte ptr [rax]
0x1e58: mov eax, dword ptr [rbp - 0xfa7c]
0x1e5e: add rax, 1
0x1e62: imul r9, rax, 0x1c0
0x1e69: mov r10, r9
0x1e6c: sub r10, 0x100
0x1e73: mov rax, r12
0x1e76: add rax, r9
0x1e79: mov qword ptr [rbp - 0x33dc0], rax
0x1e80: mov r9, r12
0x1e83: add r9, r10
0x1e86: clflush byte ptr [rax]
0x1e89: mfence
0x1e8c: call F4
0x1e91: mov rax, qword ptr [rbp - 0x10348]
0x1e98: mfence
0x1e9b: mov cl, byte ptr [rax]
0x1e9d: shr cl, 6
0x1ea0: and cl, 1
0x1ea3: mov byte ptr [rbp - 0x2f599], cl
0x1ea9: mov edx, dword ptr [rbp - 0x101e8]
0x1eaf: add rdx, 1
0x1eb3: imul r9, rdx, 0x1c0
0x1eba: mov qword ptr [rbp - 0x2f568], r9
0x1ec1: mov rdi, r12
0x1ec4: add rdi, r9
0x1ec7: mov qword ptr [rbp - 0x2f590], rdi
0x1ece: mov edx, dword ptr [rbp - 0x101e4]
0x1ed4: add rdx, 1
0x1ed8: imul r8, rdx, 0x1c0
0x1edf: mov qword ptr [rbp - 0x2f598], r8
0x1ee6: mov rsi, r12
0x1ee9: add rsi, r8
0x1eec: mov qword ptr [rbp - 0x2f588], rsi
0x1ef3: mov r10, r8
0x1ef6: sub r10, r9
0x1ef9: movzx ecx, cl
0x1efc: mov edx, ecx
0x1efe: mov rcx, rdx
0x1f01: imul rcx, r10
0x1f05: add rcx, r9
0x1f08: sub r9, r8
0x1f0b: imul rdx, r9
0x1f0f: add rdx, r8
0x1f12: mov byte ptr [r12 + rcx], 0
0x1f17: mov rcx, r12
0x1f1a: add rcx, rdx
0x1f1d: clflush byte ptr [rcx]
0x1f20: mov al, byte ptr [rax + 4]
0x1f23: shr al, 3
0x1f26: and al, 1
0x1f28: mov byte ptr [rbp - 0x32de9], al
0x1f2e: mov ecx, dword ptr [rbp - 0x10100]
0x1f34: add rcx, 1
0x1f38: imul r10, rcx, 0x1c0
0x1f3f: mov qword ptr [rbp - 0x32db8], r10
0x1f46: mov rdx, r12
0x1f49: add rdx, r10
0x1f4c: mov qword ptr [rbp - 0x32de8], rdx
0x1f53: mov ecx, dword ptr [rbp - 0x100fc]
0x1f59: add rcx, 1
0x1f5d: imul r9, rcx, 0x1c0
0x1f64: mov qword ptr [rbp - 0x32da8], r9
0x1f6b: mov rcx, r12
0x1f6e: add rcx, r9
0x1f71: mov qword ptr [rbp - 0x32de0], rcx
0x1f78: mov r11, r9
0x1f7b: sub r11, r10
0x1f7e: movzx eax, al
0x1f81: mov r8d, eax
0x1f84: mov rax, r8
0x1f87: imul rax, r11
0x1f8b: add rax, r10
0x1f8e: sub r10, r9
0x1f91: imul r8, r10
0x1f95: add r8, r9
0x1f98: mov byte ptr [r12 + rax], 0
0x1f9d: mov rax, r12
0x1fa0: add rax, r8
0x1fa3: clflush byte ptr [rax]
0x1fa6: mov eax, dword ptr [rbp - 0xfa10]
0x1fac: add rax, 1
0x1fb0: imul r8, rax, 0x1c0
0x1fb7: mov r9, r8
0x1fba: sub r9, 0x100
0x1fc1: mov rax, r12
0x1fc4: add rax, r8
0x1fc7: mov qword ptr [rbp - 0x33db8], rax
0x1fce: mov r8, r12
0x1fd1: add r8, r9
0x1fd4: clflush byte ptr [rax]
0x1fd7: mov eax, dword ptr [rbp - 0xfa0c]
0x1fdd: add rax, 1
0x1fe1: imul r9, rax, 0x1c0
0x1fe8: mov r10, r9
0x1feb: sub r10, 0x100
0x1ff2: mov rax, r12
0x1ff5: add rax, r9
0x1ff8: mov qword ptr [rbp - 0x33db0], rax
0x1fff: mov r9, r12
0x2002: add r9, r10
0x2005: clflush byte ptr [rax]
0x2008: mfence
0x200b: call F4
0x2010: mov rax, qword ptr [rbp - 0x10348]
0x2017: mfence
0x201a: mov cl, byte ptr [rax + 1]
0x201d: shr cl, 5
0x2020: and cl, 1
0x2023: mov byte ptr [rbp - 0x2f8b9], cl
0x2029: mov edx, dword ptr [rbp - 0x101b0]
0x202f: add rdx, 1
0x2033: imul r9, rdx, 0x1c0
0x203a: mov qword ptr [rbp - 0x2f888], r9
0x2041: mov rdi, r12
0x2044: add rdi, r9
0x2047: mov qword ptr [rbp - 0x2f8b8], rdi
0x204e: mov edx, dword ptr [rbp - 0x101ac]
0x2054: add rdx, 1
0x2058: imul r8, rdx, 0x1c0
0x205f: mov qword ptr [rbp - 0x2f878], r8
0x2066: mov rsi, r12
0x2069: add rsi, r8
0x206c: mov qword ptr [rbp - 0x2f8b0], rsi
0x2073: mov r10, r8
0x2076: sub r10, r9
0x2079: movzx ecx, cl
0x207c: mov edx, ecx
0x207e: mov rcx, rdx
0x2081: imul rcx, r10
0x2085: add rcx, r9
0x2088: sub r9, r8
0x208b: imul rdx, r9
0x208f: add rdx, r8
0x2092: mov byte ptr [r12 + rcx], 0
0x2097: mov rcx, r12
0x209a: add rcx, rdx
0x209d: clflush byte ptr [rcx]
0x20a0: mov al, byte ptr [rax + 5]
0x20a3: shr al, 2
0x20a6: and al, 1
0x20a8: mov byte ptr [rbp - 0x325d9], al
0x20ae: mov ecx, dword ptr [rbp - 0x100c8]
0x20b4: add rcx, 1
0x20b8: imul r10, rcx, 0x1c0
0x20bf: mov qword ptr [rbp - 0x32618], r10
0x20c6: mov rdx, r12
0x20c9: add rdx, r10
0x20cc: mov qword ptr [rbp - 0x32608], rdx
0x20d3: mov ecx, dword ptr [rbp - 0x100c4]
0x20d9: add rcx, 1
0x20dd: imul r9, rcx, 0x1c0
0x20e4: mov qword ptr [rbp - 0x32610], r9
0x20eb: mov rcx, r12
0x20ee: add rcx, r9
0x20f1: mov qword ptr [rbp - 0x325d8], rcx
0x20f8: mov r11, r9
0x20fb: sub r11, r10
0x20fe: movzx eax, al
0x2101: mov r8d, eax
0x2104: mov rax, r8
0x2107: imul rax, r11
0x210b: add rax, r10
0x210e: sub r10, r9
0x2111: imul r8, r10
0x2115: add r8, r9
0x2118: mov byte ptr [r12 + rax], 0
0x211d: mov rax, r12
0x2120: add rax, r8
0x2123: clflush byte ptr [rax]
0x2126: mov eax, dword ptr [rbp - 0xfa08]
0x212c: add rax, 1
0x2130: imul r8, rax, 0x1c0
0x2137: mov r9, r8
0x213a: sub r9, 0x100
0x2141: mov rax, r12
0x2144: add rax, r8
0x2147: mov qword ptr [rbp - 0x33da8], rax
0x214e: mov r8, r12
0x2151: add r8, r9
0x2154: clflush byte ptr [rax]
0x2157: mov eax, dword ptr [rbp - 0xfa04]
0x215d: add rax, 1
0x2161: imul r9, rax, 0x1c0
0x2168: mov r10, r9
0x216b: sub r10, 0x100
0x2172: mov rax, r12
0x2175: add rax, r9
0x2178: mov qword ptr [rbp - 0x33da0], rax
0x217f: mov r9, r12
0x2182: add r9, r10
0x2185: clflush byte ptr [rax]
0x2188: mfence
0x218b: call F4
0x2190: mov rax, qword ptr [rbp - 0x10348]
0x2197: mfence
0x219a: mov cl, byte ptr [rax]
0x219c: shr cl, 4
0x219f: and cl, 1
0x21a2: mov byte ptr [rbp - 0x2f701], cl
0x21a8: mov edx, dword ptr [rbp - 0x101f8]
0x21ae: add rdx, 1
0x21b2: imul r9, rdx, 0x1c0
0x21b9: mov qword ptr [rbp - 0x2f6d0], r9
0x21c0: mov rdi, r12
0x21c3: add rdi, r9
0x21c6: mov qword ptr [rbp - 0x2f6f8], rdi
0x21cd: mov edx, dword ptr [rbp - 0x101f4]
0x21d3: add rdx, 1
0x21d7: imul r8, rdx, 0x1c0
0x21de: mov qword ptr [rbp - 0x2f700], r8
0x21e5: mov rsi, r12
0x21e8: add rsi, r8
0x21eb: mov qword ptr [rbp - 0x2f6f0], rsi
0x21f2: mov r10, r8
0x21f5: sub r10, r9
0x21f8: movzx ecx, cl
0x21fb: mov edx, ecx
0x21fd: mov rcx, rdx
0x2200: imul rcx, r10
0x2204: add rcx, r9
0x2207: sub r9, r8
0x220a: imul rdx, r9
0x220e: add rdx, r8
0x2211: mov byte ptr [r12 + rcx], 0
0x2216: mov rcx, r12
0x2219: add rcx, rdx
0x221c: clflush byte ptr [rcx]
0x221f: mov al, byte ptr [rax + 4]
0x2222: shr al, 1
0x2224: and al, 1
0x2226: mov byte ptr [rbp - 0x32fb9], al
0x222c: mov ecx, dword ptr [rbp - 0x10110]
0x2232: add rcx, 1
0x2236: imul r10, rcx, 0x1c0
0x223d: mov qword ptr [rbp - 0x32f88], r10
0x2244: mov rdx, r12
0x2247: add rdx, r10
0x224a: mov qword ptr [rbp - 0x32fb8], rdx
0x2251: mov ecx, dword ptr [rbp - 0x1010c]
0x2257: add rcx, 1
0x225b: imul r9, rcx, 0x1c0
0x2262: mov qword ptr [rbp - 0x32f78], r9
0x2269: mov rcx, r12
0x226c: add rcx, r9
0x226f: mov qword ptr [rbp - 0x32fb0], rcx
0x2276: mov r11, r9
0x2279: sub r11, r10
0x227c: movzx eax, al
0x227f: mov r8d, eax
0x2282: mov rax, r8
0x2285: imul rax, r11
0x2289: add rax, r10
0x228c: sub r10, r9
0x228f: imul r8, r10
0x2293: add r8, r9
0x2296: mov byte ptr [r12 + rax], 0
0x229b: mov rax, r12
0x229e: add rax, r8
0x22a1: clflush byte ptr [rax]
0x22a4: mov eax, dword ptr [rbp - 0xf9d8]
0x22aa: add rax, 1
0x22ae: imul r8, rax, 0x1c0
0x22b5: mov r9, r8
0x22b8: sub r9, 0x100
0x22bf: mov rax, r12
0x22c2: add rax, r8
0x22c5: mov qword ptr [rbp - 0x33d98], rax
0x22cc: mov r8, r12
0x22cf: add r8, r9
0x22d2: clflush byte ptr [rax]
0x22d5: mov eax, dword ptr [rbp - 0xf9d4]
0x22db: add rax, 1
0x22df: imul r9, rax, 0x1c0
0x22e6: mov r10, r9
0x22e9: sub r10, 0x100
0x22f0: mov rax, r12
0x22f3: add rax, r9
0x22f6: mov qword ptr [rbp - 0x33d90], rax
0x22fd: mov r9, r12
0x2300: add r9, r10
0x2303: clflush byte ptr [rax]
0x2306: mfence
0x2309: call F4
0x230e: mov rax, qword ptr [rbp - 0x10348]
0x2315: mfence
0x2318: mov cl, byte ptr [rax]
0x231a: shr cl, 3
0x231d: and cl, 1
0x2320: mov byte ptr [rbp - 0x2f791], cl
0x2326: mov edx, dword ptr [rbp - 0x10200]
0x232c: add rdx, 1
0x2330: imul r9, rdx, 0x1c0
0x2337: mov qword ptr [rbp - 0x2f760], r9
0x233e: mov rdi, r12
0x2341: add rdi, r9
0x2344: mov qword ptr [rbp - 0x2f788], rdi
0x234b: mov edx, dword ptr [rbp - 0x101fc]
0x2351: add rdx, 1
0x2355: imul r8, rdx, 0x1c0
0x235c: mov qword ptr [rbp - 0x2f790], r8
0x2363: mov rsi, r12
0x2366: add rsi, r8
0x2369: mov qword ptr [rbp - 0x2f780], rsi
0x2370: mov r10, r8
0x2373: sub r10, r9
0x2376: movzx ecx, cl
0x2379: mov edx, ecx
0x237b: mov rcx, rdx
0x237e: imul rcx, r10
0x2382: add rcx, r9
0x2385: sub r9, r8
0x2388: imul rdx, r9
0x238c: add rdx, r8
0x238f: mov byte ptr [r12 + rcx], 0
0x2394: mov rcx, r12
0x2397: add rcx, rdx
0x239a: clflush byte ptr [rcx]
0x239d: mov r8b, byte ptr [rax + 4]
0x23a1: and r8b, 1
0x23a5: mov byte ptr [rbp - 0x326a9], r8b
0x23ac: mov ecx, dword ptr [rbp - 0x10118]
0x23b2: add rcx, 1
0x23b6: imul r11, rcx, 0x1c0
0x23bd: mov qword ptr [rbp - 0x326e8], r11
0x23c4: mov rdx, r12
0x23c7: add rdx, r11
0x23ca: mov qword ptr [rbp - 0x326d8], rdx
0x23d1: mov ecx, dword ptr [rbp - 0x10114]
0x23d7: add rcx, 1
0x23db: imul r10, rcx, 0x1c0
0x23e2: mov qword ptr [rbp - 0x326e0], r10
0x23e9: mov rcx, r12
0x23ec: add rcx, r10
0x23ef: mov qword ptr [rbp - 0x326a8], rcx
0x23f6: mov rbx, r10
0x23f9: sub rbx, r11
0x23fc: movzx r8d, r8b
0x2400: mov r9d, r8d
0x2403: mov r8, r9
0x2406: imul r8, rbx
0x240a: add r8, r11
0x240d: sub r11, r10
0x2410: imul r9, r11
0x2414: add r9, r10
0x2417: mov byte ptr [r12 + r8], 0
0x241c: mov r8, r12
0x241f: add r8, r9
0x2422: clflush byte ptr [r8]
0x2426: mov al, byte ptr [rax + 7]
0x2429: shr al, 7
0x242c: and al, 1
0x242e: mov byte ptr [rbp - 0x33761], al
0x2434: mov r8d, dword ptr [rbp - 0x10020]
0x243b: add r8, 1
0x243f: imul rbx, r8, 0x1c0
0x2446: mov qword ptr [rbp - 0x33760], rbx
0x244d: mov r8, r12
0x2450: add r8, rbx
0x2453: mov qword ptr [rbp - 0x33798], r8
0x245a: mov r9d, dword ptr [rbp - 0x1001c]
0x2461: add r9, 1
0x2465: imul r11, r9, 0x1c0
0x246c: mov qword ptr [rbp - 0x33750], r11
0x2473: mov r9, r12
0x2476: add r9, r11
0x2479: mov qword ptr [rbp - 0x33790], r9
0x2480: mov r15, r11
0x2483: sub r15, rbx
0x2486: movzx eax, al
0x2489: mov r10d, eax
0x248c: mov rax, r10
0x248f: imul rax, r15
0x2493: add rax, rbx
0x2496: sub rbx, r11
0x2499: imul r10, rbx
0x249d: add r10, r11
0x24a0: mov byte ptr [r12 + rax], 0
0x24a5: mov rax, r12
0x24a8: add rax, r10
0x24ab: clflush byte ptr [rax]
0x24ae: mov eax, dword ptr [rbp - 0xf8b8]
0x24b4: add rax, 1
0x24b8: imul r10, rax, 0x1c0
0x24bf: mov r11, r10
0x24c2: sub r11, 0x100
0x24c9: mov rax, r12
0x24cc: add rax, r10
0x24cf: mov qword ptr [rbp - 0x33b50], rax
0x24d6: mov r10, r12
0x24d9: add r10, r11
0x24dc: clflush byte ptr [rax]
0x24df: mov eax, dword ptr [rbp - 0xf8b4]
0x24e5: add rax, 1
0x24e9: imul rax, rax, 0x1c0
0x24f0: mov rbx, rax
0x24f3: sub rbx, 0x100
0x24fa: mov r11, r12
0x24fd: add r11, rax
0x2500: mov qword ptr [rbp - 0x33b48], r11
0x2507: mov rax, r12
0x250a: add rax, rbx
0x250d: clflush byte ptr [r11]
0x2511: mfence
0x2514: sub rsp, 0x10
0x2518: mov qword ptr [rsp], r10
0x251c: mov qword ptr [rsp + 8], rax
0x2521: call F3
0x2526: mov rax, qword ptr [rbp - 0x10350]
0x252d: add rsp, 0x10
0x2531: mfence
0x2534: mov cl, byte ptr [rax + 2]
0x2537: shr cl, 2
0x253a: and cl, 1
0x253d: mov edx, dword ptr [rbp - 0x10288]
0x2543: add rdx, 1
0x2547: imul r9, rdx, 0x1c0
0x254e: mov rdi, r12
0x2551: add rdi, r9
0x2554: mov edx, dword ptr [rbp - 0x10284]
0x255a: add rdx, 1
0x255e: imul r8, rdx, 0x1c0
0x2565: mov rsi, r12
0x2568: add rsi, r8
0x256b: mov r10, r8
0x256e: sub r10, r9
0x2571: movzx ecx, cl
0x2574: mov edx, ecx
0x2576: mov rcx, rdx
0x2579: imul rcx, r10
0x257d: add rcx, r9
0x2580: sub r9, r8
0x2583: imul rdx, r9
0x2587: add rdx, r8
0x258a: mov byte ptr [r12 + rcx], 0
0x258f: mov rcx, r12
0x2592: add rcx, rdx
0x2595: clflush byte ptr [rcx]
0x2598: mov cl, byte ptr [rax]
0x259a: and cl, 1
0x259d: mov byte ptr [rbp - 0x32fd9], cl
0x25a3: mov edx, dword ptr [rbp - 0x10318]
0x25a9: add rdx, 1
0x25ad: imul r9, rdx, 0x1c0
0x25b4: mov qword ptr [rbp - 0x33018], r9
0x25bb: mov rdx, r12
0x25be: add rdx, r9
0x25c1: mov qword ptr [rbp - 0x33008], rdx
0x25c8: mov edx, dword ptr [rbp - 0x10314]
0x25ce: add rdx, 1
0x25d2: imul r8, rdx, 0x1c0
0x25d9: mov qword ptr [rbp - 0x33010], r8
0x25e0: mov rdx, r12
0x25e3: add rdx, r8
0x25e6: mov qword ptr [rbp - 0x32fd8], rdx
0x25ed: mov r10, r8
0x25f0: sub r10, r9
0x25f3: movzx ecx, cl
0x25f6: mov edx, ecx
0x25f8: mov rcx, rdx
0x25fb: imul rcx, r10
0x25ff: add rcx, r9
0x2602: sub r9, r8
0x2605: imul rdx, r9
0x2609: add rdx, r8
0x260c: mov byte ptr [r12 + rcx], 0
0x2611: mov rcx, r12
0x2614: add rcx, rdx
0x2617: clflush byte ptr [rcx]
0x261a: mov cl, byte ptr [rax + 1]
0x261d: shr cl, 2
0x2620: and cl, 1
0x2623: mov byte ptr [rbp - 0x32ef1], cl
0x2629: mov edx, dword ptr [rbp - 0x102c8]
0x262f: add rdx, 1
0x2633: imul r11, rdx, 0x1c0
0x263a: mov qword ptr [rbp - 0x32f30], r11
0x2641: mov r8, r12
0x2644: add r8, r11
0x2647: mov qword ptr [rbp - 0x32f20], r8
0x264e: mov edx, dword ptr [rbp - 0x102c4]
0x2654: add rdx, 1
0x2658: imul r10, rdx, 0x1c0
0x265f: mov qword ptr [rbp - 0x32f28], r10
0x2666: mov r9, r12
0x2669: add r9, r10
0x266c: mov qword ptr [rbp - 0x32ef0], r9
0x2673: mov rbx, r10
0x2676: sub rbx, r11
0x2679: movzx ecx, cl
0x267c: mov edx, ecx
0x267e: mov rcx, rdx
0x2681: imul rcx, rbx
0x2685: add rcx, r11
0x2688: sub r11, r10
0x268b: imul rdx, r11
0x268f: add rdx, r10
0x2692: mov byte ptr [r12 + rcx], 0
0x2697: mov rcx, r12
0x269a: add rcx, rdx
0x269d: clflush byte ptr [rcx]
0x26a0: mov al, byte ptr [rax]
0x26a2: shr al, 1
0x26a4: and al, 1
0x26a6: mov byte ptr [rbp - 0x32f69], al
0x26ac: mov ecx, dword ptr [rbp - 0x10310]
0x26b2: add rcx, 1
0x26b6: imul rbx, rcx, 0x1c0
0x26bd: mov qword ptr [rbp - 0x32f68], rbx
0x26c4: mov r11, r12
0x26c7: add r11, rbx
0x26ca: mov qword ptr [rbp - 0x32fa8], r11
0x26d1: mov ecx, dword ptr [rbp - 0x1030c]
0x26d7: add rcx, 1
0x26db: imul r15, rcx, 0x1c0
0x26e2: mov qword ptr [rbp - 0x32f58], r15
0x26e9: mov rcx, r12
0x26ec: add rcx, r15
0x26ef: mov qword ptr [rbp - 0x32f48], rcx
0x26f6: mov rdx, r15
0x26f9: sub rdx, rbx
0x26fc: movzx eax, al
0x26ff: mov ecx, eax
0x2701: mov rax, rcx
0x2704: imul rax, rdx
0x2708: add rax, rbx
0x270b: mov rdx, rbx
0x270e: sub rdx, r15
0x2711: imul rcx, rdx
0x2715: add rcx, r15
0x2718: mov byte ptr [r12 + rax], 0
0x271d: mov rax, r12
0x2720: add rax, rcx
0x2723: clflush byte ptr [rax]
0x2726: mov eax, dword ptr [rbp - 0xec60]
0x272c: add rax, 1
0x2730: imul rdx, rax, 0x1c0
0x2737: mov rcx, rdx
0x273a: sub rcx, 0x100
0x2741: mov rax, r12
0x2744: add rax, rdx
0x2747: mov qword ptr [rbp - 0x33d88], rax
0x274e: mov r10, r12
0x2751: add r10, rcx
0x2754: clflush byte ptr [rax]
0x2757: mov eax, dword ptr [rbp - 0xec5c]
0x275d: add rax, 1
0x2761: imul rdx, rax, 0x1c0
0x2768: mov rcx, rdx
0x276b: sub rcx, 0x100
0x2772: mov rax, r12
0x2775: add rax, rdx
0x2778: mov rdx, qword ptr [rbp - 0x33008]
0x277f: mov qword ptr [rbp - 0x33d80], rax
0x2786: mov rax, r12
0x2789: add rax, rcx
0x278c: mov rcx, qword ptr [rbp - 0x33d80]
0x2793: clflush byte ptr [rcx]
0x2796: mov rcx, qword ptr [rbp - 0x32fd8]
0x279d: mfence
0x27a0: sub rsp, 0x20
0x27a4: mov qword ptr [rsp], r11
0x27a8: mov r11, qword ptr [rbp - 0x32f48]
0x27af: mov qword ptr [rsp + 8], r11
0x27b4: mov qword ptr [rsp + 0x10], r10
0x27b9: mov qword ptr [rsp + 0x18], rax
0x27be: call F5
0x27c3: mov rax, qword ptr [rbp - 0x10350]
0x27ca: mov r9, qword ptr [rbp - 0x32f30]
0x27d1: mov r8, qword ptr [rbp - 0x32f28]
0x27d8: add rsp, 0x20
0x27dc: mfence
0x27df: mov dl, byte ptr [rax + 3]
0x27e2: shr dl, 4
0x27e5: and dl, 1
0x27e8: mov eax, dword ptr [rbp - 0x10238]
0x27ee: add rax, 1
0x27f2: imul rax, rax, 0x1c0
0x27f9: mov rdi, r12
0x27fc: add rdi, rax
[... 1123699 bytes of F0 omitted ...]
0x114d72: add rax, 1
0x114d76: imul r11, rax, 0x1c0
0x114d7d: mov r10, r11
0x114d80: sub r10, 0x100
0x114d87: mov rax, r9
0x114d8a: add rax, r11
0x114d8d: mov qword ptr [rbp - 0x10668], rax
0x114d94: add r9, r10
0x114d97: clflush byte ptr [rax]
0x114d9a: mfence
0x114d9d: call F10
0x114da2: mov rdi, qword ptr [rbp - 0x10730]
0x114da9: mov rsi, qword ptr [rbp - 0x10728]
0x114db0: mov rdx, qword ptr [rbp - 0x10720]
0x114db7: mov rcx, qword ptr [rbp - 0x10718]
0x114dbe: mov r9, qword ptr [rbp - 0x106b0]
0x114dc5: mfence
0x114dc8: mov eax, dword ptr [rbp - 0x10000]
0x114dce: add rax, 1
0x114dd2: imul r8, rax, 0x1c0
0x114dd9: mov r10, r8
0x114ddc: sub r10, 0x100
0x114de3: mov rax, r9
0x114de6: add rax, r8
0x114de9: mov qword ptr [rbp - 0x10648], rax
0x114df0: mov r8, r9
0x114df3: add r8, r10
0x114df6: clflush byte ptr [rax]
0x114df9: mov eax, dword ptr [rbp - 0xfffc]
0x114dff: add rax, 1
0x114e03: imul r11, rax, 0x1c0
0x114e0a: mov r10, r11
0x114e0d: sub r10, 0x100
0x114e14: mov rax, r9
0x114e17: add rax, r11
0x114e1a: mov qword ptr [rbp - 0x10658], rax
0x114e21: add r9, r10
0x114e24: clflush byte ptr [rax]
0x114e27: mfence
0x114e2a: call F10
0x114e2f: mov rdi, qword ptr [rbp - 0x10710]
0x114e36: mov rsi, qword ptr [rbp - 0x10708]
0x114e3d: mov rdx, qword ptr [rbp - 0x10700]
0x114e44: mov rcx, qword ptr [rbp - 0x106f8]
0x114e4b: mov r9, qword ptr [rbp - 0x106b0]
0x114e52: mfence
0x114e55: mov eax, dword ptr [rbp - 0xfff8]
0x114e5b: add rax, 1
0x114e5f: imul r8, rax, 0x1c0
0x114e66: mov r10, r8
0x114e69: sub r10, 0x100
0x114e70: mov rax, r9
0x114e73: add rax, r8
0x114e76: mov qword ptr [rbp - 0x10630], rax
0x114e7d: mov r8, r9
0x114e80: add r8, r10
0x114e83: clflush byte ptr [rax]
0x114e86: mov eax, dword ptr [rbp - 0xfff4]
0x114e8c: add rax, 1
0x114e90: imul r11, rax, 0x1c0
0x114e97: mov r10, r11
0x114e9a: sub r10, 0x100
0x114ea1: mov rax, r9
0x114ea4: add rax, r11
0x114ea7: mov qword ptr [rbp - 0x10640], rax
0x114eae: add r9, r10
0x114eb1: clflush byte ptr [rax]
0x114eb4: mfence
0x114eb7: call F10
0x114ebc: mov rdi, qword ptr [rbp - 0x106f0]
0x114ec3: mov rsi, qword ptr [rbp - 0x106e8]
0x114eca: mov rdx, qword ptr [rbp - 0x106e0]
0x114ed1: mov rcx, qword ptr [rbp - 0x106d8]
0x114ed8: mov r9, qword ptr [rbp - 0x106b0]
0x114edf: mfence
0x114ee2: mov eax, dword ptr [rbp - 0xfff0]
0x114ee8: add rax, 1
0x114eec: imul r8, rax, 0x1c0
0x114ef3: mov r10, r8
0x114ef6: sub r10, 0x100
0x114efd: mov rax, r9
0x114f00: add rax, r8
0x114f03: mov qword ptr [rbp - 0x10618], rax
0x114f0a: mov r8, r9
0x114f0d: add r8, r10
0x114f10: clflush byte ptr [rax]
0x114f13: mov eax, dword ptr [rbp - 0xffec]
0x114f19: add rax, 1
0x114f1d: imul r11, rax, 0x1c0
0x114f24: mov r10, r11
0x114f27: sub r10, 0x100
0x114f2e: mov rax, r9
0x114f31: add rax, r11
0x114f34: mov qword ptr [rbp - 0x10628], rax
0x114f3b: add r9, r10
0x114f3e: clflush byte ptr [rax]
0x114f41: mfence
0x114f44: call F10
0x114f49: mov rdi, qword ptr [rbp - 0x106d0]
0x114f50: mov rsi, qword ptr [rbp - 0x106c8]
0x114f57: mov rdx, qword ptr [rbp - 0x106c0]
0x114f5e: mov rcx, qword ptr [rbp - 0x106b8]
0x114f65: mov r9, qword ptr [rbp - 0x106b0]
0x114f6c: mfence
0x114f6f: mov eax, dword ptr [rbp - 0xffe8]
0x114f75: add rax, 1
0x114f79: imul r8, rax, 0x1c0
0x114f80: mov r10, r8
0x114f83: sub r10, 0x100
0x114f8a: mov rax, r9
0x114f8d: add rax, r8
0x114f90: mov qword ptr [rbp - 0x10600], rax
0x114f97: mov r8, r9
0x114f9a: add r8, r10
0x114f9d: clflush byte ptr [rax]
0x114fa0: mov eax, dword ptr [rbp - 0xffe4]
0x114fa6: add rax, 1
0x114faa: imul r11, rax, 0x1c0
0x114fb1: mov r10, r11
0x114fb4: sub r10, 0x100
0x114fbb: mov rax, r9
0x114fbe: add rax, r11
0x114fc1: mov qword ptr [rbp - 0x10610], rax
0x114fc8: add r9, r10
0x114fcb: clflush byte ptr [rax]
0x114fce: mfence
0x114fd1: call F10
0x114fd6: mov r9, qword ptr [rbp - 0x106b0]
0x114fdd: mov rdi, qword ptr [rbp - 0x106a8]
0x114fe4: mov rsi, qword ptr [rbp - 0x106a0]
0x114feb: mov rdx, qword ptr [rbp - 0x10698]
0x114ff2: mov rcx, qword ptr [rbp - 0x10690]
0x114ff9: mfence
0x114ffc: mov eax, dword ptr [rbp - 0xffe0]
0x115002: add rax, 1
0x115006: imul r8, rax, 0x1c0
0x11500d: mov r10, r8
0x115010: sub r10, 0x100
0x115017: mov rax, r9
0x11501a: add rax, r8
0x11501d: mov qword ptr [rbp - 0x105e8], rax
0x115024: mov r8, r9
0x115027: add r8, r10
0x11502a: clflush byte ptr [rax]
0x11502d: mov eax, dword ptr [rbp - 0xffdc]
0x115033: add rax, 1
0x115037: imul r11, rax, 0x1c0
0x11503e: mov r10, r11
0x115041: sub r10, 0x100
0x115048: mov rax, r9
0x11504b: add rax, r11
0x11504e: mov qword ptr [rbp - 0x105f8], rax
0x115055: add r9, r10
0x115058: clflush byte ptr [rax]
0x11505b: mfence
0x11505e: call F10
0x115063: mov rdi, qword ptr [rbp - 0x10688]
0x11506a: mfence
0x11506d: call F2
0x115072: mov rdi, qword ptr [rbp - 0x10680]
0x115079: cmp rax, 0xb5
0x11507f: setb al
0x115082: mov byte ptr [rbp - 0x10371], al
0x115088: call F2
0x11508d: mov rdi, qword ptr [rbp - 0x10678]
0x115094: mov cl, byte ptr [rbp - 0x10371]
0x11509a: cmp rax, 0xb5
0x1150a0: setb al
0x1150a3: xor al, cl
0x1150a5: xor al, 0xff
0x1150a7: mov byte ptr [rbp - 0x10391], al
0x1150ad: call F2
0x1150b2: mov rdi, qword ptr [rbp - 0x10670]
0x1150b9: cmp rax, 0xb5
0x1150bf: setb al
0x1150c2: mov byte ptr [rbp - 0x10370], al
0x1150c8: call F2
0x1150cd: mov rdi, qword ptr [rbp - 0x10668]
0x1150d4: mov dl, byte ptr [rbp - 0x10370]
0x1150da: mov rcx, rax
0x1150dd: mov al, byte ptr [rbp - 0x10391]
0x1150e3: cmp rcx, 0xb5
0x1150ea: setb cl
0x1150ed: xor cl, dl
0x1150ef: xor cl, 0xff
0x1150f2: mov byte ptr [rbp - 0x10390], cl
0x1150f8: or al, cl
0x1150fa: mov byte ptr [rbp - 0x10649], al
0x115100: call F2
0x115105: mov rdi, qword ptr [rbp - 0x10660]
0x11510c: cmp rax, 0xb5
0x115112: setb al
0x115115: mov byte ptr [rbp - 0x1036f], al
0x11511b: call F2
0x115120: mov rdi, qword ptr [rbp - 0x10658]
0x115127: mov dl, byte ptr [rbp - 0x1036f]
0x11512d: mov rcx, rax
0x115130: mov al, byte ptr [rbp - 0x10649]
0x115136: cmp rcx, 0xb5
0x11513d: setb cl
0x115140: xor cl, dl
0x115142: xor cl, 0xff
0x115145: mov byte ptr [rbp - 0x1038f], cl
0x11514b: or al, cl
0x11514d: mov byte ptr [rbp - 0x10631], al
0x115153: call F2
0x115158: mov rdi, qword ptr [rbp - 0x10648]
0x11515f: cmp rax, 0xb5
0x115165: setb al
0x115168: mov byte ptr [rbp - 0x1036e], al
0x11516e: call F2
0x115173: mov rdi, qword ptr [rbp - 0x10640]
0x11517a: mov dl, byte ptr [rbp - 0x1036e]
0x115180: mov rcx, rax
0x115183: mov al, byte ptr [rbp - 0x10631]
0x115189: cmp rcx, 0xb5
0x115190: setb cl
0x115193: xor cl, dl
0x115195: xor cl, 0xff
0x115198: mov byte ptr [rbp - 0x1038e], cl
0x11519e: or al, cl
0x1151a0: mov byte ptr [rbp - 0x10619], al
0x1151a6: call F2
0x1151ab: mov rdi, qword ptr [rbp - 0x10630]
0x1151b2: cmp rax, 0xb5
0x1151b8: setb al
0x1151bb: mov byte ptr [rbp - 0x1036d], al
0x1151c1: call F2
0x1151c6: mov rdi, qword ptr [rbp - 0x10628]
0x1151cd: mov dl, byte ptr [rbp - 0x1036d]
0x1151d3: mov rcx, rax
0x1151d6: mov al, byte ptr [rbp - 0x10619]
0x1151dc: cmp rcx, 0xb5
0x1151e3: setb cl
0x1151e6: xor cl, dl
0x1151e8: xor cl, 0xff
0x1151eb: mov byte ptr [rbp - 0x1038d], cl
0x1151f1: or al, cl
0x1151f3: mov byte ptr [rbp - 0x10601], al
0x1151f9: call F2
0x1151fe: mov rdi, qword ptr [rbp - 0x10618]
0x115205: cmp rax, 0xb5
0x11520b: setb al
0x11520e: mov byte ptr [rbp - 0x1036c], al
0x115214: call F2
0x115219: mov rdi, qword ptr [rbp - 0x10610]
0x115220: mov dl, byte ptr [rbp - 0x1036c]
0x115226: mov rcx, rax
0x115229: mov al, byte ptr [rbp - 0x10601]
0x11522f: cmp rcx, 0xb5
0x115236: setb cl
0x115239: xor cl, dl
0x11523b: xor cl, 0xff
0x11523e: mov byte ptr [rbp - 0x1038c], cl
0x115244: or al, cl
0x115246: mov byte ptr [rbp - 0x105e9], al
0x11524c: call F2
0x115251: mov rdi, qword ptr [rbp - 0x10600]
0x115258: cmp rax, 0xb5
0x11525e: setb al
0x115261: mov byte ptr [rbp - 0x1036b], al
0x115267: call F2
0x11526c: mov rdi, qword ptr [rbp - 0x105f8]
0x115273: mov dl, byte ptr [rbp - 0x1036b]
0x115279: mov rcx, rax
0x11527c: mov al, byte ptr [rbp - 0x105e9]
0x115282: cmp rcx, 0xb5
0x115289: setb cl
0x11528c: xor cl, dl
0x11528e: xor cl, 0xff
0x115291: mov byte ptr [rbp - 0x1038b], cl
0x115297: or al, cl
0x115299: mov byte ptr [rbp - 0x105d1], al
0x11529f: call F2
0x1152a4: mov rdi, qword ptr [rbp - 0x105e8]
0x1152ab: cmp rax, 0xb5
0x1152b1: setb al
0x1152b4: mov byte ptr [rbp - 0x1036a], al
0x1152ba: call F2
0x1152bf: mov rdi, qword ptr [rbp - 0x105e0]
0x1152c6: mov dl, byte ptr [rbp - 0x1036a]
0x1152cc: mov rcx, rax
0x1152cf: mov al, byte ptr [rbp - 0x105d1]
0x1152d5: cmp rcx, 0xb5
0x1152dc: setb cl
0x1152df: xor cl, dl
0x1152e1: xor cl, 0xff
0x1152e4: mov byte ptr [rbp - 0x1038a], cl
0x1152ea: or al, cl
0x1152ec: mov byte ptr [rbp - 0x105b9], al
0x1152f2: call F2
0x1152f7: mov rdi, qword ptr [rbp - 0x105d0]
0x1152fe: cmp rax, 0xb5
0x115304: setb al
0x115307: mov byte ptr [rbp - 0x10369], al
0x11530d: call F2
0x115312: mov rdi, qword ptr [rbp - 0x105c8]
0x115319: mov dl, byte ptr [rbp - 0x10369]
0x11531f: mov rcx, rax
0x115322: mov al, byte ptr [rbp - 0x105b9]
0x115328: cmp rcx, 0xb5
0x11532f: setb cl
0x115332: xor cl, dl
0x115334: xor cl, 0xff
0x115337: mov byte ptr [rbp - 0x10389], cl
0x11533d: or al, cl
0x11533f: mov byte ptr [rbp - 0x105a1], al
0x115345: call F2
0x11534a: mov rdi, qword ptr [rbp - 0x105b8]
0x115351: cmp rax, 0xb5
0x115357: setb al
0x11535a: mov byte ptr [rbp - 0x10368], al
0x115360: call F2
0x115365: mov rdi, qword ptr [rbp - 0x105b0]
[... 669 bytes of F0 omitted ...]
0x115609: cmp rcx, 0xb5
0x115610: setb cl
0x115613: xor cl, dl
0x115615: xor cl, 0xff
0x115618: mov byte ptr [rbp - 0x10380], cl
0x11561e: or al, cl
0x115620: mov byte ptr [rbp - 0x104c9], al
0x115626: call F2
0x11562b: mov rdi, qword ptr [rbp - 0x104e0]
0x115632: cmp rax, 0xb5
0x115638: setb al
0x11563b: mov byte ptr [rbp - 0x1035f], al
0x115641: call F2
0x115646: mov rdi, qword ptr [rbp - 0x104d8]
0x11564d: mov dl, byte ptr [rbp - 0x1035f]
0x115653: mov rcx, rax
0x115656: mov al, byte ptr [rbp - 0x104c9]
0x11565c: cmp rcx, 0xb5
0x115663: setb cl
0x115666: xor cl, dl
0x115668: xor cl, 0xff
0x11566b: mov byte ptr [rbp - 0x1037f], cl
0x115671: or al, cl
0x115673: mov byte ptr [rbp - 0x104b1], al
0x115679: call F2
0x11567e: mov rdi, qword ptr [rbp - 0x104c8]
0x115685: cmp rax, 0xb5
0x11568b: setb al
0x11568e: mov byte ptr [rbp - 0x1035e], al
0x115694: call F2
0x115699: mov rdi, qword ptr [rbp - 0x104c0]
0x1156a0: mov dl, byte ptr [rbp - 0x1035e]
0x1156a6: mov rcx, rax
0x1156a9: mov al, byte ptr [rbp - 0x104b1]
0x1156af: cmp rcx, 0xb5
0x1156b6: setb cl
0x1156b9: xor cl, dl
0x1156bb: xor cl, 0xff
0x1156be: mov byte ptr [rbp - 0x1037e], cl
0x1156c4: or al, cl
0x1156c6: mov byte ptr [rbp - 0x10499], al
0x1156cc: call F2
0x1156d1: mov rdi, qword ptr [rbp - 0x104b0]
0x1156d8: cmp rax, 0xb5
0x1156de: setb al
0x1156e1: mov byte ptr [rbp - 0x10361], al
0x1156e7: call F2
0x1156ec: mov rdi, qword ptr [rbp - 0x104a8]
0x1156f3: mov dl, byte ptr [rbp - 0x10361]
0x1156f9: mov rcx, rax
0x1156fc: mov al, byte ptr [rbp - 0x10499]
0x115702: cmp rcx, 0xb5
0x115709: setb cl
0x11570c: xor cl, dl
0x11570e: xor cl, 0xff
0x115711: mov byte ptr [rbp - 0x1037d], cl
0x115717: or al, cl
0x115719: mov byte ptr [rbp - 0x10481], al
0x11571f: call F2
0x115724: mov rdi, qword ptr [rbp - 0x10498]
0x11572b: cmp rax, 0xb5
0x115731: setb r13b
0x115735: call F2
0x11573a: mov rdi, qword ptr [rbp - 0x10490]
0x115741: mov rcx, rax
0x115744: mov al, byte ptr [rbp - 0x10481]
0x11574a: cmp rcx, 0xb5
0x115751: setb cl
0x115754: xor cl, r13b
0x115757: xor cl, 0xff
0x11575a: mov byte ptr [rbp - 0x1037c], cl
0x115760: or al, cl
0x115762: mov byte ptr [rbp - 0x10469], al
0x115768: call F2
0x11576d: mov rdi, qword ptr [rbp - 0x10480]
0x115774: cmp rax, 0xb5
0x11577a: setb r12b
0x11577e: call F2
0x115783: mov rdi, qword ptr [rbp - 0x10478]
0x11578a: mov rcx, rax
0x11578d: mov al, byte ptr [rbp - 0x10469]
0x115793: cmp rcx, 0xb5
0x11579a: setb cl
0x11579d: xor cl, r12b
0x1157a0: xor cl, 0xff
0x1157a3: mov byte ptr [rbp - 0x1037b], cl
0x1157a9: or al, cl
0x1157ab: mov byte ptr [rbp - 0x10451], al
0x1157b1: call F2
0x1157b6: mov rdi, qword ptr [rbp - 0x10468]
0x1157bd: cmp rax, 0xb5
0x1157c3: setb r15b
0x1157c7: call F2
0x1157cc: mov rdi, qword ptr [rbp - 0x10460]
0x1157d3: mov rcx, rax
0x1157d6: mov al, byte ptr [rbp - 0x10451]
0x1157dc: cmp rcx, 0xb5
0x1157e3: setb cl
0x1157e6: xor cl, r15b
0x1157e9: xor cl, 0xff
0x1157ec: mov byte ptr [rbp - 0x1037a], cl
0x1157f2: or al, cl
0x1157f4: mov byte ptr [rbp - 0x10439], al
0x1157fa: call F2
0x1157ff: mov rdi, qword ptr [rbp - 0x10450]
0x115806: cmp rax, 0xb5
0x11580c: setb al
0x11580f: mov byte ptr [rbp - 0x10399], al
0x115815: call F2
0x11581a: mov rdi, qword ptr [rbp - 0x10448]
0x115821: mov dl, byte ptr [rbp - 0x10399]
0x115827: mov rcx, rax
0x11582a: mov al, byte ptr [rbp - 0x10439]
0x115830: cmp rcx, 0xb5
0x115837: setb cl
0x11583a: xor cl, dl
0x11583c: xor cl, 0xff
0x11583f: mov byte ptr [rbp - 0x10379], cl
0x115845: or al, cl
0x115847: mov byte ptr [rbp - 0x10421], al
0x11584d: call F2
0x115852: mov rdi, qword ptr [rbp - 0x10438]
0x115859: cmp rax, 0xb5
0x11585f: setb bl
0x115862: call F2
0x115867: mov rdi, qword ptr [rbp - 0x10430]
0x11586e: mov rcx, rax
0x115871: mov al, byte ptr [rbp - 0x10421]
0x115877: cmp rcx, 0xb5
0x11587e: setb cl
0x115881: xor cl, bl
0x115883: xor cl, 0xff
0x115886: mov byte ptr [rbp - 0x10378], cl
0x11588c: or al, cl
0x11588e: mov byte ptr [rbp - 0x10409], al
0x115894: call F2
0x115899: mov rdi, qword ptr [rbp - 0x10420]
0x1158a0: cmp rax, 0xb5
0x1158a6: setb al
0x1158a9: mov byte ptr [rbp - 0x10398], al
0x1158af: call F2
0x1158b4: mov rdi, qword ptr [rbp - 0x10418]
0x1158bb: mov dl, byte ptr [rbp - 0x10398]
0x1158c1: mov rcx, rax
0x1158c4: mov al, byte ptr [rbp - 0x10409]
0x1158ca: cmp rcx, 0xb5
0x1158d1: setb cl
0x1158d4: xor cl, dl
0x1158d6: xor cl, 0xff
0x1158d9: mov byte ptr [rbp - 0x10377], cl
0x1158df: or al, cl
0x1158e1: mov byte ptr [rbp - 0x103f1], al
0x1158e7: call F2
0x1158ec: mov rdi, qword ptr [rbp - 0x10408]
0x1158f3: cmp rax, 0xb5
0x1158f9: setb al
0x1158fc: mov byte ptr [rbp - 0x10397], al
0x115902: call F2
0x115907: mov rdi, qword ptr [rbp - 0x10400]
0x11590e: mov dl, byte ptr [rbp - 0x10397]
0x115914: mov rcx, rax
0x115917: mov al, byte ptr [rbp - 0x103f1]
0x11591d: cmp rcx, 0xb5
0x115924: setb cl
0x115927: xor cl, dl
0x115929: xor cl, 0xff
0x11592c: mov byte ptr [rbp - 0x10376], cl
0x115932: or al, cl
0x115934: mov byte ptr [rbp - 0x103d9], al
0x11593a: call F2
0x11593f: mov rdi, qword ptr [rbp - 0x103f0]
0x115946: cmp rax, 0xb5
0x11594c: setb al
0x11594f: mov byte ptr [rbp - 0x10396], al
0x115955: call F2
0x11595a: mov rdi, qword ptr [rbp - 0x103e8]
0x115961: mov dl, byte ptr [rbp - 0x10396]
0x115967: mov rcx, rax
0x11596a: mov al, byte ptr [rbp - 0x103d9]
0x115970: cmp rcx, 0xb5
0x115977: setb cl
0x11597a: xor cl, dl
0x11597c: xor cl, 0xff
0x11597f: mov byte ptr [rbp - 0x10375], cl
0x115985: or al, cl
0x115987: mov byte ptr [rbp - 0x103c1], al
0x11598d: call F2
0x115992: mov rdi, qword ptr [rbp - 0x103d8]
0x115999: cmp rax, 0xb5
0x11599f: setb al
0x1159a2: mov byte ptr [rbp - 0x10395], al
0x1159a8: call F2
0x1159ad: mov rdi, qword ptr [rbp - 0x103d0]
0x1159b4: mov dl, byte ptr [rbp - 0x10395]
0x1159ba: mov rcx, rax
0x1159bd: mov al, byte ptr [rbp - 0x103c1]
0x1159c3: cmp rcx, 0xb5
0x1159ca: setb cl
0x1159cd: xor cl, dl
0x1159cf: xor cl, 0xff
0x1159d2: mov byte ptr [rbp - 0x10374], cl
0x1159d8: or al, cl
0x1159da: mov byte ptr [rbp - 0x103a9], al
0x1159e0: call F2
0x1159e5: mov rdi, qword ptr [rbp - 0x103c0]
0x1159ec: cmp rax, 0xb5
0x1159f2: setb al
0x1159f5: mov byte ptr [rbp - 0x10394], al
0x1159fb: call F2
0x115a00: mov rdi, qword ptr [rbp - 0x103b8]
0x115a07: mov dl, byte ptr [rbp - 0x10394]
0x115a0d: mov rcx, rax
0x115a10: mov al, byte ptr [rbp - 0x103a9]
0x115a16: cmp rcx, 0xb5
0x115a1d: setb cl
0x115a20: xor cl, dl
0x115a22: xor cl, 0xff
0x115a25: mov byte ptr [rbp - 0x10373], cl
0x115a2b: or al, cl
0x115a2d: mov byte ptr [rbp - 0x10392], al
0x115a33: call F2
0x115a38: mov rdi, qword ptr [rbp - 0x103a8]
0x115a3f: cmp rax, 0xb5
0x115a45: setb al
0x115a48: mov byte ptr [rbp - 0x10393], al
0x115a4e: call F2
0x115a53: mov dl, byte ptr [rbp - 0x10399]
0x115a59: mov r11b, byte ptr [rbp - 0x10398]
0x115a60: mov r10b, byte ptr [rbp - 0x10397]
0x115a67: mov r9b, byte ptr [rbp - 0x10396]
0x115a6e: mov r8b, byte ptr [rbp - 0x10395]
0x115a75: mov dil, byte ptr [rbp - 0x10394]
0x115a7c: mov sil, byte ptr [rbp - 0x10393]
0x115a83: mov rcx, rax
0x115a86: mov al, byte ptr [rbp - 0x10392]
0x115a8c: cmp rcx, 0xb5
0x115a93: setb cl
0x115a96: xor cl, sil
0x115a99: xor cl, 0xff
0x115a9c: mov byte ptr [rbp - 0x10372], cl
0x115aa2: or al, cl
0x115aa4: mov cl, byte ptr [rbp - 0x10391]
0x115aaa: mov byte ptr [rbp - 0x1035d], al
0x115ab0: mov al, byte ptr [rbp - 0x10390]
0x115ab6: and cl, 1
0x115ab9: and al, 1
0x115abb: shl al, 1
0x115abd: or cl, al
0x115abf: mov al, byte ptr [rbp - 0x1038f]
0x115ac5: and al, 1
0x115ac7: shl al, 2
0x115aca: or cl, al
0x115acc: mov al, byte ptr [rbp - 0x1038e]
0x115ad2: and al, 1
0x115ad4: shl al, 3
0x115ad7: or cl, al
0x115ad9: mov al, byte ptr [rbp - 0x1038d]
0x115adf: and al, 1
0x115ae1: shl al, 4
0x115ae4: or cl, al
0x115ae6: mov al, byte ptr [rbp - 0x1038c]
0x115aec: and al, 1
0x115aee: shl al, 5
0x115af1: or cl, al
0x115af3: mov al, byte ptr [rbp - 0x1038b]
0x115af9: and al, 1
0x115afb: shl al, 6
0x115afe: or cl, al
0x115b00: mov al, byte ptr [rbp - 0x1038a]
0x115b06: and al, 1
0x115b08: shl al, 7
0x115b0b: or cl, al
0x115b0d: mov rax, qword ptr [rbp - 0x10338]
0x115b14: mov byte ptr [rax], cl
0x115b16: mov cl, byte ptr [rbp - 0x10389]
0x115b1c: mov al, byte ptr [rbp - 0x10388]
0x115b22: and cl, 1
0x115b25: and al, 1
0x115b27: shl al, 1
0x115b29: or cl, al
0x115b2b: mov al, byte ptr [rbp - 0x10387]
0x115b31: and al, 1
0x115b33: shl al, 2
0x115b36: or cl, al
0x115b38: mov al, byte ptr [rbp - 0x10386]
0x115b3e: and al, 1
0x115b40: shl al, 3
0x115b43: or cl, al
0x115b45: mov al, byte ptr [rbp - 0x10385]
0x115b4b: and al, 1
0x115b4d: shl al, 4
0x115b50: or cl, al
0x115b52: mov al, byte ptr [rbp - 0x10384]
0x115b58: and al, 1
0x115b5a: shl al, 5
0x115b5d: or cl, al
0x115b5f: mov al, byte ptr [rbp - 0x10383]
0x115b65: and al, 1
0x115b67: shl al, 6
0x115b6a: or cl, al
0x115b6c: mov al, byte ptr [rbp - 0x10382]
0x115b72: and al, 1
0x115b74: shl al, 7
0x115b77: or cl, al
0x115b79: mov rax, qword ptr [rbp - 0x10338]
0x115b80: mov byte ptr [rax + 1], cl
0x115b83: mov cl, byte ptr [rbp - 0x10381]
0x115b89: mov al, byte ptr [rbp - 0x10380]
0x115b8f: and cl, 1
0x115b92: and al, 1
0x115b94: shl al, 1
0x115b96: or cl, al
0x115b98: mov al, byte ptr [rbp - 0x1037f]
0x115b9e: and al, 1
0x115ba0: shl al, 2
0x115ba3: or cl, al
0x115ba5: mov al, byte ptr [rbp - 0x1037e]
0x115bab: and al, 1
0x115bad: shl al, 3
0x115bb0: or cl, al
0x115bb2: mov al, byte ptr [rbp - 0x1037d]
0x115bb8: and al, 1
0x115bba: shl al, 4
0x115bbd: or cl, al
0x115bbf: mov al, byte ptr [rbp - 0x1037c]
0x115bc5: and al, 1
0x115bc7: shl al, 5
0x115bca: or cl, al
0x115bcc: mov al, byte ptr [rbp - 0x1037b]
0x115bd2: and al, 1
0x115bd4: shl al, 6
0x115bd7: or cl, al
0x115bd9: mov al, byte ptr [rbp - 0x1037a]
0x115bdf: and al, 1
0x115be1: shl al, 7
0x115be4: or cl, al
0x115be6: mov rax, qword ptr [rbp - 0x10338]
0x115bed: mov byte ptr [rax + 2], cl
0x115bf0: mov cl, byte ptr [rbp - 0x10379]
0x115bf6: mov al, byte ptr [rbp - 0x10378]
0x115bfc: and cl, 1
0x115bff: and al, 1
0x115c01: shl al, 1
0x115c03: or cl, al
0x115c05: mov al, byte ptr [rbp - 0x10377]
0x115c0b: and al, 1
0x115c0d: shl al, 2
0x115c10: or cl, al
0x115c12: mov al, byte ptr [rbp - 0x10376]
0x115c18: and al, 1
0x115c1a: shl al, 3
0x115c1d: or cl, al
0x115c1f: mov al, byte ptr [rbp - 0x10375]
0x115c25: and al, 1
0x115c27: shl al, 4
0x115c2a: or cl, al
0x115c2c: mov al, byte ptr [rbp - 0x10374]
0x115c32: and al, 1
0x115c34: shl al, 5
0x115c37: or cl, al
0x115c39: mov al, byte ptr [rbp - 0x10373]
0x115c3f: and al, 1
0x115c41: shl al, 6
0x115c44: or cl, al
0x115c46: mov al, byte ptr [rbp - 0x10372]
0x115c4c: and al, 1
0x115c4e: shl al, 7
0x115c51: or cl, al
0x115c53: mov rax, qword ptr [rbp - 0x10338]
0x115c5a: mov byte ptr [rax + 3], cl
0x115c5d: mov cl, byte ptr [rbp - 0x10371]
0x115c63: mov al, byte ptr [rbp - 0x10370]
0x115c69: and cl, 1
0x115c6c: and al, 1
0x115c6e: shl al, 1
0x115c70: or cl, al
0x115c72: mov al, byte ptr [rbp - 0x1036f]
0x115c78: and al, 1
0x115c7a: shl al, 2
0x115c7d: or cl, al
0x115c7f: mov al, byte ptr [rbp - 0x1036e]
0x115c85: and al, 1
0x115c87: shl al, 3
0x115c8a: or cl, al
0x115c8c: mov al, byte ptr [rbp - 0x1036d]
0x115c92: and al, 1
0x115c94: shl al, 4
0x115c97: or cl, al
0x115c99: mov al, byte ptr [rbp - 0x1036c]
0x115c9f: and al, 1
0x115ca1: shl al, 5
0x115ca4: or cl, al
0x115ca6: mov al, byte ptr [rbp - 0x1036b]
0x115cac: and al, 1
0x115cae: shl al, 6
0x115cb1: or cl, al
0x115cb3: mov al, byte ptr [rbp - 0x1036a]
0x115cb9: and al, 1
0x115cbb: shl al, 7
0x115cbe: or cl, al
0x115cc0: mov rax, qword ptr [rbp - 0x10340]
0x115cc7: mov byte ptr [rax], cl
0x115cc9: mov cl, byte ptr [rbp - 0x10369]
0x115ccf: mov al, byte ptr [rbp - 0x10368]
0x115cd5: and cl, 1
0x115cd8: and al, 1
0x115cda: shl al, 1
0x115cdc: or cl, al
0x115cde: mov al, byte ptr [rbp - 0x10367]
0x115ce4: and al, 1
0x115ce6: shl al, 2
0x115ce9: or cl, al
0x115ceb: mov al, byte ptr [rbp - 0x10366]
0x115cf1: and al, 1
0x115cf3: shl al, 3
0x115cf6: or cl, al
0x115cf8: mov al, byte ptr [rbp - 0x10365]
0x115cfe: and al, 1
0x115d00: shl al, 4
0x115d03: or cl, al
0x115d05: mov al, byte ptr [rbp - 0x10364]
0x115d0b: and al, 1
0x115d0d: shl al, 5
0x115d10: or cl, al
0x115d12: mov al, byte ptr [rbp - 0x10363]
0x115d18: and al, 1
0x115d1a: shl al, 6
0x115d1d: or cl, al
0x115d1f: mov al, byte ptr [rbp - 0x10362]
0x115d25: and al, 1
0x115d27: shl al, 7
0x115d2a: or cl, al
0x115d2c: mov rax, qword ptr [rbp - 0x10340]
0x115d33: mov byte ptr [rax + 1], cl
0x115d36: mov cl, byte ptr [rbp - 0x10361]
0x115d3c: mov al, byte ptr [rbp - 0x10360]
0x115d42: and r14b, 1
0x115d46: and al, 1
0x115d48: shl al, 1
0x115d4a: or r14b, al
0x115d4d: mov al, byte ptr [rbp - 0x1035f]
0x115d53: and al, 1
0x115d55: shl al, 2
0x115d58: or r14b, al
0x115d5b: mov al, byte ptr [rbp - 0x1035e]
0x115d61: and al, 1
0x115d63: shl al, 3
0x115d66: or r14b, al
0x115d69: mov al, byte ptr [rbp - 0x1035d]
0x115d6f: and cl, 1
0x115d72: shl cl, 4
0x115d75: or r14b, cl
0x115d78: mov rcx, qword ptr [rbp - 0x10340]
0x115d7f: and r13b, 1
0x115d83: shl r13b, 5
0x115d87: or r14b, r13b
0x115d8a: and r12b, 1
0x115d8e: shl r12b, 6
0x115d92: or r14b, r12b
0x115d95: and r15b, 1
0x115d99: shl r15b, 7
0x115d9d: or r14b, r15b
0x115da0: mov byte ptr [rcx + 2], r14b
0x115da4: and dl, 1
0x115da7: and bl, 1
0x115daa: shl bl, 1
0x115dac: or dl, bl
0x115dae: and r11b, 1
0x115db2: shl r11b, 2
0x115db6: or dl, r11b
0x115db9: and r10b, 1
0x115dbd: shl r10b, 3
0x115dc1: or dl, r10b
0x115dc4: and r9b, 1
0x115dc8: shl r9b, 4
0x115dcc: or dl, r9b
0x115dcf: and r8b, 1
0x115dd3: shl r8b, 5
0x115dd7: or dl, r8b
0x115dda: and dil, 1
0x115dde: shl dil, 6
0x115de2: or dl, dil
0x115de5: and sil, 1
0x115de9: shl sil, 7
0x115ded: or dl, sil
0x115df0: mov byte ptr [rcx + 3], dl
0x115df3: and al, 1
0x115df5: movzx eax, al
0x115df8: lea rsp, [rbp - 0x28]
0x115dfc: pop rbx
0x115dfd: pop r12
0x115dff: pop r13
0x115e01: pop r14
0x115e03: pop r15
0x115e05: pop rbp
0x115e06: ret

== F1  start 0x115e20  length 80 bytes ==
0x115e20: mov rcx, 0x3a99
0x115e27: mov rax, 0x141b
0x115e2e: mov rdx, 0x6f2
0x115e35: div cx
0x115e38: div cx
0x115e3b: div cx
0x115e3e: div cx
0x115e41: div cx
0x115e44: div cx
0x115e47: div cx
0x115e4a: div cx
0x115e4d: div cx
0x115e50: div cx
0x115e53: div cx
0x115e56: div cx
0x115e59: div cx
0x115e5c: div cx
0x115e5f: add qword ptr [rsp], rdx
0x115e63: ret
0x115e64: nop word ptr cs:[rax + rax]

== F2  start 0x115e80  length 40 bytes ==
0x115e80: rdtscp
0x115e83: shl rdx, 0x20
0x115e87: mov rsi, rdx
0x115e8a: or esi, eax
0x115e8c: mov al, byte ptr [rdi]
0x115e8e: rdtscp
0x115e91: shl rdx, 0x20
0x115e95: or edx, eax
0x115e97: sub rdx, rsi
0x115e9a: mov rdi, rdx
0x115e9d: mov qword ptr [rsp - 8], rdi
0x115ea2: mov rax, qword ptr [rsp - 8]
0x115ea7: ret

== F3  start 0x115ec0  length 694 bytes ==
0x115ec0: push r15
0x115ec2: push r14
0x115ec4: push rbx
0x115ec5: mov rbx, r9
0x115ec8: mov r11, r8
0x115ecb: mov r9, rcx
0x115ece: mov r8, rdx
0x115ed1: mov r15, qword ptr [rsp + 0x28]
0x115ed6: mov r14, qword ptr [rsp + 0x20]
0x115edb: call F1
0x115ee0: movzx rdi, byte ptr [rdi]
0x115ee4: movzx rsi, byte ptr [rsi]
0x115ee8: movzx r8, byte ptr [r8]
0x115eec: movzx r9, byte ptr [r9]
0x115ef0: movzx r11, byte ptr [r11]
0x115ef4: movzx rbx, byte ptr [rbx]
0x115ef8: lea r10, [r15 + rdi]
0x115efc: add r10, r11
0x115eff: mov r10b, byte ptr [r10 + r8 + 0x100]
0x115f07: lea r10, [r15 + rdi]
0x115f0b: add r10, rbx
0x115f0e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x115f16: lea r10, [r15 + rsi]
0x115f1a: add r10, rbx
0x115f1d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x115f25: lea r10, [r15 + rsi]
0x115f29: add r10, r11
0x115f2c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x115f34: lea r10, [r14 + rdi]
0x115f38: add r10, rbx
0x115f3b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x115f43: lea r10, [r14 + rdi]
0x115f47: add r10, r11
0x115f4a: mov r10b, byte ptr [r10 + r9 + 0x100]
0x115f52: lea r10, [r14 + rsi]
0x115f56: add r10, r11
0x115f59: mov r10b, byte ptr [r10 + r8 + 0x100]
0x115f61: lea r10, [r14 + rsi]
0x115f65: add r10, rbx
0x115f68: mov r10b, byte ptr [r10 + r9 + 0x100]
0x115f70: nop   [repeated 512 times]
0x116170: pop rbx
0x116171: pop r14
0x116173: pop r15
0x116175: ret

== F4  start 0x116190  length 596 bytes ==
0x116190: push rbx
0x116191: mov rbx, r9
0x116194: mov r11, r8
0x116197: mov r9, rcx
0x11619a: mov r8, rdx
0x11619d: call F1
0x1161a2: movzx rdi, byte ptr [rdi]
0x1161a6: movzx rsi, byte ptr [rsi]
0x1161aa: movzx r8, byte ptr [r8]
0x1161ae: movzx r9, byte ptr [r9]
0x1161b2: lea r10, [rbx + rdi]
0x1161b6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1161be: lea r10, [rbx + rsi]
0x1161c2: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1161ca: lea r10, [r11 + rdi]
0x1161ce: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1161d6: lea r10, [r11 + rsi]
0x1161da: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1161e2: nop   [repeated 512 times]
0x1163e2: pop rbx
0x1163e3: ret

== F5  start 0x116400  length 798 bytes ==
0x116400: push r15
0x116402: push r14
0x116404: push r13
0x116406: push r12
0x116408: push rbx
0x116409: mov rbx, r9
0x11640c: mov r11, r8
0x11640f: mov r9, rcx
0x116412: mov r8, rdx
0x116415: mov r13, qword ptr [rsp + 0x48]
0x11641a: mov r12, qword ptr [rsp + 0x40]
0x11641f: mov r15, qword ptr [rsp + 0x38]
0x116424: mov r14, qword ptr [rsp + 0x30]
0x116429: call F1
0x11642e: movzx rdi, byte ptr [rdi]
0x116432: movzx rsi, byte ptr [rsi]
0x116436: movzx r8, byte ptr [r8]
0x11643a: movzx r9, byte ptr [r9]
0x11643e: movzx r11, byte ptr [r11]
0x116442: movzx rbx, byte ptr [rbx]
0x116446: movzx r14, byte ptr [r14]
0x11644a: movzx r15, byte ptr [r15]
0x11644e: lea r10, [r13 + rdi]
0x116453: add r10, r14
0x116456: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11645e: lea r10, [r13 + rdi]
0x116463: add r10, r11
0x116466: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11646e: lea r10, [r13 + rdi]
0x116473: add r10, rbx
0x116476: add r10, r15
0x116479: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116481: lea r10, [r13 + rsi]
0x116486: add r10, rbx
0x116489: add r10, r15
0x11648c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116494: lea r10, [r13 + rsi]
0x116499: add r10, r14
0x11649c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1164a4: lea r10, [r13 + rsi]
0x1164a9: add r10, r11
0x1164ac: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1164b4: lea r10, [r12 + rdi]
0x1164b8: add r10, rbx
0x1164bb: add r10, r15
0x1164be: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1164c6: lea r10, [r12 + rdi]
0x1164ca: add r10, r14
0x1164cd: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1164d5: lea r10, [r12 + rdi]
0x1164d9: add r10, r11
0x1164dc: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1164e4: lea r10, [r12 + rsi]
0x1164e8: add r10, r14
0x1164eb: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1164f3: lea r10, [r12 + rsi]
0x1164f7: add r10, r11
0x1164fa: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116502: lea r10, [r12 + rsi]
0x116506: add r10, rbx
0x116509: add r10, r15
0x11650c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116514: nop   [repeated 512 times]
0x116714: pop rbx
0x116715: pop r12
0x116717: pop r13
0x116719: pop r14
0x11671b: pop r15
0x11671d: ret

== F6  start 0x116730  length 572 bytes ==
0x116730: push rbx
0x116731: mov rbx, r9
0x116734: mov r11, r8
0x116737: mov r9, rcx
0x11673a: mov r8, rdx
0x11673d: call F1
0x116742: movzx rdi, byte ptr [rdi]
0x116746: movzx rsi, byte ptr [rsi]
0x11674a: mov r10b, byte ptr [r9 + rsi + 0x100]
0x116752: mov r10b, byte ptr [r8 + rdi + 0x100]
0x11675a: mov r10b, byte ptr [rbx + rsi + 0x100]
0x116762: mov r10b, byte ptr [r11 + rdi + 0x100]
0x11676a: nop   [repeated 512 times]
0x11696a: pop rbx
0x11696b: ret

== F7  start 0x116980  length 606 bytes ==
0x116980: push r15
0x116982: push r14
0x116984: push rbx
0x116985: mov rbx, r9
0x116988: mov r11, r8
0x11698b: mov r9, rcx
0x11698e: mov r8, rdx
0x116991: mov r15, qword ptr [rsp + 0x28]
0x116996: mov r14, qword ptr [rsp + 0x20]
0x11699b: call F1
0x1169a0: movzx rdi, byte ptr [rdi]
0x1169a4: movzx rsi, byte ptr [rsi]
0x1169a8: mov r10b, byte ptr [r9 + rsi + 0x100]
0x1169b0: mov r10b, byte ptr [r8 + rdi + 0x100]
0x1169b8: mov r10b, byte ptr [rbx + rsi + 0x100]
0x1169c0: mov r10b, byte ptr [r11 + rdi + 0x100]
0x1169c8: mov r10b, byte ptr [r15 + rsi + 0x100]
0x1169d0: mov r10b, byte ptr [r14 + rdi + 0x100]
0x1169d8: nop   [repeated 512 times]
0x116bd8: pop rbx
0x116bd9: pop r14
0x116bdb: pop r15
0x116bdd: ret

== F8  start 0x116bf0  length 694 bytes ==
0x116bf0: push r15
0x116bf2: push r14
0x116bf4: push rbx
0x116bf5: mov rbx, r9
0x116bf8: mov r11, r8
0x116bfb: mov r9, rcx
0x116bfe: mov r8, rdx
0x116c01: mov r15, qword ptr [rsp + 0x28]
0x116c06: mov r14, qword ptr [rsp + 0x20]
0x116c0b: call F1
0x116c10: movzx rdi, byte ptr [rdi]
0x116c14: movzx rsi, byte ptr [rsi]
0x116c18: movzx r8, byte ptr [r8]
0x116c1c: movzx r9, byte ptr [r9]
0x116c20: movzx r11, byte ptr [r11]
0x116c24: movzx rbx, byte ptr [rbx]
0x116c28: lea r10, [r15 + rdi]
0x116c2c: add r10, rbx
0x116c2f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116c37: lea r10, [r15 + rdi]
0x116c3b: add r10, r11
0x116c3e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116c46: lea r10, [r15 + rsi]
0x116c4a: add r10, r11
0x116c4d: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116c55: lea r10, [r15 + rsi]
0x116c59: add r10, rbx
0x116c5c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116c64: lea r10, [r14 + rdi]
0x116c68: add r10, r11
0x116c6b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116c73: lea r10, [r14 + rdi]
0x116c77: add r10, rbx
0x116c7a: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116c82: lea r10, [r14 + rsi]
0x116c86: add r10, rbx
0x116c89: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116c91: lea r10, [r14 + rsi]
0x116c95: add r10, r11
0x116c98: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116ca0: nop   [repeated 512 times]
0x116ea0: pop rbx
0x116ea1: pop r14
0x116ea3: pop r15
0x116ea5: ret

== F9  start 0x116ec0  length 896 bytes ==
0x116ec0: push r15
0x116ec2: push r14
0x116ec4: push r13
0x116ec6: push r12
0x116ec8: push rbx
0x116ec9: mov rbx, r9
0x116ecc: mov r11, r8
0x116ecf: mov r9, rcx
0x116ed2: mov r8, rdx
0x116ed5: mov r13, qword ptr [rsp + 0x48]
0x116eda: mov r12, qword ptr [rsp + 0x40]
0x116edf: mov r15, qword ptr [rsp + 0x38]
0x116ee4: mov r14, qword ptr [rsp + 0x30]
0x116ee9: call F1
0x116eee: movzx rdi, byte ptr [rdi]
0x116ef2: movzx rsi, byte ptr [rsi]
0x116ef6: movzx r8, byte ptr [r8]
0x116efa: movzx r9, byte ptr [r9]
0x116efe: movzx r11, byte ptr [r11]
0x116f02: movzx rbx, byte ptr [rbx]
0x116f06: movzx r14, byte ptr [r14]
0x116f0a: movzx r15, byte ptr [r15]
0x116f0e: lea r10, [r13 + rdi]
0x116f13: add r10, r11
0x116f16: add r10, r15
0x116f19: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116f21: lea r10, [r13 + rdi]
0x116f26: add r10, rbx
0x116f29: add r10, r14
0x116f2c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116f34: lea r10, [r13 + rdi]
0x116f39: add r10, r11
0x116f3c: add r10, r14
0x116f3f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116f47: lea r10, [r13 + rdi]
0x116f4c: add r10, rbx
0x116f4f: add r10, r15
0x116f52: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116f5a: lea r10, [r13 + rsi]
0x116f5f: add r10, r11
0x116f62: add r10, r14
0x116f65: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116f6d: lea r10, [r13 + rsi]
0x116f72: add r10, rbx
0x116f75: add r10, r15
0x116f78: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116f80: lea r10, [r13 + rsi]
0x116f85: add r10, r11
0x116f88: add r10, r15
0x116f8b: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116f93: lea r10, [r13 + rsi]
0x116f98: add r10, rbx
0x116f9b: add r10, r14
0x116f9e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116fa6: lea r10, [r12 + rdi]
0x116faa: add r10, r11
0x116fad: add r10, r14
0x116fb0: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116fb8: lea r10, [r12 + rdi]
0x116fbc: add r10, rbx
0x116fbf: add r10, r15
0x116fc2: mov r10b, byte ptr [r10 + r8 + 0x100]
0x116fca: lea r10, [r12 + rdi]
0x116fce: add r10, r11
0x116fd1: add r10, r15
0x116fd4: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116fdc: lea r10, [r12 + rdi]
0x116fe0: add r10, rbx
0x116fe3: add r10, r14
0x116fe6: mov r10b, byte ptr [r10 + r9 + 0x100]
0x116fee: lea r10, [r12 + rsi]
0x116ff2: add r10, r11
0x116ff5: add r10, r15
0x116ff8: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117000: lea r10, [r12 + rsi]
0x117004: add r10, rbx
0x117007: add r10, r14
0x11700a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117012: lea r10, [r12 + rsi]
0x117016: add r10, r11
0x117019: add r10, r14
0x11701c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117024: lea r10, [r12 + rsi]
0x117028: add r10, rbx
0x11702b: add r10, r15
0x11702e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117036: nop   [repeated 512 times]
0x117236: pop rbx
0x117237: pop r12
0x117239: pop r13
0x11723b: pop r14
0x11723d: pop r15
0x11723f: ret

== F10  start 0x117250  length 596 bytes ==
0x117250: push rbx
0x117251: mov rbx, r9
0x117254: mov r11, r8
0x117257: mov r9, rcx
0x11725a: mov r8, rdx
0x11725d: call F1
0x117262: movzx rdi, byte ptr [rdi]
0x117266: movzx rsi, byte ptr [rsi]
0x11726a: movzx r8, byte ptr [r8]
0x11726e: movzx r9, byte ptr [r9]
0x117272: lea r10, [rbx + rdi]
0x117276: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11727e: lea r10, [rbx + rsi]
0x117282: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11728a: lea r10, [r11 + rdi]
0x11728e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117296: lea r10, [r11 + rsi]
0x11729a: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1172a2: nop   [repeated 512 times]
0x1174a2: pop rbx
0x1174a3: ret

== F11  start 0x1174c0  length 724 bytes ==
0x1174c0: push r15
0x1174c2: push r14
0x1174c4: push r13
0x1174c6: push r12
0x1174c8: push rbx
0x1174c9: mov rbx, r9
0x1174cc: mov r11, r8
0x1174cf: mov r9, rcx
0x1174d2: mov r8, rdx
0x1174d5: mov r13, qword ptr [rsp + 0x48]
0x1174da: mov r12, qword ptr [rsp + 0x40]
0x1174df: mov r15, qword ptr [rsp + 0x38]
0x1174e4: mov r14, qword ptr [rsp + 0x30]
0x1174e9: call F1
0x1174ee: movzx rdi, byte ptr [rdi]
0x1174f2: movzx rsi, byte ptr [rsi]
0x1174f6: movzx r8, byte ptr [r8]
0x1174fa: movzx r9, byte ptr [r9]
0x1174fe: movzx r11, byte ptr [r11]
0x117502: movzx rbx, byte ptr [rbx]
0x117506: movzx r14, byte ptr [r14]
0x11750a: movzx r15, byte ptr [r15]
0x11750e: lea r10, [r13 + rdi]
0x117513: add r10, r11
0x117516: add r10, r14
0x117519: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117521: lea r10, [r13 + rdi]
0x117526: add r10, rbx
0x117529: add r10, r15
0x11752c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117534: lea r10, [r13 + rsi]
0x117539: add r10, r11
0x11753c: add r10, r14
0x11753f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117547: lea r10, [r13 + rsi]
0x11754c: add r10, rbx
0x11754f: add r10, r15
0x117552: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11755a: lea r10, [r12 + r11]
0x11755e: mov r10b, byte ptr [r10 + r15 + 0x100]
0x117566: lea r10, [r12 + rbx]
0x11756a: mov r10b, byte ptr [r10 + r14 + 0x100]
0x117572: lea r10, [r12 + rdi]
0x117576: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11757e: lea r10, [r12 + rsi]
0x117582: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11758a: nop   [repeated 512 times]
0x11778a: pop rbx
0x11778b: pop r12
0x11778d: pop r13
0x11778f: pop r14
0x117791: pop r15
0x117793: ret

== F12  start 0x1177b0  length 896 bytes ==
0x1177b0: push r15
0x1177b2: push r14
0x1177b4: push r13
0x1177b6: push r12
0x1177b8: push rbx
0x1177b9: mov rbx, r9
0x1177bc: mov r11, r8
0x1177bf: mov r9, rcx
0x1177c2: mov r8, rdx
0x1177c5: mov r13, qword ptr [rsp + 0x48]
0x1177ca: mov r12, qword ptr [rsp + 0x40]
0x1177cf: mov r15, qword ptr [rsp + 0x38]
0x1177d4: mov r14, qword ptr [rsp + 0x30]
0x1177d9: call F1
0x1177de: movzx rdi, byte ptr [rdi]
0x1177e2: movzx rsi, byte ptr [rsi]
0x1177e6: movzx r8, byte ptr [r8]
0x1177ea: movzx r9, byte ptr [r9]
0x1177ee: movzx r11, byte ptr [r11]
0x1177f2: movzx rbx, byte ptr [rbx]
0x1177f6: movzx r14, byte ptr [r14]
0x1177fa: movzx r15, byte ptr [r15]
0x1177fe: lea r10, [r13 + rdi]
0x117803: add r10, r11
0x117806: add r10, r14
0x117809: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117811: lea r10, [r13 + rdi]
0x117816: add r10, rbx
0x117819: add r10, r15
0x11781c: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117824: lea r10, [r13 + rdi]
0x117829: add r10, r11
0x11782c: add r10, r15
0x11782f: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117837: lea r10, [r13 + rdi]
0x11783c: add r10, rbx
0x11783f: add r10, r14
0x117842: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11784a: lea r10, [r13 + rsi]
0x11784f: add r10, r11
0x117852: add r10, r15
0x117855: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11785d: lea r10, [r13 + rsi]
0x117862: add r10, rbx
0x117865: add r10, r14
0x117868: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117870: lea r10, [r13 + rsi]
0x117875: add r10, r11
0x117878: add r10, r14
0x11787b: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117883: lea r10, [r13 + rsi]
0x117888: add r10, rbx
0x11788b: add r10, r15
0x11788e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117896: lea r10, [r12 + rdi]
0x11789a: add r10, r11
0x11789d: add r10, r15
0x1178a0: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1178a8: lea r10, [r12 + rdi]
0x1178ac: add r10, rbx
0x1178af: add r10, r14
0x1178b2: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1178ba: lea r10, [r12 + rdi]
0x1178be: add r10, r11
0x1178c1: add r10, r14
0x1178c4: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1178cc: lea r10, [r12 + rdi]
0x1178d0: add r10, rbx
0x1178d3: add r10, r15
0x1178d6: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1178de: lea r10, [r12 + rsi]
0x1178e2: add r10, r11
0x1178e5: add r10, r14
0x1178e8: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1178f0: lea r10, [r12 + rsi]
0x1178f4: add r10, rbx
0x1178f7: add r10, r15
0x1178fa: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117902: lea r10, [r12 + rsi]
0x117906: add r10, r11
0x117909: add r10, r15
0x11790c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117914: lea r10, [r12 + rsi]
0x117918: add r10, rbx
0x11791b: add r10, r14
0x11791e: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117926: nop   [repeated 512 times]
0x117b26: pop rbx
0x117b27: pop r12
0x117b29: pop r13
0x117b2b: pop r14
0x117b2d: pop r15
0x117b2f: ret

== F13  start 0x117b40  length 798 bytes ==
0x117b40: push r15
0x117b42: push r14
0x117b44: push r13
0x117b46: push r12
0x117b48: push rbx
0x117b49: mov rbx, r9
0x117b4c: mov r11, r8
0x117b4f: mov r9, rcx
0x117b52: mov r8, rdx
0x117b55: mov r13, qword ptr [rsp + 0x48]
0x117b5a: mov r12, qword ptr [rsp + 0x40]
0x117b5f: mov r15, qword ptr [rsp + 0x38]
0x117b64: mov r14, qword ptr [rsp + 0x30]
0x117b69: call F1
0x117b6e: movzx rdi, byte ptr [rdi]
0x117b72: movzx rsi, byte ptr [rsi]
0x117b76: movzx r8, byte ptr [r8]
0x117b7a: movzx r9, byte ptr [r9]
0x117b7e: movzx r11, byte ptr [r11]
0x117b82: movzx rbx, byte ptr [rbx]
0x117b86: movzx r14, byte ptr [r14]
0x117b8a: movzx r15, byte ptr [r15]
0x117b8e: lea r10, [r13 + rdi]
0x117b93: add r10, r15
0x117b96: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117b9e: lea r10, [r13 + rdi]
0x117ba3: add r10, rbx
0x117ba6: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117bae: lea r10, [r13 + rdi]
0x117bb3: add r10, r11
0x117bb6: add r10, r14
0x117bb9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117bc1: lea r10, [r13 + rsi]
0x117bc6: add r10, r11
0x117bc9: add r10, r14
0x117bcc: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117bd4: lea r10, [r13 + rsi]
0x117bd9: add r10, r15
0x117bdc: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117be4: lea r10, [r13 + rsi]
0x117be9: add r10, rbx
0x117bec: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117bf4: lea r10, [r12 + rdi]
0x117bf8: add r10, r11
0x117bfb: add r10, r14
0x117bfe: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117c06: lea r10, [r12 + rdi]
0x117c0a: add r10, r15
0x117c0d: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117c15: lea r10, [r12 + rdi]
0x117c19: add r10, rbx
0x117c1c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117c24: lea r10, [r12 + rsi]
0x117c28: add r10, r15
0x117c2b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117c33: lea r10, [r12 + rsi]
0x117c37: add r10, rbx
0x117c3a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117c42: lea r10, [r12 + rsi]
0x117c46: add r10, r11
0x117c49: add r10, r14
0x117c4c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117c54: nop   [repeated 512 times]
0x117e54: pop rbx
0x117e55: pop r12
0x117e57: pop r13
0x117e59: pop r14
0x117e5b: pop r15
0x117e5d: ret

== F14  start 0x117e70  length 798 bytes ==
0x117e70: push r15
0x117e72: push r14
0x117e74: push r13
0x117e76: push r12
0x117e78: push rbx
0x117e79: mov rbx, r9
0x117e7c: mov r11, r8
0x117e7f: mov r9, rcx
0x117e82: mov r8, rdx
0x117e85: mov r13, qword ptr [rsp + 0x48]
0x117e8a: mov r12, qword ptr [rsp + 0x40]
0x117e8f: mov r15, qword ptr [rsp + 0x38]
0x117e94: mov r14, qword ptr [rsp + 0x30]
0x117e99: call F1
0x117e9e: movzx rdi, byte ptr [rdi]
0x117ea2: movzx rsi, byte ptr [rsi]
0x117ea6: movzx r8, byte ptr [r8]
0x117eaa: movzx r9, byte ptr [r9]
0x117eae: movzx r11, byte ptr [r11]
0x117eb2: movzx rbx, byte ptr [rbx]
0x117eb6: movzx r14, byte ptr [r14]
0x117eba: movzx r15, byte ptr [r15]
0x117ebe: lea r10, [r13 + rdi]
0x117ec3: add r10, r11
0x117ec6: add r10, r14
0x117ec9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117ed1: lea r10, [r13 + rdi]
0x117ed6: add r10, r15
0x117ed9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117ee1: lea r10, [r13 + rdi]
0x117ee6: add r10, rbx
0x117ee9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117ef1: lea r10, [r13 + rsi]
0x117ef6: add r10, r15
0x117ef9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117f01: lea r10, [r13 + rsi]
0x117f06: add r10, rbx
0x117f09: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117f11: lea r10, [r13 + rsi]
0x117f16: add r10, r11
0x117f19: add r10, r14
0x117f1c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117f24: lea r10, [r12 + rdi]
0x117f28: add r10, r15
0x117f2b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117f33: lea r10, [r12 + rdi]
0x117f37: add r10, rbx
0x117f3a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117f42: lea r10, [r12 + rdi]
0x117f46: add r10, r11
0x117f49: add r10, r14
0x117f4c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117f54: lea r10, [r12 + rsi]
0x117f58: add r10, r11
0x117f5b: add r10, r14
0x117f5e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x117f66: lea r10, [r12 + rsi]
0x117f6a: add r10, r15
0x117f6d: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117f75: lea r10, [r12 + rsi]
0x117f79: add r10, rbx
0x117f7c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x117f84: nop   [repeated 512 times]
0x118184: pop rbx
0x118185: pop r12
0x118187: pop r13
0x118189: pop r14
0x11818b: pop r15
0x11818d: ret

== F15  start 0x1181a0  length 724 bytes ==
0x1181a0: push r15
0x1181a2: push r14
0x1181a4: push r13
0x1181a6: push r12
0x1181a8: push rbx
0x1181a9: mov rbx, r9
0x1181ac: mov r11, r8
0x1181af: mov r9, rcx
0x1181b2: mov r8, rdx
0x1181b5: mov r13, qword ptr [rsp + 0x48]
0x1181ba: mov r12, qword ptr [rsp + 0x40]
0x1181bf: mov r15, qword ptr [rsp + 0x38]
0x1181c4: mov r14, qword ptr [rsp + 0x30]
0x1181c9: call F1
0x1181ce: movzx rdi, byte ptr [rdi]
0x1181d2: movzx rsi, byte ptr [rsi]
0x1181d6: movzx r8, byte ptr [r8]
0x1181da: movzx r9, byte ptr [r9]
0x1181de: movzx r11, byte ptr [r11]
0x1181e2: movzx rbx, byte ptr [rbx]
0x1181e6: movzx r14, byte ptr [r14]
0x1181ea: movzx r15, byte ptr [r15]
0x1181ee: lea r10, [r13 + rdi]
0x1181f3: add r10, r11
0x1181f6: add r10, r14
0x1181f9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118201: lea r10, [r13 + rdi]
0x118206: add r10, rbx
0x118209: add r10, r15
0x11820c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118214: lea r10, [r13 + rsi]
0x118219: add r10, r11
0x11821c: add r10, r14
0x11821f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118227: lea r10, [r13 + rsi]
0x11822c: add r10, rbx
0x11822f: add r10, r15
0x118232: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11823a: lea r10, [r12 + r11]
0x11823e: mov r10b, byte ptr [r10 + r15 + 0x100]
0x118246: lea r10, [r12 + rbx]
0x11824a: mov r10b, byte ptr [r10 + r14 + 0x100]
0x118252: lea r10, [r12 + rdi]
0x118256: mov r10b, byte ptr [r10 + r8 + 0x100]
0x11825e: lea r10, [r12 + rsi]
0x118262: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11826a: nop   [repeated 512 times]
0x11846a: pop rbx
0x11846b: pop r12
0x11846d: pop r13
0x11846f: pop r14
0x118471: pop r15
0x118473: ret

== F16  start 0x118490  length 724 bytes ==
0x118490: push r15
0x118492: push r14
0x118494: push r13
0x118496: push r12
0x118498: push rbx
0x118499: mov rbx, r9
0x11849c: mov r11, r8
0x11849f: mov r9, rcx
0x1184a2: mov r8, rdx
0x1184a5: mov r13, qword ptr [rsp + 0x48]
0x1184aa: mov r12, qword ptr [rsp + 0x40]
0x1184af: mov r15, qword ptr [rsp + 0x38]
0x1184b4: mov r14, qword ptr [rsp + 0x30]
0x1184b9: call F1
0x1184be: movzx rdi, byte ptr [rdi]
0x1184c2: movzx rsi, byte ptr [rsi]
0x1184c6: movzx r8, byte ptr [r8]
0x1184ca: movzx r9, byte ptr [r9]
0x1184ce: movzx r11, byte ptr [r11]
0x1184d2: movzx rbx, byte ptr [rbx]
0x1184d6: movzx r14, byte ptr [r14]
0x1184da: movzx r15, byte ptr [r15]
0x1184de: lea r10, [r13 + rdi]
0x1184e3: add r10, rbx
0x1184e6: add r10, r15
0x1184e9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1184f1: lea r10, [r13 + rdi]
0x1184f6: add r10, r11
0x1184f9: add r10, r15
0x1184fc: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118504: lea r10, [r13 + rsi]
0x118509: add r10, rbx
0x11850c: add r10, r14
0x11850f: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118517: lea r10, [r13 + rsi]
0x11851c: add r10, r11
0x11851f: add r10, r14
0x118522: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11852a: lea r10, [r12 + r8]
0x11852e: mov r10b, byte ptr [r10 + r11 + 0x100]
0x118536: lea r10, [r12 + r9]
0x11853a: mov r10b, byte ptr [r10 + rbx + 0x100]
0x118542: lea r10, [r12 + rdi]
0x118546: mov r10b, byte ptr [r10 + r14 + 0x100]
0x11854e: lea r10, [r12 + rsi]
0x118552: mov r10b, byte ptr [r10 + r15 + 0x100]
0x11855a: nop   [repeated 512 times]
0x11875a: pop rbx
0x11875b: pop r12
0x11875d: pop r13
0x11875f: pop r14
0x118761: pop r15
0x118763: ret

== F17  start 0x118780  length 724 bytes ==
0x118780: push r15
0x118782: push r14
0x118784: push r13
0x118786: push r12
0x118788: push rbx
0x118789: mov rbx, r9
0x11878c: mov r11, r8
0x11878f: mov r9, rcx
0x118792: mov r8, rdx
0x118795: mov r13, qword ptr [rsp + 0x48]
0x11879a: mov r12, qword ptr [rsp + 0x40]
0x11879f: mov r15, qword ptr [rsp + 0x38]
0x1187a4: mov r14, qword ptr [rsp + 0x30]
0x1187a9: call F1
0x1187ae: movzx rdi, byte ptr [rdi]
0x1187b2: movzx rsi, byte ptr [rsi]
0x1187b6: movzx r8, byte ptr [r8]
0x1187ba: movzx r9, byte ptr [r9]
0x1187be: movzx r11, byte ptr [r11]
0x1187c2: movzx rbx, byte ptr [rbx]
0x1187c6: movzx r14, byte ptr [r14]
0x1187ca: movzx r15, byte ptr [r15]
0x1187ce: lea r10, [r13 + rdi]
0x1187d3: add r10, r11
0x1187d6: add r10, r15
0x1187d9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x1187e1: lea r10, [r13 + rdi]
0x1187e6: add r10, rbx
0x1187e9: add r10, r15
0x1187ec: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1187f4: lea r10, [r13 + rsi]
0x1187f9: add r10, r11
0x1187fc: add r10, r14
0x1187ff: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118807: lea r10, [r13 + rsi]
0x11880c: add r10, rbx
0x11880f: add r10, r14
0x118812: mov r10b, byte ptr [r10 + r9 + 0x100]
0x11881a: lea r10, [r12 + r8]
0x11881e: mov r10b, byte ptr [r10 + rbx + 0x100]
0x118826: lea r10, [r12 + r9]
0x11882a: mov r10b, byte ptr [r10 + r11 + 0x100]
0x118832: lea r10, [r12 + rdi]
0x118836: mov r10b, byte ptr [r10 + r14 + 0x100]
0x11883e: lea r10, [r12 + rsi]
0x118842: mov r10b, byte ptr [r10 + r15 + 0x100]
0x11884a: nop   [repeated 512 times]
0x118a4a: pop rbx
0x118a4b: pop r12
0x118a4d: pop r13
0x118a4f: pop r14
0x118a51: pop r15
0x118a53: ret

== F18  start 0x118a70  length 798 bytes ==
0x118a70: push r15
0x118a72: push r14
0x118a74: push r13
0x118a76: push r12
0x118a78: push rbx
0x118a79: mov rbx, r9
0x118a7c: mov r11, r8
0x118a7f: mov r9, rcx
0x118a82: mov r8, rdx
0x118a85: mov r13, qword ptr [rsp + 0x48]
0x118a8a: mov r12, qword ptr [rsp + 0x40]
0x118a8f: mov r15, qword ptr [rsp + 0x38]
0x118a94: mov r14, qword ptr [rsp + 0x30]
0x118a99: call F1
0x118a9e: movzx rdi, byte ptr [rdi]
0x118aa2: movzx rsi, byte ptr [rsi]
0x118aa6: movzx r8, byte ptr [r8]
0x118aaa: movzx r9, byte ptr [r9]
0x118aae: movzx r11, byte ptr [r11]
0x118ab2: movzx rbx, byte ptr [rbx]
0x118ab6: movzx r14, byte ptr [r14]
0x118aba: movzx r15, byte ptr [r15]
0x118abe: lea r10, [r13 + rdi]
0x118ac3: add r10, rbx
0x118ac6: add r10, r15
0x118ac9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118ad1: lea r10, [r13 + rdi]
0x118ad6: add r10, r14
0x118ad9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118ae1: lea r10, [r13 + rdi]
0x118ae6: add r10, r11
0x118ae9: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118af1: lea r10, [r13 + rsi]
0x118af6: add r10, r14
0x118af9: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118b01: lea r10, [r13 + rsi]
0x118b06: add r10, r11
0x118b09: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118b11: lea r10, [r13 + rsi]
0x118b16: add r10, rbx
0x118b19: add r10, r15
0x118b1c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118b24: lea r10, [r12 + rdi]
0x118b28: add r10, r14
0x118b2b: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118b33: lea r10, [r12 + rdi]
0x118b37: add r10, r11
0x118b3a: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118b42: lea r10, [r12 + rdi]
0x118b46: add r10, rbx
0x118b49: add r10, r15
0x118b4c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118b54: lea r10, [r12 + rsi]
0x118b58: add r10, rbx
0x118b5b: add r10, r15
0x118b5e: mov r10b, byte ptr [r10 + r8 + 0x100]
0x118b66: lea r10, [r12 + rsi]
0x118b6a: add r10, r14
0x118b6d: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118b75: lea r10, [r12 + rsi]
0x118b79: add r10, r11
0x118b7c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x118b84: nop   [repeated 512 times]
0x118d84: pop rbx
0x118d85: pop r12
0x118d87: pop r13
0x118d89: pop r14
0x118d8b: pop r15
0x118d8d: ret
```

