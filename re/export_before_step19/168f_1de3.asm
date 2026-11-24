168f:1de3: PUSH BP 
168f:1de4: MOV BP,SP 
168f:1de6: SUB SP,0x2 
168f:1de9: CMP word ptr [BP + 0xc],0x0 
168f:1ded: JNZ 0x1000:86ef 
168f:1def: PUSH word ptr [BP + 0x8] 
168f:1df2: PUSH word ptr [BP + 0x6] 
168f:1df5: PUSH word ptr [BP + 0xa] 
168f:1df8: PUSH CS 
168f:1df9: CALL 0x1000:8658 
168f:1dfc: ADD SP,0x6 
168f:1dff: LES BX,[BP + 0x6] 
168f:1e02: PUSH word ptr ES:[BX + 0x26] 
168f:1e06: PUSH word ptr ES:[BX + 0x24] 
168f:1e0a: PUSH word ptr ES:[BX + 0x2] 
168f:1e0e: PUSH word ptr ES:[BX] 
168f:1e11: CALLF 0x1000:cc68 
168f:1e16: ADD SP,0x8 
168f:1e19: MOV word ptr [BP + -0x2],AX 
168f:1e1c: CMP AX,0x3 
168f:1e1f: JZ 0x1000:8732 
168f:1e21: LES BX,[BP + 0x6] 
168f:1e24: TEST word ptr ES:[BX + 0x22],0x8 
168f:1e2a: JZ 0x1000:8721 
168f:1e2c: CMP AX,0x1 
168f:1e2f: JZ 0x1000:8732 
168f:1e31: LES BX,[BP + 0x6] 
168f:1e34: TEST word ptr ES:[BX + 0x22],0x10 
168f:1e3a: JZ 0x1000:876a 
168f:1e3c: CMP word ptr [BP + -0x2],0x2 
168f:1e40: JNZ 0x1000:876a 
168f:1e42: LES BX,[BP + 0x6] 
168f:1e45: TEST word ptr ES:[BX + 0x22],0x4 
168f:1e4b: JZ 0x1000:875b 
168f:1e4d: PUSH word ptr ES:[BX + 0x2a] 
168f:1e51: PUSH word ptr ES:[BX + 0x28] 
168f:1e55: PUSH word ptr [BP + 0xa] 
168f:1e58: CALLF 0x1000:ceb0 
168f:1e5d: ADD SP,0x6 
168f:1e60: LES BX,[BP + 0x6] 
168f:1e63: AND word ptr ES:[BX + 0x22],0xfffb 
168f:1e69: JMP 0x1000:878a 
168f:1e6b: PUSH word ptr [BP + 0x8] 
168f:1e6e: PUSH word ptr [BP + 0x6] 
168f:1e71: PUSH CS 
168f:1e72: CALL 0x1000:7ae2 
168f:1e75: ADD SP,0x4 
168f:1e78: JMP 0x1000:878a 
168f:1e7a: LES BX,[BP + 0x6] 
168f:1e7d: MOV AX,word ptr ES:[BX + 0x22] 
168f:1e81: AND AX,0x3 
168f:1e84: CMP AX,word ptr [BP + -0x2] 
168f:1e87: JNZ 0x1000:878a 
168f:1e89: XOR word ptr ES:[BX + 0x22],0x3 
168f:1e8f: PUSH word ptr [BP + 0x8] 
168f:1e92: PUSH BX 
168f:1e93: PUSH CS 
168f:1e94: CALL 0x1000:7a2b 
168f:1e97: ADD SP,0x4 
168f:1e9a: MOV SP,BP 
168f:1e9c: POP BP 
168f:1e9d: RETF 
