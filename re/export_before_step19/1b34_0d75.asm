1b34:0d75: PUSH BP 
1b34:0d76: MOV BP,SP 
1b34:0d78: SUB SP,0x1c 
1b34:0d7b: LES BX,[0x60cc] 
1b34:0d7f: MOV word ptr [BP + -0x2],ES 
1b34:0d82: MOV word ptr [BP + -0x4],BX 
1b34:0d85: LES BX,[BP + 0xa] 
1b34:0d88: MOV word ptr [BP + -0x1a],ES 
1b34:0d8b: MOV word ptr [BP + -0x1c],BX 
1b34:0d8e: MOV AX,word ptr [BP + 0xe] 
1b34:0d91: SHL AX,0x1 
1b34:0d93: SHL AX,0x1 
1b34:0d95: SHL AX,0x1 
1b34:0d97: ADD BX,AX 
1b34:0d99: MOV AX,word ptr ES:[BX] 
1b34:0d9c: MOV word ptr [BP + -0x10],AX 
1b34:0d9f: MOV AX,word ptr [BP + 0xe] 
1b34:0da2: SHL AX,0x1 
1b34:0da4: SHL AX,0x1 
1b34:0da6: INC AX 
1b34:0da7: SHL AX,0x1 
1b34:0da9: MOV BX,word ptr [BP + -0x1c] 
1b34:0dac: ADD BX,AX 
1b34:0dae: MOV AX,word ptr ES:[BX] 
1b34:0db1: MOV word ptr [BP + -0x8],AX 
1b34:0db4: MOV CL,0xe 
1b34:0db6: SHR AX,CL 
1b34:0db8: MOV word ptr [BP + -0x6],AX 
1b34:0dbb: AND word ptr [BP + -0x8],0x3fff 
1b34:0dc0: MOV BX,word ptr [BP + -0x1c] 
1b34:0dc3: ADD BX,0x4 
1b34:0dc6: MOV word ptr [BP + -0x16],ES 
1b34:0dc9: MOV word ptr [BP + -0x18],BX 
1b34:0dcc: MOV AX,word ptr [BP + 0x12] 
1b34:0dcf: MOV word ptr [BP + -0x14],AX 
1b34:0dd2: MOV AX,word ptr [BP + 0x14] 
1b34:0dd5: MOV word ptr [BP + -0x12],AX 
1b34:0dd8: MOV word ptr [BP + -0xc],0x0 
1b34:0ddd: JMP 0x1000:c13c 
1b34:0ddf: LES BX,[BP + -0x18] 
1b34:0de2: MOV AX,word ptr ES:[BX] 
1b34:0de5: ADD word ptr [BP + -0x14],AX 
1b34:0de8: ADD word ptr [BP + -0x18],0x2 
1b34:0dec: MOV BX,word ptr [BP + -0x18] 
1b34:0def: MOV AX,word ptr ES:[BX] 
1b34:0df2: ADD word ptr [BP + -0x12],AX 
1b34:0df5: ADD word ptr [BP + -0x18],0x6 
1b34:0df9: INC word ptr [BP + -0xc] 
1b34:0dfc: MOV AX,word ptr [BP + -0xc] 
1b34:0dff: CMP AX,word ptr [BP + 0xe] 
1b34:0e02: JLE 0x1000:c11f 
1b34:0e04: CMP word ptr [BP + -0x6],0x1 
1b34:0e08: JZ 0x1000:c14d 
1b34:0e0a: JMP 0x1000:c1f7 
1b34:0e0d: MOV AX,word ptr [BP + 0x16] 
1b34:0e10: DEC AX 
1b34:0e11: CMP AX,word ptr [BP + 0xe] 
1b34:0e14: JNZ 0x1000:c15e 
1b34:0e16: MOV AX,word ptr [BP + -0x10] 
1b34:0e19: MOV word ptr [BP + -0xe],AX 
1b34:0e1c: JMP 0x1000:c175 
1b34:0e1e: MOV AX,word ptr [BP + 0xe] 
1b34:0e21: SHL AX,0x1 
1b34:0e23: SHL AX,0x1 
1b34:0e25: ADD AX,0x4 
1b34:0e28: SHL AX,0x1 
1b34:0e2a: LES BX,[BP + -0x1c] 
1b34:0e2d: ADD BX,AX 
1b34:0e2f: MOV AX,word ptr ES:[BX] 
1b34:0e32: MOV word ptr [BP + -0xe],AX 
1b34:0e35: CMP word ptr [BP + -0x8],0x0 
1b34:0e39: JNZ 0x1000:c180 
1b34:0e3b: MOV word ptr [BP + -0x8],0x1 
1b34:0e40: PUSH word ptr [BP + -0x2] 
1b34:0e43: PUSH word ptr [BP + -0x4] 
1b34:0e46: PUSH word ptr [BP + 0x8] 
1b34:0e49: PUSH word ptr [BP + 0x6] 
1b34:0e4c: XOR AX,AX 
1b34:0e4e: PUSH AX 
1b34:0e4f: PUSH AX 
1b34:0e50: PUSH word ptr [BP + -0xe] 
1b34:0e53: PUSH word ptr [BP + 0x8] 
1b34:0e56: PUSH word ptr [BP + 0x6] 
1b34:0e59: PUSH AX 
1b34:0e5a: PUSH AX 
1b34:0e5b: PUSH word ptr [BP + -0x10] 
1b34:0e5e: CALLF 0x1000:e68d 
1b34:0e63: ADD SP,0x18 
1b34:0e66: MOV AX,word ptr [BP + 0x10] 
1b34:0e69: MOV CL,0x8 
1b34:0e6b: SHL AX,CL 
1b34:0e6d: XOR DX,DX 
1b34:0e6f: DIV word ptr [BP + -0x8] 
1b34:0e72: PUSH AX 
1b34:0e73: PUSH word ptr [BP + -0x2] 
1b34:0e76: PUSH word ptr [BP + -0x4] 
1b34:0e79: PUSH word ptr [BP + -0x12] 
1b34:0e7c: PUSH word ptr [BP + -0x14] 
1b34:0e7f: XOR AX,AX 
1b34:0e81: PUSH AX 
1b34:0e82: CALLF 0x2000:0e6d 
1b34:0e87: ADD SP,0xc 
1b34:0e8a: INC word ptr [BP + 0x10] 
1b34:0e8d: MOV AX,word ptr [BP + 0xe] 
1b34:0e90: SHL AX,0x1 
1b34:0e92: SHL AX,0x1 
1b34:0e94: INC AX 
1b34:0e95: SHL AX,0x1 
1b34:0e97: LES BX,[BP + -0x1c] 
1b34:0e9a: ADD BX,AX 
1b34:0e9c: MOV AX,word ptr ES:[BX] 
1b34:0e9f: AND AX,0x3fff 
1b34:0ea2: MOV word ptr [BP + -0xa],AX 
1b34:0ea5: MOV AX,word ptr [BP + 0x10] 
1b34:0ea8: CMP AX,word ptr [BP + -0xa] 
1b34:0eab: JL 0x1000:c1f2 
1b34:0ead: MOV word ptr [BP + 0x10],0x0 
1b34:0eb2: MOV AX,word ptr [BP + 0x10] 
1b34:0eb5: JMP 0x1000:c25a 
1b34:0eb7: CMP word ptr [BP + -0x6],0x0 
1b34:0ebb: JNZ 0x1000:c214 
1b34:0ebd: PUSH word ptr [BP + 0x8] 
1b34:0ec0: PUSH word ptr [BP + 0x6] 
1b34:0ec3: PUSH word ptr [BP + -0x12] 
1b34:0ec6: PUSH word ptr [BP + -0x14] 
1b34:0ec9: PUSH word ptr [BP + -0x10] 
1b34:0ecc: CALLF 0x2000:0c43 
1b34:0ed1: ADD SP,0xa 
1b34:0ed4: CMP word ptr [BP + -0x6],0x2 
1b34:0ed8: JNZ 0x1000:c234 
1b34:0eda: PUSH word ptr [BP + -0x8] 
1b34:0edd: PUSH word ptr [BP + 0x8] 
1b34:0ee0: PUSH word ptr [BP + 0x6] 
1b34:0ee3: PUSH word ptr [BP + -0x12] 
1b34:0ee6: PUSH word ptr [BP + -0x14] 
1b34:0ee9: PUSH word ptr [BP + -0x10] 
1b34:0eec: CALLF 0x2000:0ccb 
1b34:0ef1: ADD SP,0xc 
1b34:0ef4: CMP word ptr [BP + -0x6],0x3 
1b34:0ef8: JNZ 0x1000:c258 
1b34:0efa: MOV AX,word ptr [BP + -0x8] 
1b34:0efd: AND AX,0xff 
1b34:0f00: PUSH AX 
1b34:0f01: PUSH word ptr [BP + 0x8] 
1b34:0f04: PUSH word ptr [BP + 0x6] 
1b34:0f07: PUSH word ptr [BP + -0x12] 
1b34:0f0a: PUSH word ptr [BP + -0x14] 
1b34:0f0d: PUSH word ptr [BP + -0x10] 
1b34:0f10: CALLF 0x2000:0d5f 
1b34:0f15: ADD SP,0xc 
1b34:0f18: XOR AX,AX 
1b34:0f1a: MOV SP,BP 
1b34:0f1c: POP BP 
1b34:0f1d: RETF 
