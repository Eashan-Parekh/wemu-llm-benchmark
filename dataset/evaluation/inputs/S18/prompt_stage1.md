You are analyzing one low-level program function. Sample ID: S18.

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
  "sample_id": "S18",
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

### source.txt

```
Language: C

   1  #ifndef v0
   2      #define v0 32
   3  #endif
   4  #define v1(v2, v3) ((v2 >> v3) | (v2 << (16 - v3)))
   5  #define v4(v2, v3) ((v2 << v3) | (v2 >> (16 - v3)))
   6  #define v5(v2, v6, v7) \
   7      v8 = (v4(v2, 1) & v4(v2, 8)) ^ v6 ^ v4(v2, 2); \
   8      v6 = v2; \
   9      v2 = v8 ^ v7;
  10  #define v9(v10, v11, v12, v13, v14, v15) \
  11      v16 = v13; \
  12      v8 = v1(v13, 3) ^ v11; \
  13      v8 ^= v1(v8, 1); \
  14      v13 = ~v10 ^ v8 ^ 3 ^ ((v14 >> (v15 - 4)) & 1); \
  15      v10 = v11; \
  16      v11 = v12; \
  17      v12 = v16;
  18  
  19  typedef unsigned char v17;
  20  bool F0(v17* v19, v17* v20, v17* v21, v17* v22) {
  21      uint16_t v2 = v19[1] | (v19[0] << 8);
  22      uint16_t v6 = v19[3] | (v19[2] << 8);
  23      uint16_t v10, v11, v12, v13, v23;
  24      uint32_t v14 = 0b10110011100001101010010001011111;
  25      uint16_t v8, v16;
  26  
  27      v10 = v20[7] | (v20[6] << 8);
  28      v11 = v20[5] | (v20[4] << 8);
  29      v12 = v20[3] | (v20[2] << 8);
  30      v13 = v20[1] | (v20[0] << 8);
  31  
  32      v5(v2, v6, v10);
  33      v5(v2, v6, v11);
  34      v5(v2, v6, v12);
  35      v5(v2, v6, v13);
  36  
  37      #pragma unroll
  38      for (unsigned v15 = 4; v15 < v0; ++v15) {
  39          v9(v10, v11, v12, v13, v14, v15);
  40          v5(v2, v6, v13);
  41      }
  42  
  43      v21[0] = v2 >> 8;
  44      v21[1] = v2;
  45      v21[2] = v6 >> 8;
  46      v21[3] = v6;
  47  
  48      v22[0] = v19[0];
  49      return v22[0];
  50  }
```

