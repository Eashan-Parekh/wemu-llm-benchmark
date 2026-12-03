You are analyzing one low-level program function. Sample ID: S11.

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
  "sample_id": "S11",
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

== F0  start 0x1000  length 675 bytes ==
0x1000: 55 48 89 e5 41 57 41 56 53 48 83 ec 68 48 89 4d a0 88 d0 88 45 ad 40 88 f0 88 45 ae 40 88 f8 88
0x1020: 45 af e8 d9 ef 8f 00 89 45 b4 31 c0 89 45 b0 8b 4d b0 48 63 c1 89 4c 85 b8 83 c1 01 31 c0 83 f9
0x1040: 0c 89 4d b0 89 45 9c 0f 85 e2 ff ff ff 8b 55 9c 89 55 94 8b 45 b4 89 45 98 b9 0c 00 00 00 29 d1
0x1060: 31 d2 f7 f1 8b 45 94 89 d6 8b 55 98 89 c1 01 f1 69 d2 0d 66 19 00 81 c2 5f f3 6e 3c 89 55 b4 48
0x1080: 63 d0 8b 74 95 b8 48 63 d1 8b 54 95 b8 48 63 c9 89 74 8d b8 48 63 c8 89 54 8d b8 83 c0 01 83 f8
0x10a0: 0b 89 45 9c 0f 85 a3 ff ff ff 44 8a 55 ae 44 8a 45 af 8a 4d ad 48 89 e0 48 05 c0 d5 ff ff 48 89
0x10c0: c4 8b 55 d8 48 83 c2 01 4c 69 da 40 03 00 00 48 89 c7 4c 01 df 8b 55 dc 48 83 c2 01 4c 69 ca 40
0x10e0: 03 00 00 48 89 c6 4c 01 ce 4c 89 cb 4c 29 db 80 e1 01 0f b6 c9 89 ca 48 89 d1 48 0f af cb 4c 01
0x1100: d9 4d 29 cb 49 0f af d3 4c 01 ca c6 04 08 00 48 89 c1 48 01 d1 0f ae 39 8b 4d c8 48 83 c1 01 48
0x1120: 69 d9 40 03 00 00 48 89 c2 48 01 da 8b 4d cc 48 83 c1 01 4c 69 d9 40 03 00 00 48 89 c1 4c 01 d9
0x1140: 4d 89 de 49 29 de 41 80 e0 01 45 0f b6 c0 45 89 c1 4d 89 c8 4d 0f af c6 49 01 d8 4c 29 db 4c 0f
0x1160: af cb 4d 01 d9 42 c6 04 00 00 49 89 c0 4d 01 c8 41 0f ae 38 44 8b 45 d0 49 83 c0 01 4d 69 f0 40
0x1180: 03 00 00 49 89 c0 4d 01 f0 44 8b 4d d4 49 83 c1 01 49 69 d9 40 03 00 00 49 89 c1 49 01 d9 49 89
0x11a0: df 4d 29 f7 41 80 e2 01 45 0f b6 d2 45 89 d3 4d 89 da 4d 0f af d7 4d 01 f2 49 29 de 4d 0f af de
0x11c0: 49 01 db 42 c6 04 10 00 49 89 c2 4d 01 da 41 0f ae 3a 44 8b 55 e0 49 83 c2 01 4d 69 d2 40 03 00
0x11e0: 00 4c 89 d3 48 81 eb 00 01 00 00 49 89 c3 4d 01 d3 4c 89 5d 88 49 89 c2 49 01 da 41 0f ae 3b 44
0x1200: 8b 5d e4 49 83 c3 01 4d 69 f3 40 03 00 00 4c 89 f3 48 81 eb 00 01 00 00 49 89 c3 4d 01 f3 4c 89
0x1220: 5d 80 48 01 d8 41 0f ae 3b 0f ae f0 48 83 ec 10 4c 89 14 24 48 89 44 24 08 e8 12 01 00 00 48 8b
0x1240: 7d 80 48 83 c4 10 0f ae f0 e8 c2 00 00 00 48 8b 7d 88 48 3d b5 00 00 00 0f 92 c0 88 45 93 e8 ad
0x1260: 00 00 00 8a 55 93 48 8b 4d a0 48 3d b5 00 00 00 0f 92 c0 30 d0 34 ff 0c 00 80 e2 01 80 ca 00 80
0x1280: ca 00 80 ca 00 80 ca 00 80 ca 00 80 ca 00 80 ca 00 88 11 24 01 0f b6 c0 48 8d 65 e8 5b 41 5e 41
0x12a0: 5f 5d c3

== F1  start 0x12c0  length 64 bytes ==
0x12c0: 48 c7 c1 99 3a 00 00 48 c7 c0 9b 06 00 00 48 c7 c2 b5 0d 00 00 66 f7 f1 66 f7 f1 66 f7 f1 66 f7
0x12e0: f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 66 f7 f1 48 01 14 24 c3 66 90

== F2  start 0x1310  length 40 bytes ==
0x1310: 0f 01 f9 48 c1 e2 20 48 89 d6 09 c6 8a 07 0f 01 f9 48 c1 e2 20 09 c2 48 29 f2 48 89 d7 48 89 7c
0x1330: 24 f8 48 8b 44 24 f8 c3

== F3  start 0x1350  length 622 bytes ==
0x1350: 41 57 41 56 53 4c 89 cb 4d 89 c3 49 89 c9 49 89 d0 4c 8b 7c 24 28 4c 8b 74 24 20 e8 50 ff ff ff
0x1370: 48 0f b6 3f 48 0f b6 36 4d 0f b6 00 4d 0f b6 09 4d 0f b6 1b 48 0f b6 1b 4d 8d 14 3f 47 8a 94 0a
0x1390: 00 01 00 00 4d 8d 14 37 45 8a 94 1a 00 01 00 00 4d 8d 14 3e 47 8a 94 02 00 01 00 00 4d 8d 14 36
0x13b0: 47 8a 94 1a 00 01 00 00
0x13b8: [byte 90 repeated 512 times]
0x15b8: 5b 41 5e 41 5f c3
```

### disassembly.txt

```
== F0  start 0x1000  length 675 bytes ==
0x1000: push rbp
0x1001: mov rbp, rsp
0x1004: push r15
0x1006: push r14
0x1008: push rbx
0x1009: sub rsp, 0x68
0x100d: mov qword ptr [rbp - 0x60], rcx
0x1011: mov al, dl
0x1013: mov byte ptr [rbp - 0x53], al
0x1016: mov al, sil
0x1019: mov byte ptr [rbp - 0x52], al
0x101c: mov al, dil
0x101f: mov byte ptr [rbp - 0x51], al
0x1022: call import:rand
0x1027: mov dword ptr [rbp - 0x4c], eax
0x102a: xor eax, eax
0x102c: mov dword ptr [rbp - 0x50], eax
0x102f: mov ecx, dword ptr [rbp - 0x50]
0x1032: movsxd rax, ecx
0x1035: mov dword ptr [rbp + rax*4 - 0x48], ecx
0x1039: add ecx, 1
0x103c: xor eax, eax
0x103e: cmp ecx, 0xc
0x1041: mov dword ptr [rbp - 0x50], ecx
0x1044: mov dword ptr [rbp - 0x64], eax
0x1047: jne 0x102f
0x104d: mov edx, dword ptr [rbp - 0x64]
0x1050: mov dword ptr [rbp - 0x6c], edx
0x1053: mov eax, dword ptr [rbp - 0x4c]
0x1056: mov dword ptr [rbp - 0x68], eax
0x1059: mov ecx, 0xc
0x105e: sub ecx, edx
0x1060: xor edx, edx
0x1062: div ecx
0x1064: mov eax, dword ptr [rbp - 0x6c]
0x1067: mov esi, edx
0x1069: mov edx, dword ptr [rbp - 0x68]
0x106c: mov ecx, eax
0x106e: add ecx, esi
0x1070: imul edx, edx, 0x19660d
0x1076: add edx, 0x3c6ef35f
0x107c: mov dword ptr [rbp - 0x4c], edx
0x107f: movsxd rdx, eax
0x1082: mov esi, dword ptr [rbp + rdx*4 - 0x48]
0x1086: movsxd rdx, ecx
0x1089: mov edx, dword ptr [rbp + rdx*4 - 0x48]
0x108d: movsxd rcx, ecx
0x1090: mov dword ptr [rbp + rcx*4 - 0x48], esi
0x1094: movsxd rcx, eax
0x1097: mov dword ptr [rbp + rcx*4 - 0x48], edx
0x109b: add eax, 1
0x109e: cmp eax, 0xb
0x10a1: mov dword ptr [rbp - 0x64], eax
0x10a4: jne 0x104d
0x10aa: mov r10b, byte ptr [rbp - 0x52]
0x10ae: mov r8b, byte ptr [rbp - 0x51]
0x10b2: mov cl, byte ptr [rbp - 0x53]
0x10b5: mov rax, rsp
0x10b8: add rax, -0x2a40
0x10be: mov rsp, rax
0x10c1: mov edx, dword ptr [rbp - 0x28]
0x10c4: add rdx, 1
0x10c8: imul r11, rdx, 0x340
0x10cf: mov rdi, rax
0x10d2: add rdi, r11
0x10d5: mov edx, dword ptr [rbp - 0x24]
0x10d8: add rdx, 1
0x10dc: imul r9, rdx, 0x340
0x10e3: mov rsi, rax
0x10e6: add rsi, r9
0x10e9: mov rbx, r9
0x10ec: sub rbx, r11
0x10ef: and cl, 1
0x10f2: movzx ecx, cl
0x10f5: mov edx, ecx
0x10f7: mov rcx, rdx
0x10fa: imul rcx, rbx
0x10fe: add rcx, r11
0x1101: sub r11, r9
0x1104: imul rdx, r11
0x1108: add rdx, r9
0x110b: mov byte ptr [rax + rcx], 0
0x110f: mov rcx, rax
0x1112: add rcx, rdx
0x1115: clflush byte ptr [rcx]
0x1118: mov ecx, dword ptr [rbp - 0x38]
0x111b: add rcx, 1
0x111f: imul rbx, rcx, 0x340
0x1126: mov rdx, rax
0x1129: add rdx, rbx
0x112c: mov ecx, dword ptr [rbp - 0x34]
0x112f: add rcx, 1
0x1133: imul r11, rcx, 0x340
0x113a: mov rcx, rax
0x113d: add rcx, r11
0x1140: mov r14, r11
0x1143: sub r14, rbx
0x1146: and r8b, 1
0x114a: movzx r8d, r8b
0x114e: mov r9d, r8d
0x1151: mov r8, r9
0x1154: imul r8, r14
0x1158: add r8, rbx
0x115b: sub rbx, r11
0x115e: imul r9, rbx
0x1162: add r9, r11
0x1165: mov byte ptr [rax + r8], 0
0x116a: mov r8, rax
0x116d: add r8, r9
0x1170: clflush byte ptr [r8]
0x1174: mov r8d, dword ptr [rbp - 0x30]
0x1178: add r8, 1
0x117c: imul r14, r8, 0x340
0x1183: mov r8, rax
0x1186: add r8, r14
0x1189: mov r9d, dword ptr [rbp - 0x2c]
0x118d: add r9, 1
0x1191: imul rbx, r9, 0x340
0x1198: mov r9, rax
0x119b: add r9, rbx
0x119e: mov r15, rbx
0x11a1: sub r15, r14
0x11a4: and r10b, 1
0x11a8: movzx r10d, r10b
0x11ac: mov r11d, r10d
0x11af: mov r10, r11
0x11b2: imul r10, r15
0x11b6: add r10, r14
0x11b9: sub r14, rbx
0x11bc: imul r11, r14
0x11c0: add r11, rbx
0x11c3: mov byte ptr [rax + r10], 0
0x11c8: mov r10, rax
0x11cb: add r10, r11
0x11ce: clflush byte ptr [r10]
0x11d2: mov r10d, dword ptr [rbp - 0x20]
0x11d6: add r10, 1
0x11da: imul r10, r10, 0x340
0x11e1: mov rbx, r10
0x11e4: sub rbx, 0x100
0x11eb: mov r11, rax
0x11ee: add r11, r10
0x11f1: mov qword ptr [rbp - 0x78], r11
0x11f5: mov r10, rax
0x11f8: add r10, rbx
0x11fb: clflush byte ptr [r11]
0x11ff: mov r11d, dword ptr [rbp - 0x1c]
0x1203: add r11, 1
0x1207: imul r14, r11, 0x340
0x120e: mov rbx, r14
0x1211: sub rbx, 0x100
0x1218: mov r11, rax
0x121b: add r11, r14
0x121e: mov qword ptr [rbp - 0x80], r11
0x1222: add rax, rbx
0x1225: clflush byte ptr [r11]
0x1229: mfence
0x122c: sub rsp, 0x10
0x1230: mov qword ptr [rsp], r10
0x1234: mov qword ptr [rsp + 8], rax
0x1239: call F3
0x123e: mov rdi, qword ptr [rbp - 0x80]
0x1242: add rsp, 0x10
0x1246: mfence
0x1249: call F2
0x124e: mov rdi, qword ptr [rbp - 0x78]
0x1252: cmp rax, 0xb5
0x1258: setb al
0x125b: mov byte ptr [rbp - 0x6d], al
0x125e: call F2
0x1263: mov dl, byte ptr [rbp - 0x6d]
0x1266: mov rcx, qword ptr [rbp - 0x60]
0x126a: cmp rax, 0xb5
0x1270: setb al
0x1273: xor al, dl
0x1275: xor al, 0xff
0x1277: or al, 0
0x1279: and dl, 1
0x127c: or dl, 0
0x127f: or dl, 0
0x1282: or dl, 0
0x1285: or dl, 0
0x1288: or dl, 0
0x128b: or dl, 0
0x128e: or dl, 0
0x1291: mov byte ptr [rcx], dl
0x1293: and al, 1
0x1295: movzx eax, al
0x1298: lea rsp, [rbp - 0x18]
0x129c: pop rbx
0x129d: pop r14
0x129f: pop r15
0x12a1: pop rbp
0x12a2: ret

== F1  start 0x12c0  length 64 bytes ==
0x12c0: mov rcx, 0x3a99
0x12c7: mov rax, 0x69b
0x12ce: mov rdx, 0xdb5
0x12d5: div cx
0x12d8: div cx
0x12db: div cx
0x12de: div cx
0x12e1: div cx
0x12e4: div cx
0x12e7: div cx
0x12ea: div cx
0x12ed: div cx
0x12f0: div cx
0x12f3: div cx
0x12f6: div cx
0x12f9: add qword ptr [rsp], rdx
0x12fd: ret
0x12fe: nop

== F2  start 0x1310  length 40 bytes ==
0x1310: rdtscp
0x1313: shl rdx, 0x20
0x1317: mov rsi, rdx
0x131a: or esi, eax
0x131c: mov al, byte ptr [rdi]
0x131e: rdtscp
0x1321: shl rdx, 0x20
0x1325: or edx, eax
0x1327: sub rdx, rsi
0x132a: mov rdi, rdx
0x132d: mov qword ptr [rsp - 8], rdi
0x1332: mov rax, qword ptr [rsp - 8]
0x1337: ret

== F3  start 0x1350  length 622 bytes ==
0x1350: push r15
0x1352: push r14
0x1354: push rbx
0x1355: mov rbx, r9
0x1358: mov r11, r8
0x135b: mov r9, rcx
0x135e: mov r8, rdx
0x1361: mov r15, qword ptr [rsp + 0x28]
0x1366: mov r14, qword ptr [rsp + 0x20]
0x136b: call F1
0x1370: movzx rdi, byte ptr [rdi]
0x1374: movzx rsi, byte ptr [rsi]
0x1378: movzx r8, byte ptr [r8]
0x137c: movzx r9, byte ptr [r9]
0x1380: movzx r11, byte ptr [r11]
0x1384: movzx rbx, byte ptr [rbx]
0x1388: lea r10, [r15 + rdi]
0x138c: mov r10b, byte ptr [r10 + r9 + 0x100]
0x1394: lea r10, [r15 + rsi]
0x1398: mov r10b, byte ptr [r10 + rbx + 0x100]
0x13a0: lea r10, [r14 + rdi]
0x13a4: mov r10b, byte ptr [r10 + r8 + 0x100]
0x13ac: lea r10, [r14 + rsi]
0x13b0: mov r10b, byte ptr [r10 + r11 + 0x100]
0x13b8: nop   [repeated 512 times]
0x15b8: pop rbx
0x15b9: pop r14
0x15bb: pop r15
0x15bd: ret
```

