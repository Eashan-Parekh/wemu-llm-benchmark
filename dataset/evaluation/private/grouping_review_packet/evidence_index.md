# Evidence index

Confidential: never give this packet to a model under test.

Paths are relative to the repository root. Source excerpts are in `artifact_context.md`. Vector IDs refer to
`dataset/ground_truth.csv`; their outputs come from repository code and were reproduced in the WeMu emulator.
**Nothing here was verified on a physical processor.**

- **Direct:** what can be read or observed in the cited material.
- **Inference:** a step beyond it that is needed to apply the claim to the binary.

**Disassembly:** for each artifact the analyzed function is located (table below), but **no entry traces an
individual behavior fact to specific instructions**. The logic is carried out indirectly by the circuit, and
that tracing was not done.

| Artifact | Binary | Function (entry address) | Disassembly file |
|---|---|---|---|
| FLEXO-AND | `src/gates/flexo/gates/gate_and.elf` | `_Z12__weird__andbbRb` (0x11e0) | `src/gates/flexo/gates/gate_and_objdump.txt` |
| FLEXO-XOR | `src/gates/flexo/gates/gate_xor.elf` | `_Z12__weird__xorbbRb` (0x1a00) | `src/gates/flexo/gates/gate_xor_objdump.txt` |
| FLEXO-MUX | `src/gates/flexo/gates/gate_mux.elf` | `_Z12__weird__muxbbbRb` (0x1c20) | `src/gates/flexo/gates/gate_mux_objdump.txt` |
| FLEXO-SHA1-ROUND | `src/gates/flexo/sha1/sha1_round.elf` | `__weird__sha1_round` (0x1550) | `src/gates/flexo/sha1/sha1_round_objdump.txt` |
| FLEXO-AES-ROUND | `src/gates/flexo/aes/aes_round-16.elf` | `__weird__aes_round` (0x1c30) | `src/gates/flexo/aes/aes_round-16_objdump.txt` |
| FLEXO-SIMON32 | `src/gates/flexo/simon/simon32-14.elf` | `__weird__simon_encrypt` (0x1440) | `src/gates/flexo/simon/simon32-14_objdump.txt` |
| FLEXO-ALU | `src/gates/flexo/alu/ALU-2.elf` | `_Z12__weird__aluPhS_S_S_S_` (0x12d0) | `src/gates/flexo/alu/ALU-2_objdump.txt` |

The three one-bit artifacts use byte-identical binaries and differ by function address.

## FLEXO-AND

### AND-B1

Fact: Output is 1 only when both inputs are 1, otherwise 0.

- Source: `src/unit_tests.py` line 81 (expected-value function); `src/tests/flexo_tests.py` line 93 (call). No source for the function itself.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `AND-00`, `-01`, `-10`, `-11`: every input; emulator output matches.
- Direct: The test's expected values and the emulator outputs over every input.
- Inference: The inner function's name ends in `8`, which read as a truth table matches. The meaning of that number is undocumented.

## FLEXO-XOR

### XOR-B1

Fact: Output is 1 exactly when the two inputs differ.

- Source: `src/unit_tests.py` line 97 (expected-value function); `src/tests/flexo_tests.py` line 156 (call). No source for the function itself.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `XOR-00`, `-01`, `-10`, `-11`: every input; emulator output matches.
- Direct: The test's expected values and the emulator outputs over every input.
- Inference: The inner function's name ends in `6`, which read as a truth table matches. The meaning of that number is undocumented.

## FLEXO-MUX

### MUX-B1

Fact: The third parameter selects between the first and second.

- Source: `src/unit_tests.py` line 109 (`a if sel == 0 else b`); `src/tests/flexo_tests.py` line 207 (parameter order). No source for the function itself.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `MUX-000` to `MUX-111`: every input; emulator output matches. Rows with differing first and second inputs (`010`, `011`, `100`, `101`) show the selection.
- Direct: The test's expected values and the emulator outputs over every input.
- Inference: The inner function's name ends in `172`, which matches the truth table only under a reordering chosen to fit.

### MUX-B2

Fact: Selector 0 returns the first parameter; selector 1 returns the second.

- Source: `src/unit_tests.py` line 109 (`a if sel == 0 else b`); `src/tests/flexo_tests.py` line 207 (parameter order). No source for the function itself.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `MUX-000` to `MUX-111`: every input; emulator output matches. Rows with differing first and second inputs (`010`, `011`, `100`, `101`) show the selection.
- Direct: The test's expected values and the emulator outputs over every input.
- Inference: The inner function's name ends in `172`, which matches the truth table only under a reordering chosen to fit.

## FLEXO-SHA1-ROUND

### SHA-B1

Fact: Uses the first state word rotated left by 5.

- Source: `src/gates/flexo/sha1/source/sha1.h` lines 1, 16, 22; `src/tests/ref/sha1_round/sha1_round.c` line 33.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

### SHA-B2

Fact: Uses the choose function (b AND c) OR (NOT b AND d).

- Source: `src/gates/flexo/sha1/source/sha1.h` lines 6, 21; `src/gates/flexo/sha1/source/sha1_round.c` line 14 (round type 1); `src/tests/ref/sha1_round/sha1_round.c` lines 19-21.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

### SHA-B3a

Fact: The new first word is the 32-bit modular sum of five terms: the rotated first word, the choose-function result, the fifth word, the message word and a round constant.

- Source: `src/gates/flexo/sha1/source/sha1.h` lines 22-23; `src/tests/ref/sha1_round/sha1_round.c` lines 33-35.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

### SHA-B3b

Fact: The round constant is 0x5A827999.

- Source: `src/gates/flexo/sha1/source/sha1.h` line 10 with line 22; `src/gates/flexo/sha1/source/sha1_round.c` line 14; `src/tests/ref/sha1_round/sha1_round.c` line 4.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

### SHA-B4a

Fact: The second state word, rotated left by 30, becomes the new third word.

- Source: `src/gates/flexo/sha1/source/sha1.h` line 25; `src/tests/ref/sha1_round/sha1_round.c` line 37.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example. For this claim, each vector's third output word equals the second input word rotated by 30.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

### SHA-B4b

Fact: The other words shift down one place: new second = old first, new fourth = old third, new fifth = old fourth.

- Source: `src/gates/flexo/sha1/source/sha1.h` lines 24, 26, 27; `src/tests/ref/sha1_round/sha1_round.c` lines 36, 38, 39.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example. For this claim, each vector's second, fourth and fifth output words equal the first, third and fourth input words.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

### SHA-B5

Fact: Computes exactly one round.

- Source: `src/gates/flexo/sha1/source/sha1.h` lines 15-29 (no loop, no further addition); `src/gates/flexo/sha1/source/sha1_round.c` lines 12-14.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: All 7 SHA-1 vectors agree with the formula as a whole; `SHA1R-FIPS-T0`, `-T1`, `-T15` also match NIST's published example.
- Direct: The source and reference lines; the vectors' outputs.
- Inference: That the binary was built from this source, and that it behaves this way on untested inputs.

## FLEXO-AES-ROUND

### AES-B1

Fact: Applies the AES byte substitution to all 16 bytes.

- Source: `src/gates/flexo/aes/source/aes_round.c` lines 11-15, 21; `src/gates/flexo/aes/source/aes.h` lines 107-176 (S-box circuit) and 198-216; `src/tests/ref/aes_round/aes_round.c` lines 8-26, 30-35.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors agree with the whole function; `AESR-FIPS-R1` also matches FIPS 197. They test all steps together, not this step alone.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs. That the source's logic circuit equals the standard substitution table was not checked exhaustively.

### AES-B2

Fact: Applies the ShiftRows byte permutation.

- Source: `src/gates/flexo/aes/source/aes.h` lines 198-216 (index order); `src/tests/ref/aes_round/aes_round.c` lines 30-35.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors agree with the whole function; `AESR-FIPS-R1` also matches FIPS 197. They test all steps together, not this step alone.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### AES-B3

Fact: Applies MixColumns.

- Source: `src/gates/flexo/aes/source/aes.h` lines 18 and 218-241; `src/tests/ref/aes_round/aes_round.c` lines 37-43.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors agree with the whole function; `AESR-FIPS-R1` also matches FIPS 197. They test all steps together, not this step alone.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### AES-B4

Fact: XORs the result with the 16-byte second parameter (round key).

- Source: `src/gates/flexo/aes/source/aes.h` lines 218-241 (`^ key[n]`); `src/gates/flexo/aes/source/aes_round.c` line 22; `src/tests/ref/aes_round/aes_round.c` lines 40-43.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors agree with the whole function; `AESR-FIPS-R1` also matches FIPS 197. They test all steps together, not this step alone.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### AES-B5a

Fact: Computes exactly one full round.

- Source: `src/gates/flexo/aes/source/aes_round.c` lines 17-23 (one pass, no loop); `src/tests/ref/aes_round/aes_round.c` lines 28-44.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors agree with the whole function; `AESR-FIPS-R1` also matches FIPS 197. They test all steps together, not this step alone.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### AES-B5b

Fact: The key is used as given; no key schedule is computed.

- Source: `src/gates/flexo/aes/source/aes_round.c` lines 17-23 and `src/gates/flexo/aes/source/aes.h` lines 218-241 (`key` is read directly; no expansion is called); `src/tests/ref/aes_round/aes_round.c` lines 28-44.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors agree with the whole function; `AESR-FIPS-R1` also matches FIPS 197. They test all steps together, not this step alone.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

## FLEXO-SIMON32

### SIM-B1a

Fact: Works on two 16-bit halves in a Feistel structure.

- Source: `src/gates/flexo/simon/source/simon32.c` lines 16-19, 68-69; `src/tests/ref/simon32/simon32.c` lines 9-12, 17-18.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B1b

Fact: The halves are loaded from and stored to memory big-endian.

- Source: `src/gates/flexo/simon/source/simon32.c` lines 68-69, 90-93; `src/tests/ref/simon32/simon32.c` lines 17-18, 35-38.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B2

Fact: Round function is (x rol 1 AND x rol 8) XOR (x rol 2).

- Source: `src/gates/flexo/simon/source/simon32.c` lines 15-17; `src/tests/ref/simon32/simon32.c` line 10.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B3a

Fact: Each round sets the new x to y XOR f(x) XOR the round key.

- Source: `src/gates/flexo/simon/source/simon32.c` lines 17, 19; `src/tests/ref/simon32/simon32.c` lines 10, 12.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B3b

Fact: Each round sets the new y to the old x.

- Source: `src/gates/flexo/simon/source/simon32.c` line 18; `src/tests/ref/simon32/simon32.c` line 11.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B4a

Fact: Further round keys are expanded from four 16-bit key words.

- Source: `src/gates/flexo/simon/source/simon32.c` lines 74-77, 85-87; `src/tests/ref/simon32/simon32.c` lines 22-31.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B4b

Fact: Key expansion uses a right rotation by 3.

- Source: `src/gates/flexo/simon/source/simon32.c` line 22; `src/tests/ref/simon32/simon32.c` line 27.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B4c

Fact: Key expansion uses a right rotation by 1.

- Source: `src/gates/flexo/simon/source/simon32.c` line 23; `src/tests/ref/simon32/simon32.c` line 29.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B4d

Fact: Key expansion XORs in the constant 3.

- Source: `src/gates/flexo/simon/source/simon32.c` line 24; `src/tests/ref/simon32/simon32.c` line 30.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B4e

Fact: Key expansion XORs in one bit per step from a constant bit sequence.

- Source: `src/gates/flexo/simon/source/simon32.c` lines 24, 71; `src/tests/ref/simon32/simon32.c` lines 25, 30.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs.

### SIM-B5

Fact: Performs 32 rounds.

- Source: `src/gates/flexo/simon/source/simon32.c` lines 11-13, 79-88; `src/tests/ref/simon32/simon32.c` lines 3-5, 32-34.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: 4 vectors (`SIMON-*`) agree with the repository reference as a whole. They do not test this claim alone, and no retrieved published vector exists.
- Direct: The source and reference lines.
- Inference: That the binary was built from this source, and behavior on untested inputs. The count is the source default; that the binary uses it is inferred from the vectors matching the 32-round reference.

## FLEXO-ALU

### ALU-B1a

Fact: Control bit 0 replaces the first operand with zero.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 26, 36; `src/tests/ref/alu/alu.c` lines 10-11.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c01-x05-y03` (x=5, y=3, control=1: result=0, zr=1, ng=0); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B1b

Fact: Control bit 2 replaces the second operand with zero.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 28, 46; `src/tests/ref/alu/alu.c` lines 14-15.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c04-x05-y03` (x=5, y=3, control=4: result=0, zr=1, ng=0); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B2a

Fact: Control bit 1 bitwise inverts the first operand.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 27, 41-42; `src/tests/ref/alu/alu.c` lines 12-13.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c02-x05-y03` (x=5, y=3, control=2: result=2, zr=0, ng=0); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B2b

Fact: Control bit 3 bitwise inverts the second operand.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 29, 50-51; `src/tests/ref/alu/alu.c` lines 16-17.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c08-x05-y03` (x=5, y=3, control=8: result=4, zr=0, ng=0); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B2c

Fact: Operand inversion is applied after the optional zeroing.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 36, 41-42, 46, 50-51; `src/tests/ref/alu/alu.c` lines 10-17.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c03-x05-y03` (x=5, y=3, control=3, which zeroes and inverts the first operand): result=3.
- Direct: The source and reference lines; the output of the named vector.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested. That the vector reflects this order: zeroing then inverting gives 1111 AND 0011 = 3, whereas the reverse order would give 0.

### ALU-B3

Fact: Control bit 4 selects 4-bit addition (1) or bitwise AND (0).

- Source: `src/gates/flexo/alu/source/ALU.v` lines 30, 55, 58, 61; `src/tests/ref/alu/alu.c` lines 18-20, 24.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c16-x05-y03` (x=5, y=3, control=16: result=8, zr=0, ng=1); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B4

Fact: Control bit 5 inverts the result.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 31, 66; `src/tests/ref/alu/alu.c` lines 21-22, 24.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c32-x05-y03` (x=5, y=3, control=32: result=14, zr=0, ng=1); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B5

Fact: Output bit 4 is set when the 4-bit result is zero.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 75-76; `src/tests/ref/alu/alu.c` lines 27-29.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c01-x05-y03` (x=5, y=3, control=1: result=0, zr=1, ng=0); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

### ALU-B6

Fact: Output bit 5 equals the top bit of the 4-bit result.

- Source: `src/gates/flexo/alu/source/ALU.v` lines 81; `src/tests/ref/alu/alu.c` lines 30-31.
- Disassembly: function located (table above); not traced to this fact.
- Ground truth: `ALU-c32-x05-y03` (x=5, y=3, control=32: result=14, zr=0, ng=1); compare `ALU-c00-x05-y03` (x=5, y=3, control=0: result=1, zr=0, ng=0).
- Direct: The source and reference lines; the outputs of the named vectors.
- Inference: That the binary was generated from `ALU.v` (`ALU.cpp` holds only a stub for it), and behavior for inputs not tested.

## Evidence that could not be located

1. Instruction-level disassembly evidence for any individual behavior fact (all artifacts).
2. Source code for the AND, XOR and MUX functions.
3. A retrieved published Simon32/64 test vector.
4. Vectors that isolate individual AES or Simon32 steps.
5. Proof that any listed source file produced the corresponding binary.
6. An exhaustive check of the AES substitution circuit against the standard table.
