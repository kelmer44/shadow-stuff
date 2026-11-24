14ce:0aed: PUSH BP 
14ce:0aee: MOV BP,SP 
14ce:0af0: SUB SP,0xe 
14ce:0af3: PUSH SS 
14ce:0af4: LEA AX,[BP + -0x2] 
14ce:0af7: PUSH AX 
14ce:0af8: PUSH DS 
14ce:0af9: MOV AX,0x2b32 
14ce:0afc: PUSH AX 
14ce:0afd: MOV CX,0x2 
14ce:0b00: CALLF 0x1000:0550 
14ce:0b05: PUSH word ptr [0x5e04] 
14ce:0b09: PUSH word ptr [0x5e02] 
14ce:0b0d: XOR AX,AX 
14ce:0b0f: PUSH AX 
14ce:0b10: PUSH AX 
14ce:0b11: PUSH AX 
14ce:0b12: CALLF 0x2000:0c43 
14ce:0b17: ADD SP,0xa 
14ce:0b1a: MOV word ptr [BP + -0x6],0xa0 
14ce:0b1f: PUSH word ptr [0x5df8] 
14ce:0b23: PUSH word ptr [0x5df6] 
14ce:0b27: CALLF 0x2000:541e 
14ce:0b2c: ADD SP,0x4 
14ce:0b2f: MOV word ptr [BP + -0x4],AX 
14ce:0b32: MOV AX,0x140 
14ce:0b35: SUB AX,word ptr [BP + -0x4] 
14ce:0b38: MOV BX,0x2 
14ce:0b3b: CWD 
14ce:0b3c: IDIV BX 
14ce:0b3e: MOV word ptr [BP + -0x8],AX 
14ce:0b41: MOV AX,0x5d 
14ce:0b44: PUSH AX 
14ce:0b45: MOV AX,0xc1 
14ce:0b48: PUSH AX 
14ce:0b49: PUSH word ptr [0x5df8] 
14ce:0b4d: PUSH word ptr [0x5df6] 
14ce:0b51: PUSH word ptr [BP + -0x6] 
14ce:0b54: PUSH word ptr [BP + -0x8] 
14ce:0b57: CALLF 0x1000:445e 
14ce:0b5c: ADD SP,0xc 
14ce:0b5f: MOV word ptr [BP + -0x6],0xb4 
14ce:0b64: PUSH word ptr [0x5dfc] 
14ce:0b68: PUSH word ptr [0x5dfa] 
14ce:0b6c: CALLF 0x2000:541e 
14ce:0b71: ADD SP,0x4 
14ce:0b74: MOV word ptr [BP + -0x4],AX 
14ce:0b77: MOV AX,0x140 
14ce:0b7a: SUB AX,word ptr [BP + -0x4] 
14ce:0b7d: ADD AX,0xffec 
14ce:0b80: MOV BX,0x2 
14ce:0b83: CWD 
14ce:0b84: IDIV BX 
14ce:0b86: MOV word ptr [BP + -0x8],AX 
14ce:0b89: MOV AL,[0x5dfe] 
14ce:0b8c: ADD AL,0x41 
14ce:0b8e: MOV byte ptr [BP + -0x2],AL 
14ce:0b91: MOV AX,0x5d 
14ce:0b94: PUSH AX 
14ce:0b95: MOV AX,0xc1 
14ce:0b98: PUSH AX 
14ce:0b99: PUSH word ptr [0x5dfc] 
14ce:0b9d: PUSH word ptr [0x5dfa] 
14ce:0ba1: PUSH word ptr [BP + -0x6] 
14ce:0ba4: PUSH word ptr [BP + -0x8] 
14ce:0ba7: CALLF 0x1000:445e 
14ce:0bac: ADD SP,0xc 
14ce:0baf: MOV AX,0x5d 
14ce:0bb2: PUSH AX 
14ce:0bb3: MOV AX,0xc1 
14ce:0bb6: PUSH AX 
14ce:0bb7: PUSH SS 
14ce:0bb8: LEA AX,[BP + -0x2] 
14ce:0bbb: PUSH AX 
14ce:0bbc: PUSH word ptr [BP + -0x6] 
14ce:0bbf: MOV AX,word ptr [BP + -0x8] 
14ce:0bc2: ADD AX,word ptr [BP + -0x4] 
14ce:0bc5: ADD AX,0xa 
14ce:0bc8: PUSH AX 
14ce:0bc9: CALLF 0x1000:445e 
14ce:0bce: ADD SP,0xc 
14ce:0bd1: MOV AX,0x5d 
14ce:0bd4: PUSH AX 
14ce:0bd5: MOV AX,0xc1 
14ce:0bd8: PUSH AX 
14ce:0bd9: MOV AX,[0x5e00] 
14ce:0bdc: INC AX 
14ce:0bdd: PUSH AX 
14ce:0bde: CALLF 0x2000:3ce8 
14ce:0be3: INC SP 
14ce:0be4: INC SP 
14ce:0be5: PUSH DX 
14ce:0be6: PUSH AX 
14ce:0be7: PUSH word ptr [BP + -0x6] 
14ce:0bea: MOV AX,word ptr [BP + -0x8] 
14ce:0bed: ADD AX,word ptr [BP + -0x4] 
14ce:0bf0: ADD AX,0x14 
14ce:0bf3: PUSH AX 
14ce:0bf4: CALLF 0x1000:445e 
14ce:0bf9: ADD SP,0xc 
14ce:0bfc: MOV word ptr [BP + -0xe],0x0 
14ce:0c01: JMP 0x1000:5a1f 
14ce:0c04: MOV word ptr [BP + -0xc],0x0 
14ce:0c09: JMP 0x1000:5a13 
14ce:0c0c: MOV AX,word ptr [BP + -0xe] 
14ce:0c0f: MOV DX,0x30 
14ce:0c12: MUL DX 
14ce:0c14: ADD AX,0x80 
14ce:0c17: PUSH AX 
14ce:0c18: MOV AX,word ptr [BP + -0xe] 
14ce:0c1b: MOV DX,0x30 
14ce:0c1e: MUL DX 
14ce:0c20: ADD AX,0x58 
14ce:0c23: PUSH AX 
14ce:0c24: CALLF 0x2000:4960 
14ce:0c29: ADD SP,0x4 
14ce:0c2c: MOV AX,word ptr [BP + -0xc] 
14ce:0c2f: MOV DX,0x30 
14ce:0c32: MUL DX 
14ce:0c34: ADD AX,0x34 
14ce:0c37: PUSH AX 
14ce:0c38: MOV AX,word ptr [BP + -0xc] 
14ce:0c3b: MOV DX,0x30 
14ce:0c3e: MUL DX 
14ce:0c40: ADD AX,0xc 
14ce:0c43: PUSH AX 
14ce:0c44: CALLF 0x2000:4973 
14ce:0c49: ADD SP,0x4 
14ce:0c4c: MOV word ptr [BP + -0xa],0x1 
14ce:0c51: JMP 0x1000:59eb 
14ce:0c54: PUSH word ptr [0x5e04] 
14ce:0c58: PUSH word ptr [0x5e02] 
14ce:0c5c: MOV AX,word ptr [BP + -0xc] 
14ce:0c5f: MOV DX,0x3 
14ce:0c62: MUL DX 
14ce:0c64: ADD AX,word ptr [BP + -0xe] 
14ce:0c67: MOV DX,0x2c 
14ce:0c6a: MUL DX 
14ce:0c6c: MOV BX,AX 
14ce:0c6e: ADD BX,0x29a2 
14ce:0c72: MOV AX,DS 
14ce:0c74: MOV ES,AX 
14ce:0c76: MOV AX,word ptr [BP + -0xa] 
14ce:0c79: DEC AX 
14ce:0c7a: MOV DX,0x3 
14ce:0c7d: MUL DX 
14ce:0c7f: INC AX 
14ce:0c80: INC AX 
14ce:0c81: SHL AX,0x1 
14ce:0c83: ADD BX,AX 
14ce:0c85: MOV AX,word ptr ES:[BX] 
14ce:0c88: PUSH AX 
14ce:0c89: MOV AX,word ptr [BP + -0xc] 
14ce:0c8c: MOV DX,0x30 
14ce:0c8f: MUL DX 
14ce:0c91: POP DX 
14ce:0c92: ADD DX,AX 
14ce:0c94: ADD DX,0xc 
14ce:0c97: PUSH DX 
14ce:0c98: MOV AX,word ptr [BP + -0xc] 
14ce:0c9b: MOV DX,0x3 
14ce:0c9e: MUL DX 
14ce:0ca0: ADD AX,word ptr [BP + -0xe] 
14ce:0ca3: MOV DX,0x2c 
14ce:0ca6: MUL DX 
14ce:0ca8: MOV BX,AX 
14ce:0caa: ADD BX,0x29a2 
14ce:0cae: MOV AX,DS 
14ce:0cb0: MOV ES,AX 
14ce:0cb2: MOV AX,word ptr [BP + -0xa] 
14ce:0cb5: DEC AX 
14ce:0cb6: MOV DX,0x3 
14ce:0cb9: MUL DX 
14ce:0cbb: INC AX 
14ce:0cbc: SHL AX,0x1 
14ce:0cbe: ADD BX,AX 
14ce:0cc0: MOV AX,word ptr ES:[BX] 
14ce:0cc3: PUSH AX 
14ce:0cc4: MOV AX,word ptr [BP + -0xe] 
14ce:0cc7: MOV DX,0x30 
14ce:0cca: MUL DX 
14ce:0ccc: POP DX 
14ce:0ccd: ADD DX,AX 
14ce:0ccf: ADD DX,0x58 
14ce:0cd2: PUSH DX 
14ce:0cd3: MOV AX,word ptr [BP + -0xc] 
14ce:0cd6: MOV DX,0x3 
14ce:0cd9: MUL DX 
14ce:0cdb: ADD AX,word ptr [BP + -0xe] 
14ce:0cde: MOV DX,0x2c 
14ce:0ce1: MUL DX 
14ce:0ce3: MOV BX,AX 
14ce:0ce5: ADD BX,0x29a2 
14ce:0ce9: MOV AX,DS 
14ce:0ceb: MOV ES,AX 
14ce:0ced: MOV AX,word ptr [BP + -0xa] 
14ce:0cf0: DEC AX 
14ce:0cf1: MOV DX,0x3 
14ce:0cf4: MUL DX 
14ce:0cf6: ADD AX,0x3 
14ce:0cf9: SHL AX,0x1 
14ce:0cfb: ADD BX,AX 
14ce:0cfd: PUSH word ptr ES:[BX] 
14ce:0d00: CALLF 0x2000:0c43 
14ce:0d05: ADD SP,0xa 
14ce:0d08: INC word ptr [BP + -0xa] 
14ce:0d0b: MOV AX,word ptr [BP + -0xc] 
14ce:0d0e: MOV DX,0x3 
14ce:0d11: MUL DX 
14ce:0d13: ADD AX,word ptr [BP + -0xe] 
14ce:0d16: MOV DX,0x2c 
14ce:0d19: MUL DX 
14ce:0d1b: MOV BX,AX 
14ce:0d1d: ADD BX,0x29a2 
14ce:0d21: MOV AX,DS 
14ce:0d24: SHL byte ptr [0x78b],0x3b 
14ce:0d29: INC SI 
14ce:0d2a: IDIV byte ptr [SI + 0x3] 
14ce:0d2d: JMP 0x1000:5934 
14ce:0d33: CMP word ptr [BP + -0xc],0x3 
14ce:0d37: JGE 0x1000:5a1c 
14ce:0d39: JMP 0x1000:58ec 
14ce:0d3c: INC word ptr [BP + -0xe] 
14ce:0d3f: CMP word ptr [BP + -0xe],0x3 
14ce:0d43: JGE 0x1000:5a28 
14ce:0d45: JMP 0x1000:58e4 
14ce:0d48: MOV AX,0x13f 
14ce:0d4b: PUSH AX 
14ce:0d4c: XOR AX,AX 
14ce:0d4e: PUSH AX 
14ce:0d4f: CALLF 0x2000:4960 
14ce:0d54: ADD SP,0x4 
14ce:0d57: MOV AX,0xc7 
14ce:0d5a: PUSH AX 
14ce:0d5b: XOR AX,AX 
14ce:0d5d: PUSH AX 
14ce:0d5e: CALLF 0x2000:4973 
14ce:0d63: ADD SP,0x4 
14ce:0d66: MOV SP,BP 
14ce:0d68: POP BP 
14ce:0d69: RETF 
