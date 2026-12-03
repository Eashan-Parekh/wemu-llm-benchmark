# Artifact context

Confidential: never give this packet to a model under test.

Each artifact is one function in an x86-64 program that computes through processor side effects (a
*microarchitectural weird machine*, here from the Flexo work). The behavior facts concern **what the function
computes**, not how the processor carries it out. All were checked only in an emulator (WeMu).

Descriptions follow the order of the source code. They are background, **not a suggested grouping**.
Excerpts are verbatim lines with comments and blank lines left out.

## FLEXO-AND, FLEXO-XOR, FLEXO-MUX

Three functions of single-bit values. AND and XOR take two inputs; MUX takes three. Each writes one output bit.
The three artifacts are separate functions inside one program, stored as byte-identical files. The repository
has no source for them; the evidence is the test code.

`src/unit_tests.py`

```
  81  def test_flexo_and() -> bool:
  82      verifier = lambda a, b: a and b
  83      return run_gate_test('FLEXO-AND', emulate_flexo_and, verifier, 2)
  97  def test_flexo_xor() -> bool:
  98      verifier = lambda a, b: a ^ b
  99      return run_gate_test('FLEXO-XOR', emulate_flexo_xor, verifier, 2)
 109  def test_flexo_mux() -> bool:
 110      verifier = lambda a, b, sel: a if sel == 0 else b
 111      return run_gate_test('FLEXO-MUX', emulate_flexo_mux, verifier, 3)
```

## FLEXO-SHA1-ROUND

A step of the SHA-1 hash. Inputs: a state of five 32-bit words and one 32-bit message word. Output: a new
five-word state. The source reads the five words, evaluates a bitwise function of three of them, forms a sum,
and writes five words. The function is instantiated with round type 1.

`src/gates/flexo/sha1/source/sha1.h`

```
   1  #define ROL(x, n) (((x) << (n)) | ((x) >> (32 - (n))))
   6  #define F1 (b & c) | ((~b) & d)
  10  #define C1 0x5A827999
  15  #define SHA1_ROUND(inputs, w, outputs, r) \
  16      unsigned a = inputs[0]; \
  17      unsigned b = inputs[1]; \
  18      unsigned c = inputs[2]; \
  19      unsigned d = inputs[3]; \
  20      unsigned e = inputs[4]; \
  21      unsigned f = F##r; \
  22      unsigned temp = ROL(a, 5) + f + e + w + C##r; \
  23      outputs[0] = temp; \
  24      outputs[1] = a; \
  25      outputs[2] = ROL(b, 30); \
  26      outputs[3] = c; \
  27      outputs[4] = d; \
  28      error_output[0] = f; \
  29      return f & 1;
```

`src/gates/flexo/sha1/source/sha1_round.c`

```
  12  bool __weird__sha1_round(
  13      unsigned* input, unsigned w, unsigned* output, unsigned* error_output
  14  ) { SHA1_ROUND(input, w, output, 1); }
```

`src/tests/ref/sha1_round/sha1_round.c`

```
   3  #define ROL(x, n) (((x) << (n)) | ((x) >> (32 - (n))))
   4  #define C1 0x5A827999
   5  #define C2 0x6ED9EBA1
   6  #define C3 0x8F1BBCDC
   7  #define C4 0xCA62C1D6
   9  void ref_sha1_round_c(unsigned* inputs, unsigned w, unsigned* outputs, unsigned round) {
  10      unsigned a = inputs[0];
  11      unsigned b = inputs[1];
  12      unsigned c = inputs[2];
  13      unsigned d = inputs[3];
  14      unsigned e = inputs[4];
  15      const unsigned constants[4] = {C1, C2, C3, C4};
  17      unsigned f;
  18      switch(round) {
  19          case 0:
  20              f = (b & c) | ((~b) & d);
  21              break;
  22          case 1:
  23              f = b ^ c ^ d;
  24              break;
  25          case 2:
  26              f = (b & c) | (b & d) | (c & d);
  27              break;
  28          case 3:
  29          default:
  30              f = b ^ c ^ d;
  31              break;
  32      }
  33      unsigned temp = ROL(a, 5) + f + e + w + constants[round];
  35      outputs[0] = temp;
  36      outputs[1] = a;
  37      outputs[2] = ROL(b, 30);
  38      outputs[3] = c;
  39      outputs[4] = d;
  40  }
```

## FLEXO-AES-ROUND

A step of the AES block cipher. Inputs: a 16-byte state and a second 16-byte operand named `key`. Output: 16
bytes. The source replaces bytes through a substitution function while selecting them in a fixed index order,
then combines them four at a time with arithmetic in a finite field and with the `key` bytes. The substitution
is written as a logic circuit (`aes.h` lines 50-176, not reproduced); the reference uses a lookup table.

`src/gates/flexo/aes/source/aes_round.c`

```
  11  inline __attribute__((always_inline)) byte sbox(byte input)
  12  {
  13      SBOX_IMPL(input);
  14      return out;
  15  }
  17  bool __weird__aes_round(byte* input, byte* key, byte* output, byte* error_output) {
  19      error_output[0] = input[0];
  21      Sbox_ShiftRows(input, sbox);
  22      MixColumns_RoundKey(key, output);
  23  }
```

`src/gates/flexo/aes/source/aes.h`

```
  18  #define GFTime(x) (((x) << 1) ^ ((((x) >> 7) & 1) * 0x1b))
 198  #define Sbox_ShiftRows(input, sbox) \
 200      byte shifted_0 = sbox(input[0]); \
 201      byte shifted_1 = sbox(input[5]); \
 202      byte shifted_2 = sbox(input[10]); \
 203      byte shifted_3 = sbox(input[15]); \
 204      byte shifted_4 = sbox(input[4]); \
 205      byte shifted_5 = sbox(input[9]); \
 206      byte shifted_6 = sbox(input[14]); \
 207      byte shifted_7 = sbox(input[3]); \
 208      byte shifted_8 = sbox(input[8]); \
 209      byte shifted_9 = sbox(input[13]); \
 210      byte shifted_A = sbox(input[2]); \
 211      byte shifted_B = sbox(input[7]); \
 212      byte shifted_C = sbox(input[12]); \
 213      byte shifted_D = sbox(input[1]); \
 214      byte shifted_E = sbox(input[6]); \
 215      byte shifted_F = sbox(input[11]);
 218  #define MixColumns_RoundKey(key, output) \
 220      byte t_0 = shifted_0 ^ shifted_1 ^ shifted_2 ^ shifted_3; \
 221      output[0] = t_0 ^ GFTime(shifted_0 ^ shifted_1) ^ shifted_0 ^ key[0]; \
 222      output[1] = t_0 ^ GFTime(shifted_1 ^ shifted_2) ^ shifted_1 ^ key[1]; \
 223      output[2] = t_0 ^ GFTime(shifted_2 ^ shifted_3) ^ shifted_2 ^ key[2]; \
 224      output[3] = t_0 ^ GFTime(shifted_3 ^ shifted_0) ^ shifted_3 ^ key[3]; \
 225      byte t_1 = shifted_4 ^ shifted_5 ^ shifted_6 ^ shifted_7; \
 226      output[4] = t_1 ^ GFTime(shifted_4 ^ shifted_5) ^ shifted_4 ^ key[4]; \
 227      output[5] = t_1 ^ GFTime(shifted_5 ^ shifted_6) ^ shifted_5 ^ key[5]; \
 228      output[6] = t_1 ^ GFTime(shifted_6 ^ shifted_7) ^ shifted_6 ^ key[6]; \
 229      output[7] = t_1 ^ GFTime(shifted_7 ^ shifted_4) ^ shifted_7 ^ key[7]; \
 230      byte t_2 = shifted_8 ^ shifted_9 ^ shifted_A ^ shifted_B; \
 231      output[8] = t_2 ^ GFTime(shifted_8 ^ shifted_9) ^ shifted_8 ^ key[8]; \
 232      output[9] = t_2 ^ GFTime(shifted_9 ^ shifted_A) ^ shifted_9 ^ key[9]; \
 233      output[10] = t_2 ^ GFTime(shifted_A ^ shifted_B) ^ shifted_A ^ key[10]; \
 234      output[11] = t_2 ^ GFTime(shifted_B ^ shifted_8) ^ shifted_B ^ key[11]; \
 235      byte t_3 = shifted_C ^ shifted_D ^ shifted_E ^ shifted_F; \
 236      output[12] = t_3 ^ GFTime(shifted_C ^ shifted_D) ^ shifted_C ^ key[12]; \
 237      output[13] = t_3 ^ GFTime(shifted_D ^ shifted_E) ^ shifted_D ^ key[13]; \
 238      output[14] = t_3 ^ GFTime(shifted_E ^ shifted_F) ^ shifted_E ^ key[14]; \
 239      output[15] = t_3 ^ GFTime(shifted_F ^ shifted_C) ^ shifted_F ^ key[15]; \
 240      return output[0];
```

`src/tests/ref/aes_round/aes_round.c`

```
  28  void ref_aes_round_c(byte* input, const byte* key, byte* output) {
  30      byte shifted[16] = {
  31          sbox_table[input[0]], sbox_table[input[5]], sbox_table[input[10]], sbox_table[input[15]],
  32          sbox_table[input[4]], sbox_table[input[9]], sbox_table[input[14]], sbox_table[input[3]],
  33          sbox_table[input[8]], sbox_table[input[13]], sbox_table[input[2]], sbox_table[input[7]],
  34          sbox_table[input[12]], sbox_table[input[1]], sbox_table[input[6]], sbox_table[input[11]],
  35      };
  38      for (int i = 0; i < 4; ++i) {
  39          byte t = shifted[i * 4 + 0] ^ shifted[i * 4 + 1] ^ shifted[i * 4 + 2] ^ shifted[i * 4 + 3];
  40          output[i * 4 + 0] = t ^ GFTime(shifted[i * 4 + 0] ^ shifted[i * 4 + 1]) ^ shifted[i * 4 + 0] ^ key[i * 4 + 0];
  41          output[i * 4 + 1] = t ^ GFTime(shifted[i * 4 + 1] ^ shifted[i * 4 + 2]) ^ shifted[i * 4 + 1] ^ key[i * 4 + 1];
  42          output[i * 4 + 2] = t ^ GFTime(shifted[i * 4 + 2] ^ shifted[i * 4 + 3]) ^ shifted[i * 4 + 2] ^ key[i * 4 + 2];
  43          output[i * 4 + 3] = t ^ GFTime(shifted[i * 4 + 3] ^ shifted[i * 4 + 0]) ^ shifted[i * 4 + 3] ^ key[i * 4 + 3];
  44      }
  45  }
```

## FLEXO-SIMON32

Encryption of one block with Simon32/64, a small block cipher. Inputs: a 4-byte block and an 8-byte key.
Output: 4 bytes. The source loads two 16-bit values from the block and four from the key, applies a round macro
repeatedly, computing a further key word before each later round, and stores the two values.

`src/gates/flexo/simon/source/simon32.c`

```
  11  #ifndef ROUNDS
  12      #define ROUNDS 32
  13  #endif
  14  #define ROR(x, r) ((x >> r) | (x << (16 - r)))
  15  #define ROL(x, r) ((x << r) | (x >> (16 - r)))
  16  #define SIMON_ROUND(x, y, k) \
  17      tmp = (ROL(x, 1) & ROL(x, 8)) ^ y ^ ROL(x, 2); \
  18      y = x; \
  19      x = tmp ^ k;
  20  #define NEXT_KEY(k0, k1, k2, k3, z0, i) \
  21      tmp2 = k3; \
  22      tmp = ROR(k3, 3) ^ k1; \
  23      tmp ^= ROR(tmp, 1); \
  24      k3 = ~k0 ^ tmp ^ 3 ^ ((z0 >> (i - 4)) & 1); \
  25      k0 = k1; \
  26      k1 = k2; \
  27      k2 = tmp2;
  67  bool __weird__simon_encrypt(byte* input, byte* key, byte* output, byte* error_output) {
  68      uint16_t x = input[1] | (input[0] << 8);
  69      uint16_t y = input[3] | (input[2] << 8);
  70      uint16_t k0, k1, k2, k3, k4;
  71      uint32_t z0 = 0b10110011100001101010010001011111;
  72      uint16_t tmp, tmp2;
  74      k0 = key[7] | (key[6] << 8);
  75      k1 = key[5] | (key[4] << 8);
  76      k2 = key[3] | (key[2] << 8);
  77      k3 = key[1] | (key[0] << 8);
  79      SIMON_ROUND(x, y, k0);
  80      SIMON_ROUND(x, y, k1);
  81      SIMON_ROUND(x, y, k2);
  82      SIMON_ROUND(x, y, k3);
  84      #pragma unroll
  85      for (unsigned i = 4; i < ROUNDS; ++i) {
  86          NEXT_KEY(k0, k1, k2, k3, z0, i);
  87          SIMON_ROUND(x, y, k3);
  88      }
  90      output[0] = x >> 8;
  91      output[1] = x;
  92      output[2] = y >> 8;
  93      output[3] = y;
```

`src/tests/ref/simon32/simon32.c`

```
   3  #ifndef ROUNDS
   4      #define ROUNDS 32
   5  #endif
   7  #define ROR(x, r) ((x >> r) | (x << (16 - r)))
   8  #define ROL(x, r) ((x << r) | (x >> (16 - r)))
   9  #define SIMON_ROUND(x, y, k) \
  10      tmp = (ROL(x, 1) & ROL(x, 8)) ^ y ^ ROL(x, 2); \
  11      y = x; \
  12      x = tmp ^ k;
  16  void ref_simon_encrypt_c(byte* input, byte* key, byte* output) {
  17      uint16_t x = input[1] | (input[0] << 8);
  18      uint16_t y = input[3] | (input[2] << 8);
  19      uint16_t keys[ROUNDS];
  20      uint16_t tmp;
  22      for (int i = 0; i < 4; ++i) {
  23          keys[3 - i] = key[i * 2 + 1] | (key[i * 2] << 8);
  24      }
  25      uint32_t z0 = 0b10110011100001101010010001011111;
  26      for (int i = 4; i < ROUNDS; ++i) {
  27          tmp = ROR(keys[i - 1], 3);
  28          tmp ^= keys[i - 3];
  29          tmp ^= ROR(tmp, 1);
  30          keys[i] = ~keys[i - 4] ^ tmp ^ 3 ^ ((z0 >> (i - 4)) & 1);
  31      }
  32      for (int i = 0; i < ROUNDS; ++i) {
  33          SIMON_ROUND(x, y, keys[i]);
  34      }
  35      output[0] = x >> 8;
  36      output[1] = x;
  37      output[2] = y >> 8;
  38      output[3] = y;
  39  }
```

## FLEXO-ALU

A small arithmetic-logic unit. Inputs: two 4-bit values `x`, `y` and a 6-bit `control`. Output: 6 bits. The
source derives six one-bit signals from `control`, transforms each operand according to some of them, computes
a value, optionally transforms it, and sets two further output bits from it. The weird function in `ALU.cpp` is
a stub; the Verilog file below is the description of its logic.

`src/gates/flexo/alu/source/ALU.v`

```
   1  module ALU (
   2      input [3:0] x,
   3      input [3:0] y,
   4      input [5:0] control,
   5      output [5:0] out,
   6  );
   7    wire zx;
   8    wire nx;
   9    wire zy;
  10    wire ny;
  11    wire f;
  12    wire no;
  13    wire [3:0] zxOut;
  14    wire [3:0] notX;
  15    wire [3:0] nxOut;
  16    wire [3:0] zyOut;
  17    wire [3:0] notY;
  18    wire [3:0] nyOut;
  19    wire [3:0] andOut;
  20    wire [3:0] addOut;
  21    wire [3:0] fOut;
  22    wire [3:0] noOut;
  23    wire [3:0] result;
  24    wire zrOut;
  26    assign zx = control[0];
  27    assign nx = control[1];
  28    assign zy = control[2];
  29    assign ny = control[3];
  30    assign f  = control[4];
  31    assign no = control[5];
  36    assign zxOut = zx ? 4'b0 : x;
  41    assign notX = ~zxOut;
  42    assign nxOut = nx ? notX : zxOut;
  46    assign zyOut = zy ? 4'b0 : y;
  50    assign notY = ~zyOut;
  51    assign nyOut = ny ? notY : zyOut;
  55    assign andOut = nxOut & nyOut;
  58    assign addOut = nxOut + nyOut;
  61    assign fOut = f ? addOut : andOut;
  66    assign result = no ? ~fOut : fOut;
  70    assign out[3:0] = result;
  75    assign zrOut = |result;
  76    assign out[4] = ~zrOut;
  81    assign out[5] = result[3];
  82  endmodule
```

`src/tests/ref/alu/alu.c`

```
   5  void ref_alu_c(byte* x, byte* y, byte* control, byte* out) {
   6      uint8_t x_int = x[0];
   7      uint8_t y_int = y[0];
   8      uint8_t out_int = 0;
  11      if (control[0] & 1) { x_int = 0; }
  13      if (control[0] & 2) { x_int = ~x_int; }
  15      if (control[0] & 4) { y_int = 0; }
  17      if (control[0] & 8) { y_int = ~y_int; }
  19      if (control[0] & 0x10) { out_int = x_int + y_int; }
  20      else { out_int = x_int & y_int; }
  22      if (control[0] & 0x20) { out_int = ~out_int; }
  24      out_int &= 0xF;
  26      out[0] = out_int;
  29      if (out_int == 0) { out[0] |= 0x10; }
  31      if (out[0] & 8) { out[0] |= 0x20; }
  32  }
```

Test coverage of this artifact is limited: most vectors use `x=5`, `y=3`.
