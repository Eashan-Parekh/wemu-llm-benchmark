# Why `gate_and.elf`, `gate_xor.elf` and `gate_mux.elf` are identical

## Finding
They are one executable containing eight gate functions, stored under eight file names.
The behavior of a "gate artifact" is determined by the **entry address** that WeMu emulates,
not by the file. File names are not evidence of behavior.

## Evidence

### 1. Identical content (observed)
- All eight files `src/gates/flexo/gates/gate_{and,or,not,nand,xor,mux,xor3,xor4}.elf` have
  SHA-256 `c4ca94f4bb68541ef68b7ea2c896cb84715dce71ae48f3f64e62c3ed42134f30`,
  build ID `27d43051aee19b5754775c07dd14d504cb714b86`, and the same git blob
  `fb64ca3b07ede766a590cd9c115a78c95ca1f97c`.
- Git shows them all added in one commit, `7eeca4a` ("init commit"), with no later change.

### 2. One program with every gate (observed)
- The symbol table holds eight `__weird__*` functions and eight `__DualGate__*` functions.
- `main` calls a test routine eight times; its eight lambdas call, in order,
  `__weird__` and, or, not, nand, xor, mux, xor3, xor4.
- The only source file name found among the binary's strings is `test.cpp`, which is not in the repository.

### 3. The wrappers select a function by address (observed, `src/tests/flexo_tests.py`)

| Function | Start address | Inner gate called | Observed table | Table suffix in inner name |
|---|---|---|---|---|
| and | 0x11e0 | `__DualGate__2_1_8` | 0001 | 8 |
| or | 0x1400 | `__DualGate__2_1_14` | 0111 | 14 |
| not | 0x1620 | `__DualGate__1_1_1` | 10 | 1 |
| nand | 0x17e0 | `__DualGate__2_1_7` | 1110 | 7 |
| xor | 0x1a00 | `__DualGate__2_1_6` | 0110 | 6 |
| mux | 0x1c20 | `__DualGate__3_1_172` | 00011011 | 172 (see note) |
| xor3 | 0x1ed0 | `__DualGate__3_1_150` | 01101001 | 150 |
| xor4 | 0x2180 | `__DualGate__4_1_27030` | 0110100110010110 | 27030 |

"Observed table" lists outputs for inputs in ascending binary order, first argument as the most
significant bit.

### 4. Behavior depends on the address within one file (emulated)
`run_emulator.py` called all eight addresses inside **`gate_and.elf` alone**, over every input.
The eight tables above are the result (`emulator_results.json`, `gate_address_probe`).
The official AND, XOR and MUX wrappers, each using its own file name, matched all 16 fixed vectors.

### Note on the numeric suffix (inference)
Reading each table as a binary number (row 0 = least significant bit) gives the suffix in the inner
function's name for seven gates. For MUX this holds only when the rows are ordered `(sel, in1, in2)`
rather than the wrapper's `(in1, in2, sel)`. The ordering was chosen to fit, and the meaning of the
suffix is not documented in the repository, so treat this as corroboration, not independent proof.

## What is not established
- **Why** eight copies were made. A per-gate file layout for the catalog or test harness is plausible,
  but no repository text says so.
- The build process: `test.cpp` and the compiler invocation are absent.
- `src/gates/flexo/gates.elf` exports the same sixteen gate symbol names but is a different build
  (different hash and addresses; its return-address delay routine differs). Its behavior was not tested.
- Physical-CPU behavior.

## Disassembly files
The eight `gate_*_objdump.txt` files are separate files. Those for AND and MUX differ only in the
file-name header line. The XOR one also has 8 hand-added `//` comments naming internal signals
(for example `In1_p`). `gates_objdump.txt` has 37 lines with `//` comments.

## Consequences for the dataset and evaluation
1. The 25 catalog records contain **18 unique binaries**.
2. In `evaluation_subset.csv`, three artifacts share one binary. Each must be defined as
   *(binary, function symbol or entry address)*; `ground_truth.csv` records both.
3. A binary-only prompt must say which function to analyze, without using the symbol name that
   states the answer. A file name such as `gate_xor.elf` must not be shown.
4. Symbol names, the table suffixes and the XOR comments all reveal answers.
