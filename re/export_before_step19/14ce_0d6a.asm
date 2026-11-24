14ce:0d6a: PUSH BP 
14ce:0d6b: MOV BP,SP 
14ce:0d6d: SUB SP,0x1c 
14ce:0d70: MOV word ptr [BP + -0x4],0x38 
14ce:0d75: MOV word ptr [BP + -0x2],0x1 
14ce:0d7a: XOR DX,DX 
14ce:0d7c: MOV AX,0x32 
14ce:0d7f: PUSH DX 
14ce:0d80: PUSH AX 
14ce:0d81: CALLF 0x2000:38fa 
14ce:0d86: ADD SP,0x4 
14ce:0d89: MOV word ptr [0x5df8],DX 
14ce:0d8d: MOV [0x5df6],AX 
14ce:0d90: XOR DX,DX 
14ce:0d92: MOV AX,0x32 
14ce:0d95: PUSH DX 
14ce:0d96: PUSH AX 
14ce:0d97: CALLF 0x2000:38fa 
14ce:0d9c: ADD SP,0x4 
14ce:0d9f: MOV word ptr [0x5dfc],DX 
14ce:0da3: MOV [0x5dfa],AX 
14ce:0da6: PUSH DX 
14ce:0da7: PUSH AX 
14ce:0da8: MOV AX,0x27 
14ce:0dab: PUSH AX 
14ce:0dac: MOV AX,0x2 
14ce:0daf: PUSH AX 
14ce:0db0: CALLF 0x1000:7387 
14ce:0db5: ADD SP,0x8 
14ce:0db8: MOV AX,0x13 
14ce:0dbb: PUSH AX 
14ce:0dbc: PUSH DS 
14ce:0dbd: MOV AX,0x2b3c 
14ce:0dc0: PUSH AX 
14ce:0dc1: CALLF 0x1000:ecda 
14ce:0dc6: ADD SP,0x6 
14ce:0dc9: MOV word ptr [0x5e04],DX 
14ce:0dcd: MOV [0x5e02],AX 
14ce:0dd0: PUSH CS 
14ce:0dd1: CALL 0x1000:5797 
14ce:0dd4: INC word ptr [0x5dfa] 
14ce:0dd8: XOR AX,AX 
14ce:0dda: MOV word ptr [BP + -0x18],AX 
14ce:0ddd: MOV word ptr [BP + -0x1a],AX 
14ce:0de0: JMP 0x1000:5d4a 
14ce:0de3: PUSH word ptr [0x5df8] 
14ce:0de7: PUSH word ptr [0x5df6] 
14ce:0deb: MOV AX,word ptr [BP + -0x1a] 
14ce:0dee: ADD AX,0x25 
14ce:0df1: PUSH AX 
14ce:0df2: MOV AX,0x2 
14ce:0df5: PUSH AX 
14ce:0df6: CALLF 0x1000:7387 
14ce:0dfb: ADD SP,0x8 
14ce:0dfe: INC word ptr [0x5df6] 
14ce:0e02: MOV AX,0xb 
14ce:0e05: PUSH AX 
14ce:0e06: CALLF 0x1000:7052 
14ce:0e0b: INC SP 
14ce:0e0c: INC SP 
14ce:0e0d: MOV [0x5dfe],AX 
14ce:0e10: MOV AX,0x10 
14ce:0e13: PUSH AX 
14ce:0e14: CALLF 0x1000:7052 
14ce:0e19: INC SP 
14ce:0e1a: INC SP 
14ce:0e1b: MOV [0x5e00],AX 
14ce:0e1e: MOV AX,0x3 
14ce:0e21: PUSH AX 
14ce:0e22: CALLF 0x1000:7052 
14ce:0e27: INC SP 
14ce:0e28: INC SP 
14ce:0e29: MOV word ptr [BP + -0x16],AX 
14ce:0e2c: MOV AX,0x3 
14ce:0e2f: PUSH AX 
14ce:0e30: CALLF 0x1000:7052 
14ce:0e35: INC SP 
14ce:0e36: INC SP 
14ce:0e37: MOV word ptr [BP + -0x14],AX 
14ce:0e3a: MOV word ptr [BP + -0xa],0x0 
14ce:0e3f: JMP 0x1000:5c2f 
14ce:0e42: MOV word ptr [BP + -0x8],0x0 
14ce:0e47: JMP 0x1000:5c23 
14ce:0e4a: MOV AX,0xb 
14ce:0e4d: PUSH AX 
14ce:0e4e: CALLF 0x1000:7052 
14ce:0e53: INC SP 
14ce:0e54: INC SP 
14ce:0e55: MOV word ptr [BP + -0xe],AX 
14ce:0e58: MOV AX,0x10 
14ce:0e5b: PUSH AX 
14ce:0e5c: CALLF 0x1000:7052 
14ce:0e61: INC SP 
14ce:0e62: INC SP 
14ce:0e63: MOV word ptr [BP + -0xc],AX 
14ce:0e66: MOV AX,word ptr [BP + -0xa] 
14ce:0e69: CMP AX,word ptr [BP + -0x16] 
14ce:0e6c: JNZ 0x1000:5bb2 
14ce:0e6e: MOV AX,word ptr [BP + -0x8] 
14ce:0e71: CMP AX,word ptr [BP + -0x14] 
14ce:0e74: JNZ 0x1000:5bb2 
14ce:0e76: MOV word ptr [BP + -0x6],0x0 
14ce:0e7b: JMP 0x1000:5baa 
14ce:0e7d: MOV AX,[0x5e00] 
14ce:0e80: MUL word ptr [0xb5e] 
14ce:0e84: ADD AX,word ptr [0x5dfe] 
14ce:0e88: MOV DX,0x2c 
14ce:0e8b: MUL DX 
14ce:0e8d: MOV BX,AX 
14ce:0e8f: ADD BX,0xb62 
14ce:0e93: MOV AX,DS 
14ce:0e95: MOV ES,AX 
14ce:0e97: MOV AX,word ptr [BP + -0x6] 
14ce:0e9a: SHL AX,0x1 
14ce:0e9c: ADD BX,AX 
14ce:0e9e: MOV AX,word ptr ES:[BX] 
14ce:0ea1: PUSH AX 
14ce:0ea2: MOV AX,word ptr [BP + -0x8] 
14ce:0ea5: MOV DX,0x3 
14ce:0ea8: MUL DX 
14ce:0eaa: ADD AX,word ptr [BP + -0xa] 
14ce:0ead: MOV DX,0x2c 
14ce:0eb0: MUL DX 
14ce:0eb2: MOV BX,AX 
14ce:0eb4: ADD BX,0x29a2 
14ce:0eb8: MOV AX,DS 
14ce:0eba: MOV ES,AX 
14ce:0ebc: MOV AX,word ptr [BP + -0x6] 
14ce:0ebf: SHL AX,0x1 
14ce:0ec1: ADD BX,AX 
14ce:0ec3: POP AX 
14ce:0ec4: MOV word ptr ES:[BX],AX 
14ce:0ec7: INC word ptr [BP + -0x6] 
14ce:0eca: CMP word ptr [BP + -0x6],0x16 
14ce:0ece: JL 0x1000:5b5d 
14ce:0ed0: JMP 0x1000:5c0b 
14ce:0ed2: MOV word ptr [BP + -0x6],0x0 
14ce:0ed7: JMP 0x1000:5c05 
14ce:0ed9: MOV AX,word ptr [BP + -0xc] 
14ce:0edc: MUL word ptr [0xb5e] 
14ce:0ee0: ADD AX,word ptr [BP + -0xe] 
14ce:0ee3: MOV DX,0x2c 
14ce:0ee6: MUL DX 
14ce:0ee8: MOV BX,AX 
14ce:0eea: ADD BX,0xb62 
14ce:0eee: MOV AX,DS 
14ce:0ef0: MOV ES,AX 
14ce:0ef2: MOV AX,word ptr [BP + -0x6] 
14ce:0ef5: SHL AX,0x1 
14ce:0ef7: ADD BX,AX 
14ce:0ef9: MOV AX,word ptr ES:[BX] 
14ce:0efc: PUSH AX 
14ce:0efd: MOV AX,word ptr [BP + -0x8] 
14ce:0f00: MOV DX,0x3 
14ce:0f03: MUL DX 
14ce:0f05: ADD AX,word ptr [BP + -0xa] 
14ce:0f08: MOV DX,0x2c 
14ce:0f0b: MUL DX 
14ce:0f0d: MOV BX,AX 
14ce:0f0f: ADD BX,0x29a2 
14ce:0f13: MOV AX,DS 
14ce:0f15: MOV ES,AX 
14ce:0f17: MOV AX,word ptr [BP + -0x6] 
14ce:0f1a: SHL AX,0x1 
14ce:0f1c: ADD BX,AX 
14ce:0f1e: POP AX 
14ce:0f1f: MOV word ptr ES:[BX],AX 
14ce:0f22: INC word ptr [BP + -0x6] 
14ce:0f25: CMP word ptr [BP + -0x6],0x16 
14ce:0f29: JL 0x1000:5bb9 
14ce:0f2b: MOV AX,word ptr [BP + -0xe] 
14ce:0f2e: CMP AX,word ptr [0x5dfe] 
14ce:0f32: JNZ 0x1000:5c20 
14ce:0f34: MOV AX,word ptr [BP + -0xc] 
14ce:0f37: CMP AX,word ptr [0x5e00] 
14ce:0f3b: JNZ 0x1000:5c20 
14ce:0f3d: JMP 0x1000:5b2a 
14ce:0f40: INC word ptr [BP + -0x8] 
14ce:0f43: CMP word ptr [BP + -0x8],0x3 
14ce:0f47: JGE 0x1000:5c2c 
14ce:0f49: JMP 0x1000:5b2a 
14ce:0f4c: INC word ptr [BP + -0xa] 
14ce:0f4f: CMP word ptr [BP + -0xa],0x3 
14ce:0f53: JGE 0x1000:5c38 
14ce:0f55: JMP 0x1000:5b22 
14ce:0f58: PUSH word ptr [BP + -0x1a] 
14ce:0f5b: PUSH CS 
14ce:0f5c: CALL 0x1000:57cd 
14ce:0f5f: INC SP 
14ce:0f60: INC SP 
14ce:0f61: MOV word ptr [0x6096],0xa 
14ce:0f67: CALLF 0x1000:9712 
14ce:0f6c: XOR AX,AX 
14ce:0f6e: MOV word ptr [BP + -0x10],AX 
14ce:0f71: MOV word ptr [BP + -0x12],AX 
14ce:0f74: MOV word ptr [BP + -0x1c],AX 
14ce:0f77: JMP 0x1000:5d24 
14ce:0f7a: PUSH word ptr [BP + -0x1a] 
14ce:0f7d: PUSH CS 
14ce:0f7e: CALL 0x1000:57cd 
14ce:0f81: INC SP 
14ce:0f82: INC SP 
14ce:0f83: PUSH word ptr [BP + -0x4] 
14ce:0f86: MOV AX,word ptr [BP + -0x10] 
14ce:0f89: MOV DX,0x30 
14ce:0f8c: MUL DX 
14ce:0f8e: ADD AX,0x36 
14ce:0f91: PUSH AX 
14ce:0f92: MOV AX,word ptr [BP + -0x12] 
14ce:0f95: MOV DX,0x30 
14ce:0f98: MUL DX 
14ce:0f9a: ADD AX,0x82 
14ce:0f9d: PUSH AX 
14ce:0f9e: MOV AX,word ptr [BP + -0x10] 
14ce:0fa1: MOV DX,0x30 
14ce:0fa4: MUL DX 
14ce:0fa6: ADD AX,0xa 
14ce:0fa9: PUSH AX 
14ce:0faa: MOV AX,word ptr [BP + -0x12] 
14ce:0fad: MOV DX,0x30 
14ce:0fb0: MUL DX 
14ce:0fb2: ADD AX,0x56 
14ce:0fb5: PUSH AX 
14ce:0fb6: CALLF 0x2000:524e 
14ce:0fbb: ADD SP,0xa 
14ce:0fbe: MOV AX,word ptr [BP + -0x2] 
14ce:0fc1: ADD word ptr [BP + -0x4],AX 
14ce:0fc4: CMP word ptr [BP + -0x4],0x3f 
14ce:0fc8: JNZ 0x1000:5caf 
14ce:0fca: MOV word ptr [BP + -0x2],0xffff 
14ce:0fcf: CMP word ptr [BP + -0x4],0x38 
14ce:0fd3: JNZ 0x1000:5cba 
14ce:0fd5: MOV word ptr [BP + -0x2],0x1 
14ce:0fda: CALLF 0x2000:5569 
14ce:0fdf: TEST byte ptr [0x5a04],0x1 
14ce:0fe4: JZ 0x1000:5cd4 
14ce:0fe6: CMP word ptr [BP + -0x10],0x0 
14ce:0fea: JLE 0x1000:5cd4 
14ce:0fec: DEC word ptr [BP + -0x10] 
14ce:0fef: CALLF 0x1000:12a6 
14ce:0ff4: TEST byte ptr [0x5a04],0x2 
14ce:0ff9: JZ 0x1000:5ce9 
14ce:0ffb: CMP word ptr [BP + -0x10],0x2 
14ce:0fff: JGE 0x1000:5ce9 
14ce:1001: INC word ptr [BP + -0x10] 
14ce:1004: CALLF 0x1000:12a6 
14ce:1009: TEST byte ptr [0x5a04],0x4 
14ce:100e: JZ 0x1000:5cfe 
14ce:1010: CMP word ptr [BP + -0x12],0x0 
14ce:1014: JLE 0x1000:5cfe 
14ce:1016: DEC word ptr [BP + -0x12] 
14ce:1019: CALLF 0x1000:12a6 
14ce:101e: TEST byte ptr [0x5a04],0x8 
14ce:1023: JZ 0x1000:5d13 
14ce:1025: CMP word ptr [BP + -0x12],0x2 
14ce:1029: JGE 0x1000:5d13 
14ce:102b: INC word ptr [BP + -0x12] 
14ce:102e: CALLF 0x1000:12a6 
14ce:1033: CMP byte ptr [0x5a06],0x1c 
14ce:1038: JNZ 0x1000:5d24 
14ce:103a: MOV word ptr [BP + -0x1c],0x1 
14ce:103f: CALLF 0x1000:12a6 
14ce:1044: CMP word ptr [BP + -0x1c],0x0 
14ce:1048: JNZ 0x1000:5d2d 
14ce:104a: JMP 0x1000:5c5a 
14ce:104d: MOV AX,word ptr [BP + -0x12] 
14ce:1050: CMP AX,word ptr [BP + -0x16] 
14ce:1053: JNZ 0x1000:5d47 
14ce:1055: MOV AX,word ptr [BP + -0x10] 
14ce:1058: CMP AX,word ptr [BP + -0x14] 
14ce:105b: JNZ 0x1000:5d47 
14ce:105d: MOV word ptr [BP + -0x18],0x0 
14ce:1062: INC word ptr [BP + -0x1a] 
14ce:1065: JMP 0x1000:5d4a 
14ce:1067: INC word ptr [BP + -0x18] 
14ce:106a: CMP word ptr [BP + -0x1a],0x2 
14ce:106e: JGE 0x1000:5d59 
14ce:1070: CMP word ptr [BP + -0x18],0x3 
14ce:1074: JZ 0x1000:5d59 
14ce:1076: JMP 0x1000:5ac3 
14ce:1079: PUSH word ptr [0x5e04] 
14ce:107d: PUSH word ptr [0x5e02] 
14ce:1081: CALLF 0x2000:3957 
14ce:1086: ADD SP,0x4 
14ce:1089: CALLF 0x1000:12a6 
14ce:108e: CMP word ptr [BP + -0x18],0x0 
14ce:1092: JZ 0x1000:5d78 
14ce:1094: XOR AX,AX 
14ce:1096: JMP 0x1000:5d7b 
14ce:1098: MOV AX,0x1 
14ce:109b: MOV SP,BP 
14ce:109d: POP BP 
14ce:109e: RETF 
