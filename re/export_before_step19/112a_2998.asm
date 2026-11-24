112a:2998: PUSH BP 
112a:2999: MOV BP,SP 
112a:299b: SUB SP,0x412 
112a:299f: MOV word ptr [BP + -0x16],0x0 
112a:29a4: MOV word ptr [BP + -0x14],0x0 
112a:29a9: MOV word ptr [BP + -0x10],0xa 
112a:29ae: MOV word ptr [BP + -0xe],0x0 
112a:29b3: MOV word ptr [BP + -0xc],0x0 
112a:29b8: MOV word ptr [BP + -0x8],0x0 
112a:29bd: MOV word ptr [BP + -0xa],0x0 
112a:29c2: MOV byte ptr [BP + -0x5],0x0 
112a:29c6: PUSH CS 
112a:29c7: CALL 0x1000:12bc 
112a:29ca: INC word ptr [0x5dae] 
112a:29ce: MOV DX,0x40 
112a:29d1: XOR AX,AX 
112a:29d3: PUSH DX 
112a:29d4: PUSH AX 
112a:29d5: CALLF 0x1000:07c1 
112a:29da: ADD SP,0x4 
112a:29dd: CMP word ptr [0x5dae],0x1 
112a:29e2: JNZ 0x1000:3c9c 
112a:29e4: PUSH word ptr [0x5e84] 
112a:29e8: PUSH word ptr [0x5e82] 
112a:29ec: PUSH word ptr [0x59f6] 
112a:29f0: PUSH word ptr [0x59f4] 
112a:29f4: CALLF 0x2000:4cbe 
112a:29f9: ADD SP,0x8 
112a:29fc: XOR AX,AX 
112a:29fe: PUSH AX 
112a:29ff: PUSH AX 
112a:2a00: CALLF 0x1000:07c1 
112a:2a05: ADD SP,0x4 
112a:2a08: PUSH CS 
112a:2a09: CALL 0x1000:12a6 
112a:2a0c: MOV word ptr [BP + -0x12],0x0 
112a:2a11: JMP 0x1000:3d3d 
112a:2a14: CMP word ptr [0x4210],0x0 
112a:2a19: JZ 0x1000:3ccd 
112a:2a1b: MOV AX,word ptr [BP + -0x12] 
112a:2a1e: CMP AX,word ptr [0x4210] 
112a:2a22: JNZ 0x1000:3ccd 
112a:2a24: MOV [0x55e],AX 
112a:2a27: MOV word ptr [0x4210],0x0 
112a:2a2d: MOV BX,word ptr [BP + -0x12] 
112a:2a30: SHL BX,0x1 
112a:2a32: CMP word ptr [BX + 0x392a],0x1 
112a:2a37: JL 0x1000:3d3a 
112a:2a39: MOV BX,word ptr [BP + -0x12] 
112a:2a3c: SHL BX,0x1 
112a:2a3e: MOV AX,word ptr [BX + 0x392a] 
112a:2a42: MOV BX,word ptr [BP + -0x16] 
112a:2a45: SHL BX,0x1 
112a:2a47: SHL BX,0x1 
112a:2a49: LEA DX,[BP + 0xfbee] 
112a:2a4d: ADD BX,DX 
112a:2a4f: PUSH AX 
112a:2a50: MOV AX,SS 
112a:2a52: MOV ES,AX 
112a:2a54: POP AX 
112a:2a55: MOV word ptr ES:[BX],AX 
112a:2a58: MOV AX,word ptr [BP + -0x12] 
112a:2a5b: MOV BX,word ptr [BP + -0x16] 
112a:2a5e: SHL BX,0x1 
112a:2a60: SHL BX,0x1 
112a:2a62: LEA DX,[BP + 0xfbee] 
112a:2a66: ADD BX,DX 
112a:2a68: PUSH AX 
112a:2a69: MOV AX,SS 
112a:2a6b: MOV ES,AX 
112a:2a6d: POP AX 
112a:2a6e: MOV word ptr ES:[BX + 0x2],AX 
112a:2a72: MOV AX,word ptr [BP + -0x12] 
112a:2a75: CMP AX,word ptr [0x55e] 
112a:2a79: JNZ 0x1000:3d37 
112a:2a7b: CMP word ptr [BP + -0x16],0x5 
112a:2a7f: JGE 0x1000:3d28 
112a:2a81: MOV word ptr [BP + -0xc],0x0 
112a:2a86: JMP 0x1000:3d31 
112a:2a88: MOV AX,word ptr [BP + -0x16] 
112a:2a8b: ADD AX,0xfffb 
112a:2a8e: MOV word ptr [BP + -0xc],AX 
112a:2a91: MOV AX,word ptr [BP + -0x16] 
112a:2a94: MOV word ptr [BP + -0xe],AX 
112a:2a97: INC word ptr [BP + -0x16] 
112a:2a9a: INC word ptr [BP + -0x12] 
112a:2a9d: CMP word ptr [BP + -0x12],0xff 
112a:2aa2: JGE 0x1000:3d47 
112a:2aa4: JMP 0x1000:3cb4 
112a:2aa7: CMP word ptr [BP + -0x16],0x0 
112a:2aab: JZ 0x1000:3d50 
112a:2aad: JMP 0x1000:406d 
112a:2ab0: XOR AX,AX 
112a:2ab2: PUSH AX 
112a:2ab3: PUSH word ptr [BP + -0xe] 
112a:2ab6: PUSH word ptr [BP + -0xc] 
112a:2ab9: PUSH SS 
112a:2aba: LEA AX,[BP + 0xfbee] 
112a:2abe: PUSH AX 
112a:2abf: PUSH word ptr [BP + -0x16] 
112a:2ac2: PUSH CS 
112a:2ac3: CALL 0x1000:3a7a 
112a:2ac6: ADD SP,0xc 
112a:2ac9: CALLF 0x2000:5569 
112a:2ace: CMP byte ptr [0x5a06],0x0 
112a:2ad3: JZ 0x1000:3d6e 
112a:2ad5: PUSH CS 
112a:2ad6: CALL 0x1000:12a6 
112a:2ad9: MOV word ptr [BP + -0x14],0x0 
112a:2ade: JMP 0x1000:407f 
112a:2ae1: MOV AX,0xffff 
112a:2ae4: PUSH AX 
112a:2ae5: MOV AX,word ptr [BP + -0x16] 
112a:2ae8: SUB AX,word ptr [BP + -0xc] 
112a:2aeb: CMP AX,0xa 
112a:2aee: JGE 0x1000:3d98 
112a:2af0: MOV AX,word ptr [BP + -0x16] 
112a:2af3: SUB AX,word ptr [BP + -0xc] 
112a:2af6: JMP 0x1000:3d9b 
112a:2af8: MOV AX,0xa 
112a:2afb: INC AX 
112a:2afc: INC AX 
112a:2afd: PUSH AX 
112a:2afe: PUSH DS 
112a:2aff: MOV AX,0x76c 
112a:2b02: PUSH AX 
112a:2b03: PUSH word ptr [0x5a16] 
112a:2b07: PUSH word ptr [0x5a14] 
112a:2b0b: CALLF 0x1000:f95f 
112a:2b10: ADD SP,0xc 
112a:2b13: MOV word ptr [BP + -0x2],AX 
112a:2b16: OR AX,AX 
112a:2b18: JL 0x1000:3dc0 
112a:2b1a: ADD AX,word ptr [BP + -0xc] 
112a:2b1d: MOV word ptr [BP + -0xe],AX 
112a:2b20: MOV AL,byte ptr [BP + -0x5] 
112a:2b23: MOV AH,0x0 
112a:2b25: PUSH AX 
112a:2b26: PUSH word ptr [BP + -0xe] 
112a:2b29: PUSH word ptr [BP + -0xc] 
112a:2b2c: PUSH SS 
112a:2b2d: LEA AX,[BP + 0xfbee] 
112a:2b31: PUSH AX 
112a:2b32: PUSH word ptr [BP + -0x16] 
112a:2b35: PUSH CS 
112a:2b36: CALL 0x1000:3a7a 
112a:2b39: ADD SP,0xc 
112a:2b3c: INC byte ptr [BP + -0x5] 
112a:2b3f: CALLF 0x2000:5569 
112a:2b44: CMP word ptr [0x5a0c],0x0 
112a:2b49: JNZ 0x1000:3dfc 
112a:2b4b: CMP byte ptr [0x5a06],0x0 
112a:2b50: JNZ 0x1000:3dfc 
112a:2b52: CMP byte ptr [0x5a04],0x0 
112a:2b57: JNZ 0x1000:3dfc 
112a:2b59: JMP 0x1000:3d81 
112a:2b5c: MOV word ptr [BP + -0x4],0x0 
112a:2b61: TEST word ptr [0x5a0c],0x1 
112a:2b67: JZ 0x1000:3e11 
112a:2b69: MOV word ptr [BP + -0x4],0x1 
112a:2b6e: JMP 0x1000:3e7f 
112a:2b71: TEST word ptr [0x5a0c],0x2 
112a:2b77: JNZ 0x1000:3e1c 
112a:2b79: JMP 0x1000:3e7f 
112a:2b7c: CMP word ptr [BP + -0x2],-0x1 
112a:2b80: JZ 0x1000:3e7f 
112a:2b82: MOV AX,word ptr [BP + -0x2] 
112a:2b85: CMP AX,0xfffd 
112a:2b88: JZ 0x1000:3e62 
112a:2b8a: CMP AX,0xfffe 
112a:2b8d: JZ 0x1000:3e36 
112a:2b8f: CMP AX,0xffff 
112a:2b92: JZ 0x1000:3e7f 
112a:2b94: JMP 0x1000:3e7a 
112a:2b96: MOV AX,word ptr [BP + -0xe] 
112a:2b99: SUB AX,word ptr [BP + -0xc] 
112a:2b9c: MOV DX,word ptr [BP + -0x10] 
112a:2b9f: DEC DX 
112a:2ba0: CMP AX,DX 
112a:2ba2: JGE 0x1000:3e52 
112a:2ba4: MOV AX,word ptr [BP + -0x16] 
112a:2ba7: DEC AX 
112a:2ba8: CMP AX,word ptr [BP + -0xe] 
112a:2bab: JLE 0x1000:3e52 
112a:2bad: INC word ptr [BP + -0xe] 
112a:2bb0: JMP 0x1000:3e7f 
112a:2bb2: MOV AX,word ptr [BP + -0xc] 
112a:2bb5: ADD AX,word ptr [BP + -0x10] 
112a:2bb8: CMP AX,word ptr [BP + -0x16] 
112a:2bbb: JGE 0x1000:3e7f 
112a:2bbd: INC word ptr [BP + -0xc] 
112a:2bc0: JMP 0x1000:3e4d 
112a:2bc2: MOV AX,word ptr [BP + -0xe] 
112a:2bc5: CMP AX,word ptr [BP + -0xc] 
112a:2bc8: JLE 0x1000:3e6f 
112a:2bca: DEC word ptr [BP + -0xe] 
112a:2bcd: JMP 0x1000:3e7f 
112a:2bcf: CMP word ptr [BP + -0xc],0x0 
112a:2bd3: JLE 0x1000:3e7f 
112a:2bd5: DEC word ptr [BP + -0xc] 
112a:2bd8: JMP 0x1000:3e6a 
112a:2bda: MOV word ptr [BP + -0x4],0x16 
112a:2bdf: TEST byte ptr [0x5a04],0x2 
112a:2be4: JNZ 0x1000:3e89 
112a:2be6: JMP 0x1000:3efb 
112a:2be9: MOV AX,word ptr [BP + -0xe] 
112a:2bec: SUB AX,word ptr [BP + -0xc] 
112a:2bef: MOV DX,word ptr [BP + -0x10] 
112a:2bf2: DEC DX 
112a:2bf3: CMP AX,DX 
112a:2bf5: JGE 0x1000:3eea 
112a:2bf7: MOV AX,word ptr [BP + -0x16] 
112a:2bfa: DEC AX 
112a:2bfb: CMP AX,word ptr [BP + -0xe] 
112a:2bfe: JLE 0x1000:3eea 
112a:2c00: CMP word ptr [BP + -0x2],0x0 
112a:2c04: JL 0x1000:3ef8 
112a:2c06: MOV AX,word ptr [BP + -0xc] 
112a:2c09: ADD AX,word ptr [BP + -0x2] 
112a:2c0c: CMP AX,word ptr [BP + -0xe] 
112a:2c0f: JNZ 0x1000:3ef8 
112a:2c11: MOV AX,word ptr [BP + -0x2] 
112a:2c14: ADD AX,0x3 
112a:2c17: MOV DX,0xa 
112a:2c1a: MUL DX 
112a:2c1c: MOV BX,AX 
112a:2c1e: ADD BX,0x76c 
112a:2c22: MOV AX,DS 
112a:2c24: MOV ES,AX 
112a:2c26: MOV AX,word ptr ES:[BX + 0x2] 
112a:2c2a: PUSH AX 
112a:2c2b: MOV AX,word ptr [BP + -0x2] 
112a:2c2e: INC AX 
112a:2c2f: INC AX 
112a:2c30: MOV DX,0xa 
112a:2c33: MUL DX 
112a:2c35: MOV BX,AX 
112a:2c37: ADD BX,0x76c 
112a:2c3b: MOV AX,DS 
112a:2c3d: MOV ES,AX 
112a:2c3f: POP AX 
112a:2c40: SUB AX,word ptr ES:[BX + 0x2] 
112a:2c44: ADD word ptr [0x5a16],AX 
112a:2c48: JMP 0x1000:3ef8 
112a:2c4a: MOV AX,word ptr [BP + -0xc] 
112a:2c4d: ADD AX,word ptr [BP + -0x10] 
112a:2c50: CMP AX,word ptr [BP + -0x16] 
112a:2c53: JGE 0x1000:3efb 
112a:2c55: INC word ptr [BP + -0xc] 
112a:2c58: INC word ptr [BP + -0xe] 
112a:2c5b: TEST byte ptr [0x5a04],0x1 
112a:2c60: JZ 0x1000:3f60 
112a:2c62: MOV AX,word ptr [BP + -0xe] 
112a:2c65: CMP AX,word ptr [BP + -0xc] 
112a:2c68: JLE 0x1000:3f54 
112a:2c6a: CMP word ptr [BP + -0x2],0x0 
112a:2c6e: JL 0x1000:3f5d 
112a:2c70: MOV AX,word ptr [BP + -0xc] 
112a:2c73: ADD AX,word ptr [BP + -0x2] 
112a:2c76: CMP AX,word ptr [BP + -0xe] 
112a:2c79: JNZ 0x1000:3f5d 
112a:2c7b: MOV AX,word ptr [BP + -0x2] 
112a:2c7e: ADD AX,0x3 
112a:2c81: MOV DX,0xa 
112a:2c84: MUL DX 
112a:2c86: MOV BX,AX 
112a:2c88: ADD BX,0x76c 
112a:2c8c: MOV AX,DS 
112a:2c8e: MOV ES,AX 
112a:2c90: MOV AX,word ptr ES:[BX + 0x2] 
112a:2c94: PUSH AX 
112a:2c95: MOV AX,word ptr [BP + -0x2] 
112a:2c98: INC AX 
112a:2c99: INC AX 
112a:2c9a: MOV DX,0xa 
112a:2c9d: MUL DX 
112a:2c9f: MOV BX,AX 
112a:2ca1: ADD BX,0x76c 
112a:2ca5: MOV AX,DS 
112a:2ca7: MOV ES,AX 
112a:2ca9: POP AX 
112a:2caa: SUB AX,word ptr ES:[BX + 0x2] 
112a:2cae: SUB word ptr [0x5a16],AX 
112a:2cb2: JMP 0x1000:3f5d 
112a:2cb4: CMP word ptr [BP + -0xc],0x0 
112a:2cb8: JLE 0x1000:3f60 
112a:2cba: DEC word ptr [BP + -0xc] 
112a:2cbd: DEC word ptr [BP + -0xe] 
112a:2cc0: CMP word ptr [BP + -0x4],0x0 
112a:2cc4: JNZ 0x1000:3f6e 
112a:2cc6: MOV AL,[0x5a06] 
112a:2cc9: MOV AH,0x0 
112a:2ccb: MOV word ptr [BP + -0x4],AX 
112a:2cce: MOV AX,word ptr [BP + -0x4] 
112a:2cd1: CMP AX,0x1 
112a:2cd4: JZ 0x1000:3f83 
112a:2cd6: CMP AX,0x16 
112a:2cd9: JZ 0x1000:3fcd 
112a:2cdb: CMP AX,0x1c 
112a:2cde: JZ 0x1000:3f8b 
112a:2ce0: JMP 0x1000:4026 
112a:2ce3: MOV word ptr [BP + -0x14],0x2 
112a:2ce8: JMP 0x1000:4026 
112a:2ceb: MOV word ptr [BP + -0x12],0x0 
112a:2cf0: JMP 0x1000:3fac 
112a:2cf2: MOV BX,word ptr [BP + -0x12] 
112a:2cf5: SHL BX,0x1 
112a:2cf7: CMP word ptr [BX + 0x392a],0x2 
112a:2cfc: JNZ 0x1000:3fa9 
112a:2cfe: MOV BX,word ptr [BP + -0x12] 
112a:2d01: SHL BX,0x1 
112a:2d03: MOV word ptr [BX + 0x392a],0x1 
112a:2d09: INC word ptr [BP + -0x12] 
112a:2d0c: CMP word ptr [BP + -0x12],0xff 
112a:2d11: JL 0x1000:3f92 
112a:2d13: MOV BX,word ptr [BP + -0xe] 
112a:2d16: SHL BX,0x1 
112a:2d18: SHL BX,0x1 
112a:2d1a: LEA AX,[BP + 0xfbee] 
112a:2d1e: ADD BX,AX 
112a:2d20: MOV AX,SS 
112a:2d22: MOV ES,AX 
112a:2d24: MOV AX,word ptr ES:[BX + 0x2] 
112a:2d28: MOV [0x55e],AX 
112a:2d2b: JMP 0x1000:4017 
112a:2d2d: MOV word ptr [BP + -0x12],0x0 
112a:2d32: JMP 0x1000:3fee 
112a:2d34: MOV BX,word ptr [BP + -0x12] 
112a:2d37: SHL BX,0x1 
112a:2d39: CMP word ptr [BX + 0x392a],0x2 
112a:2d3e: JNZ 0x1000:3feb 
112a:2d40: MOV BX,word ptr [BP + -0x12] 
112a:2d43: SHL BX,0x1 
112a:2d45: MOV word ptr [BX + 0x392a],0x1 
112a:2d4b: INC word ptr [BP + -0x12] 
112a:2d4e: CMP word ptr [BP + -0x12],0xff 
112a:2d53: JL 0x1000:3fd4 
112a:2d55: MOV BX,word ptr [BP + -0xe] 
112a:2d58: SHL BX,0x1 
112a:2d5a: SHL BX,0x1 
112a:2d5c: LEA AX,[BP + 0xfbee] 
112a:2d60: ADD BX,AX 
112a:2d62: MOV AX,SS 
112a:2d64: MOV ES,AX 
112a:2d66: MOV AX,word ptr ES:[BX + 0x2] 
112a:2d6a: MOV [0x55e],AX 
112a:2d6d: MOV BX,AX 
112a:2d6f: SHL BX,0x1 
112a:2d71: MOV word ptr [BX + 0x392a],0x2 
112a:2d77: MOV word ptr [BP + -0x14],0x1 
112a:2d7c: JMP 0x1000:4026 
112a:2d7e: ADD word ptr [BP + -0xa],0x1 
112a:2d82: ADC word ptr [BP + -0x8],0x0 
112a:2d86: TEST byte ptr [0x5a04],0x3 
112a:2d8b: JZ 0x1000:403c 
112a:2d8d: CMP word ptr [BP + -0x8],0x6 
112a:2d91: JL 0x1000:401e 
112a:2d93: JNZ 0x1000:403c 
112a:2d95: CMP word ptr [BP + -0xa],0x1a80 
112a:2d9a: JC 0x1000:401e 
112a:2d9c: CMP word ptr [BP + -0x8],0x6 
112a:2da0: JG 0x1000:4059 
112a:2da2: JL 0x1000:404b 
112a:2da4: CMP word ptr [BP + -0xa],0x1698 
112a:2da9: JNC 0x1000:4059 
112a:2dab: PUSH CS 
112a:2dac: CALL 0x1000:12a6 
112a:2daf: MOV word ptr [BP + -0x8],0x0 
112a:2db4: MOV word ptr [BP + -0xa],0x0 
112a:2db9: CMP byte ptr [0x5a04],0x0 
112a:2dbe: JNZ 0x1000:406a 
112a:2dc0: MOV word ptr [BP + -0x8],0x0 
112a:2dc5: MOV word ptr [BP + -0xa],0x0 
112a:2dca: INC byte ptr [BP + -0x5] 
112a:2dcd: CMP word ptr [BP + -0x14],0x0 
112a:2dd1: JNZ 0x1000:4076 
112a:2dd3: JMP 0x1000:3d81 
112a:2dd6: MOV AX,0x2 
112a:2dd9: SUB AX,word ptr [BP + -0x14] 
112a:2ddc: MOV word ptr [BP + -0x14],AX 
112a:2ddf: CMP word ptr [BP + -0x14],0x0 
112a:2de3: JNZ 0x1000:4091 
112a:2de5: MOV AX,0x4 
112a:2de8: PUSH AX 
112a:2de9: PUSH CS 
112a:2dea: CALL 0x1000:1809 
112a:2ded: INC SP 
112a:2dee: INC SP 
112a:2def: JMP 0x1000:4096 
112a:2df1: CALLF 0x1000:c887 
112a:2df6: DEC word ptr [0x5dae] 
112a:2dfa: MOV AX,word ptr [BP + -0x14] 
112a:2dfd: MOV SP,BP 
112a:2dff: POP BP 
112a:2e00: RETF 
