112a:0cac: PUSH BP 
112a:0cad: MOV BP,SP 
112a:0caf: SUB SP,0xe 
112a:0cb2: MOV word ptr [BP + -0xe],0x0 
112a:0cb7: INC word ptr [0x5dae] 
112a:0cbb: PUSH CS 
112a:0cbc: CALL 0x1000:12a6 
112a:0cbf: PUSH CS 
112a:0cc0: CALL 0x1000:19b6 
112a:0cc3: CMP AX,0xffff 
112a:0cc6: JNZ 0x1000:1fa4 
112a:0cc8: PUSH word ptr [0x60d2] 
112a:0ccc: PUSH word ptr [0x60d0] 
112a:0cd0: MOV AX,0x8 
112a:0cd3: PUSH AX 
112a:0cd4: CALLF 0x1000:aad3 
112a:0cd9: ADD SP,0x6 
112a:0cdc: PUSH DX 
112a:0cdd: PUSH AX 
112a:0cde: PUSH CS 
112a:0cdf: CALL 0x1000:1360 
112a:0ce2: ADD SP,0x4 
112a:0ce5: CMP word ptr [0x3d4a],0x0 
112a:0cea: JZ 0x1000:1f91 
112a:0cec: CALLF 0x1000:dd34 
112a:0cf1: MOV AX,0x7 
112a:0cf4: PUSH AX 
112a:0cf5: PUSH CS 
112a:0cf6: CALL 0x1000:1809 
112a:0cf9: INC SP 
112a:0cfa: INC SP 
112a:0cfb: DEC word ptr [0x5dae] 
112a:0cff: XOR AX,AX 
112a:0d01: JMP 0x1000:233b 
112a:0d04: MOV AX,[0x560] 
112a:0d07: MOV DX,0xa 
112a:0d0a: MUL DX 
112a:0d0c: MOV BX,AX 
112a:0d0e: ADD BX,0x7e4 
112a:0d12: MOV AX,DS 
112a:0d14: MOV ES,AX 
112a:0d16: MOV AX,word ptr ES:[BX] 
112a:0d19: PUSH AX 
112a:0d1a: MOV AX,[0x560] 
112a:0d1d: MOV DX,0xa 
112a:0d20: MUL DX 
112a:0d22: MOV BX,AX 
112a:0d24: ADD BX,0x7e4 
112a:0d28: MOV AX,DS 
112a:0d2a: MOV ES,AX 
112a:0d2c: POP AX 
112a:0d2d: ADD AX,word ptr ES:[BX + 0x4] 
112a:0d31: SAR AX,0x1 
112a:0d33: MOV [0x5a14],AX 
112a:0d36: MOV AX,[0x560] 
112a:0d39: MOV DX,0xa 
112a:0d3c: MUL DX 
112a:0d3e: MOV BX,AX 
112a:0d40: ADD BX,0x7e4 
112a:0d44: MOV AX,DS 
112a:0d46: MOV ES,AX 
112a:0d48: MOV AX,word ptr ES:[BX + 0x2] 
112a:0d4c: PUSH AX 
112a:0d4d: MOV AX,[0x560] 
112a:0d50: MOV DX,0xa 
112a:0d53: MUL DX 
112a:0d55: MOV BX,AX 
112a:0d57: ADD BX,0x7e4 
112a:0d5b: MOV AX,DS 
112a:0d5d: MOV ES,AX 
112a:0d5f: POP AX 
112a:0d60: ADD AX,word ptr ES:[BX + 0x6] 
112a:0d64: SAR AX,0x1 
112a:0d66: MOV [0x5a16],AX 
112a:0d69: JMP 0x1000:2309 
112a:0d6c: MOV AX,0xffff 
112a:0d6f: PUSH AX 
112a:0d70: MOV AX,0xa 
112a:0d73: PUSH AX 
112a:0d74: PUSH DS 
112a:0d75: MOV AX,0x7e4 
112a:0d78: PUSH AX 
112a:0d79: PUSH word ptr [0x5a16] 
112a:0d7d: PUSH word ptr [0x5a14] 
112a:0d81: CALLF 0x1000:f95f 
112a:0d86: ADD SP,0xc 
112a:0d89: MOV word ptr [BP + -0x2],AX 
112a:0d8c: CMP AX,0xffff 
112a:0d8f: JZ 0x1000:2034 
112a:0d91: MOV [0x560],AX 
112a:0d94: XOR AX,AX 
112a:0d96: PUSH AX 
112a:0d97: PUSH word ptr [0x560] 
112a:0d9b: PUSH CS 
112a:0d9c: CALL 0x1000:1aed 
112a:0d9f: ADD SP,0x4 
112a:0da2: CALLF 0x2000:5569 
112a:0da7: CMP word ptr [0x5a0c],0x0 
112a:0dac: JNZ 0x1000:205c 
112a:0dae: CMP byte ptr [0x5a06],0x0 
112a:0db3: JNZ 0x1000:205c 
112a:0db5: CMP byte ptr [0x5a04],0x0 
112a:0dba: JZ 0x1000:200c 
112a:0dbc: MOV word ptr [BP + -0x4],0x0 
112a:0dc1: TEST word ptr [0x5a0c],0x1 
112a:0dc7: JZ 0x1000:2070 
112a:0dc9: MOV word ptr [BP + -0x4],0x1 
112a:0dce: JMP 0x1000:2089 
112a:0dd0: TEST word ptr [0x5a0c],0x2 
112a:0dd6: JZ 0x1000:2089 
112a:0dd8: CMP word ptr [BP + -0x2],-0x1 
112a:0ddc: JZ 0x1000:2089 
112a:0dde: CMP word ptr [BP + -0x2],0x0 
112a:0de2: JL 0x1000:2089 
112a:0de4: MOV word ptr [BP + -0x4],0x1c 
112a:0de9: CMP word ptr [BP + -0x4],0x0 
112a:0ded: JNZ 0x1000:20cb 
112a:0def: MOV AL,[0x5a06] 
112a:0df2: MOV AH,0x0 
112a:0df4: MOV word ptr [BP + -0x4],AX 
112a:0df7: MOV word ptr [BP + -0x6],0x0 
112a:0dfc: JMP 0x1000:20c5 
112a:0dfe: MOV BX,word ptr [BP + -0x6] 
112a:0e01: MOV AL,byte ptr [BX + 0x57c] 
112a:0e05: CBW 
112a:0e06: CMP AX,word ptr [BP + -0x4] 
112a:0e09: JNZ 0x1000:20c2 
112a:0e0b: PUSH word ptr [0x560] 
112a:0e0f: PUSH word ptr [BP + -0x4] 
112a:0e12: PUSH CS 
112a:0e13: CALL 0x1000:1c19 
112a:0e16: ADD SP,0x4 
112a:0e19: OR AX,AX 
112a:0e1b: JZ 0x1000:20c2 
112a:0e1d: MOV word ptr [BP + -0x4],0x1c 
112a:0e22: INC word ptr [BP + -0x6] 
112a:0e25: CMP word ptr [BP + -0x6],0x1a 
112a:0e29: JL 0x1000:209e 
112a:0e2b: CMP word ptr [BP + -0x4],0x1c 
112a:0e2f: JZ 0x1000:20d4 
112a:0e31: JMP 0x1000:222a 
112a:0e34: MOV AX,[0x560] 
112a:0e37: MOV DX,0x1e 
112a:0e3a: MUL DX 
112a:0e3c: MOV BX,AX 
112a:0e3e: ADD BX,0x5c6 
112a:0e42: MOV AX,DS 
112a:0e44: MOV ES,AX 
112a:0e46: CMP byte ptr ES:[BX],0x0 
112a:0e4a: JNZ 0x1000:20ef 
112a:0e4c: JMP 0x1000:221d 
112a:0e4f: MOV word ptr [0x3d50],0x0 
112a:0e55: MOV byte ptr [0x4626],0x0 
112a:0e5a: MOV word ptr [0x3d46],0x0 
112a:0e60: MOV AL,[0x5a0] 
112a:0e63: ADD AL,0x41 
112a:0e65: MOV [0x5a2],AL 
112a:0e68: MOV AL,[0x560] 
112a:0e6b: ADD AL,0x30 
112a:0e6d: MOV BX,word ptr [0x5c2] 
112a:0e71: MOV byte ptr [BX + 0x5a2],AL 
112a:0e75: CALLF 0x1000:f214 
112a:0e7a: MOV AX,0x3ee 
112a:0e7d: PUSH AX 
112a:0e7e: PUSH DS 
112a:0e7f: MOV AX,0x5a2 
112a:0e82: PUSH AX 
112a:0e83: CALLF 0x2000:3181 
112a:0e88: ADD SP,0x6 
112a:0e8b: MOV word ptr [BP + -0xa],DX 
112a:0e8e: MOV word ptr [BP + -0xc],AX 
112a:0e91: OR AX,DX 
112a:0e93: JNZ 0x1000:2138 
112a:0e95: JMP 0x1000:21f9 
112a:0e98: PUSH word ptr [0x54a] 
112a:0e9c: PUSH word ptr [0x548] 
112a:0ea0: CALLF 0x2000:68be 
112a:0ea5: ADD SP,0x4 
112a:0ea8: INC AX 
112a:0ea9: CWD 
112a:0eaa: PUSH DX 
112a:0eab: PUSH AX 
112a:0eac: PUSH word ptr [0x54a] 
112a:0eb0: PUSH word ptr [0x548] 
112a:0eb4: PUSH word ptr [BP + -0xa] 
112a:0eb7: PUSH word ptr [BP + -0xc] 
112a:0eba: CALLF 0x2000:3264 
112a:0ebf: ADD SP,0xc 
112a:0ec2: XOR DX,DX 
112a:0ec4: MOV AX,0x1e 
112a:0ec7: PUSH DX 
112a:0ec8: PUSH AX 
112a:0ec9: PUSH DS 
112a:0eca: MOV AX,[0x560] 
112a:0ecd: MOV DX,0x1e 
112a:0ed0: MUL DX 
112a:0ed2: ADD AX,0x5c6 
112a:0ed5: PUSH AX 
112a:0ed6: PUSH word ptr [BP + -0xa] 
112a:0ed9: PUSH word ptr [BP + -0xc] 
112a:0edc: CALLF 0x2000:3264 
112a:0ee1: ADD SP,0xc 
112a:0ee4: XOR DX,DX 
112a:0ee6: MOV AX,0x2 
112a:0ee9: PUSH DX 
112a:0eea: PUSH AX 
112a:0eeb: MOV AX,0x57a 
112a:0eee: MOV DX,DS 
112a:0ef0: MOV BX,0x55c 
112a:0ef3: MOV CX,DS 
112a:0ef5: XOR DX,DX 
112a:0ef7: SUB AX,BX 
112a:0ef9: SBB DX,0x0 
112a:0efc: PUSH DX 
112a:0efd: PUSH AX 
112a:0efe: CALLF 0x1000:0451 
112a:0f03: SHL AX,0x1 
112a:0f05: MOV word ptr [BP + -0x8],AX 
112a:0f08: CWD 
112a:0f09: PUSH DX 
112a:0f0a: PUSH AX 
112a:0f0b: PUSH DS 
112a:0f0c: MOV AX,0x55c 
112a:0f0f: PUSH AX 
112a:0f10: PUSH word ptr [BP + -0xa] 
112a:0f13: PUSH word ptr [BP + -0xc] 
112a:0f16: CALLF 0x2000:3264 
112a:0f1b: ADD SP,0xc 
112a:0f1e: PUSH word ptr [BP + -0xa] 
112a:0f21: PUSH word ptr [BP + -0xc] 
112a:0f24: CALLF 0x1000:e5f7 
112a:0f29: ADD SP,0x4 
112a:0f2c: PUSH word ptr [BP + -0xa] 
112a:0f2f: PUSH word ptr [BP + -0xc] 
112a:0f32: CALLF 0x2000:337d 
112a:0f37: ADD SP,0x4 
112a:0f3a: PUSH word ptr [0x60d2] 
112a:0f3e: PUSH word ptr [0x60d0] 
112a:0f42: MOV AX,0x13 
112a:0f45: PUSH AX 
112a:0f46: CALLF 0x1000:aad3 
112a:0f4b: ADD SP,0x6 
112a:0f4e: PUSH DX 
112a:0f4f: PUSH AX 
112a:0f50: PUSH CS 
112a:0f51: CALL 0x1000:1495 
112a:0f54: ADD SP,0x4 
112a:0f57: JMP 0x1000:2216 
112a:0f59: PUSH word ptr [0x60d2] 
112a:0f5d: PUSH word ptr [0x60d0] 
112a:0f61: MOV AX,0x8 
112a:0f64: PUSH AX 
112a:0f65: CALLF 0x1000:aad3 
112a:0f6a: ADD SP,0x6 
112a:0f6d: PUSH DX 
112a:0f6e: PUSH AX 
112a:0f6f: PUSH CS 
112a:0f70: CALL 0x1000:1360 
112a:0f73: ADD SP,0x4 
112a:0f76: MOV word ptr [BP + -0xe],0x1 
112a:0f7b: JMP 0x1000:222a 
112a:0f7d: PUSH DS 
112a:0f7e: MOV AX,0x9cc 
112a:0f81: PUSH AX 
112a:0f82: CALLF 0x2000:6b1c 
112a:0f87: ADD SP,0x4 
112a:0f8a: CMP word ptr [BP + -0x4],0x1 
112a:0f8e: JNZ 0x1000:2235 
112a:0f90: MOV word ptr [BP + -0xe],0x2 
112a:0f95: TEST byte ptr [0x5a04],0x2 
112a:0f9a: JZ 0x1000:229d 
112a:0f9c: CMP word ptr [0x560],0x9 
112a:0fa1: JGE 0x1000:2284 
112a:0fa3: MOV AX,[0x560] 
112a:0fa6: CMP AX,word ptr [BP + -0x2] 
112a:0fa9: JNZ 0x1000:227e 
112a:0fab: MOV AX,word ptr [BP + -0x2] 
112a:0fae: INC AX 
112a:0faf: MOV DX,0xa 
112a:0fb2: MUL DX 
112a:0fb4: MOV BX,AX 
112a:0fb6: ADD BX,0x7e4 
112a:0fba: MOV AX,DS 
112a:0fbc: MOV ES,AX 
112a:0fbe: MOV AX,word ptr ES:[BX + 0x2] 
112a:0fc2: PUSH AX 
112a:0fc3: MOV AX,word ptr [BP + -0x2] 
112a:0fc6: MOV DX,0xa 
112a:0fc9: MUL DX 
112a:0fcb: MOV BX,AX 
112a:0fcd: ADD BX,0x7e4 
112a:0fd1: MOV AX,DS 
112a:0fd3: MOV ES,AX 
112a:0fd5: POP AX 
112a:0fd6: SUB AX,word ptr ES:[BX + 0x2] 
112a:0fda: ADD word ptr [0x5a16],AX 
112a:0fde: INC word ptr [0x560] 
112a:0fe2: JMP 0x1000:229d 
112a:0fe4: MOV AX,[0x560] 
112a:0fe7: CMP AX,word ptr [BP + -0x2] 
112a:0fea: JNZ 0x1000:2297 
112a:0fec: MOV AX,[0x840] 
112a:0fef: SUB AX,word ptr [0x7e6] 
112a:0ff3: SUB word ptr [0x5a16],AX 
112a:0ff7: MOV word ptr [0x560],0x0 
112a:0ffd: TEST byte ptr [0x5a04],0x1 
112a:1002: JZ 0x1000:2305 
112a:1004: CMP word ptr [0x560],0x0 
112a:1009: JLE 0x1000:22ec 
112a:100b: MOV AX,[0x560] 
112a:100e: CMP AX,word ptr [BP + -0x2] 
112a:1011: JNZ 0x1000:22e6 
112a:1013: MOV AX,word ptr [BP + -0x2] 
112a:1016: MOV DX,0xa 
112a:1019: MUL DX 
112a:101b: MOV BX,AX 
112a:101d: ADD BX,0x7e4 
112a:1021: MOV AX,DS 
112a:1023: MOV ES,AX 
112a:1025: MOV AX,word ptr ES:[BX + 0x2] 
112a:1029: PUSH AX 
112a:102a: MOV AX,word ptr [BP + -0x2] 
112a:102d: DEC AX 
112a:102e: MOV DX,0xa 
112a:1031: MUL DX 
112a:1033: MOV BX,AX 
112a:1035: ADD BX,0x7e4 
112a:1039: MOV AX,DS 
112a:103b: MOV ES,AX 
112a:103d: POP AX 
112a:103e: SUB AX,word ptr ES:[BX + 0x2] 
112a:1042: SUB word ptr [0x5a16],AX 
112a:1046: DEC word ptr [0x560] 
112a:104a: JMP 0x1000:2305 
112a:104c: MOV AX,[0x560] 
112a:104f: CMP AX,word ptr [BP + -0x2] 
112a:1052: JNZ 0x1000:22ff 
112a:1054: MOV AX,[0x840] 
112a:1057: SUB AX,word ptr [0x7e6] 
112a:105b: ADD word ptr [0x5a16],AX 
112a:105f: MOV word ptr [0x560],0x9 
112a:1065: PUSH CS 
112a:1066: CALL 0x1000:12a6 
112a:1069: CMP word ptr [BP + -0xe],0x0 
112a:106d: JNZ 0x1000:2312 
112a:106f: JMP 0x1000:200c 
112a:1072: PUSH CS 
112a:1073: CALL 0x1000:12a6 
112a:1076: MOV AX,0x2 
112a:1079: SUB AX,word ptr [BP + -0xe] 
112a:107c: MOV word ptr [BP + -0xe],AX 
112a:107f: OR AX,AX 
112a:1081: JNZ 0x1000:232f 
112a:1083: MOV AX,0x7 
112a:1086: PUSH AX 
112a:1087: PUSH CS 
112a:1088: CALL 0x1000:1809 
112a:108b: INC SP 
112a:108c: INC SP 
112a:108d: JMP 0x1000:2334 
112a:108f: CALLF 0x1000:c887 
112a:1094: DEC word ptr [0x5dae] 
112a:1098: MOV AX,word ptr [BP + -0xe] 
112a:109b: MOV SP,BP 
112a:109d: POP BP 
112a:109e: RETF 
