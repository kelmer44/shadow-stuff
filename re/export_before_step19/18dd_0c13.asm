18dd:0c13: PUSH BP 
18dd:0c14: MOV BP,SP 
18dd:0c16: SUB SP,0xe 
18dd:0c19: PUSH CS 
18dd:0c1a: CALL 0x1000:904f 
18dd:0c1d: CALLF 0x1000:babc 
18dd:0c22: PUSH CS 
18dd:0c23: CALL 0x1000:902e 
18dd:0c26: MOV [0x60b6],AX 
18dd:0c29: LES BX,[0x60a2] 
18dd:0c2d: MOV word ptr [BP + -0x2],ES 
18dd:0c30: MOV word ptr [BP + -0x4],BX 
18dd:0c33: MOV word ptr ES:[BX + 0x2],0x0 
18dd:0c39: MOV word ptr ES:[BX],0x1c 
18dd:0c3e: MOV word ptr [BP + -0x6],0x0 
18dd:0c43: MOV word ptr [BP + -0x8],0x0 
18dd:0c48: CMP AX,0xffff 
18dd:0c4b: JZ 0x1000:9a5b 
18dd:0c4d: MOV DX,word ptr [0x60a4] 
18dd:0c51: MOV AX,BX 
18dd:0c53: ADD AX,0x1c 
18dd:0c56: PUSH DX 
18dd:0c57: PUSH AX 
18dd:0c58: PUSH word ptr [0x60b6] 
18dd:0c5c: MOV AX,[0x2e16] 
18dd:0c5f: ADD AX,0x3 
18dd:0c62: PUSH AX 
18dd:0c63: CALLF 0x1000:7387 
18dd:0c68: ADD SP,0x8 
18dd:0c6b: MOV word ptr [BP + -0x6],DX 
18dd:0c6e: MOV word ptr [BP + -0x8],AX 
18dd:0c71: PUSH word ptr [0x60a4] 
18dd:0c75: PUSH word ptr [0x60a2] 
18dd:0c79: XOR AX,AX 
18dd:0c7b: PUSH AX 
18dd:0c7c: CALLF 0x1000:aad3 
18dd:0c81: ADD SP,0x6 
18dd:0c84: MOV word ptr [0x609c],DX 
18dd:0c88: MOV [0x609a],AX 
18dd:0c8b: PUSH CS 
18dd:0c8c: CALL 0x1000:9012 
18dd:0c8f: MOV [0x5e58],AX 
18dd:0c92: PUSH CS 
18dd:0c93: CALL 0x1000:8ffa 
18dd:0c96: MOV AH,0x0 
18dd:0c98: MOV [0x5e5a],AX 
18dd:0c9b: PUSH CS 
18dd:0c9c: CALL 0x1000:8ffa 
18dd:0c9f: MOV AH,0x0 
18dd:0ca1: MOV [0x5e66],AX 
18dd:0ca4: MOV word ptr [BP + -0xc],DS 
18dd:0ca7: MOV word ptr [BP + -0xe],0x5e9a 
18dd:0cac: MOV word ptr [BP + -0xa],0x0 
18dd:0cb1: JMP 0x1000:9b25 
18dd:0cb4: PUSH CS 
18dd:0cb5: CALL 0x1000:902e 
18dd:0cb8: LES BX,[BP + -0xe] 
18dd:0cbb: MOV word ptr ES:[BX],AX 
18dd:0cbe: MOV DX,word ptr [BP + -0x6] 
18dd:0cc1: MOV AX,word ptr [BP + -0x8] 
18dd:0cc4: ADD AX,0x1c 
18dd:0cc7: ADC DX,0x0 
18dd:0cca: MOV BX,word ptr [BP + -0xa] 
18dd:0ccd: INC BX 
18dd:0cce: SHL BX,0x1 
18dd:0cd0: SHL BX,0x1 
18dd:0cd2: PUSH DX 
18dd:0cd3: PUSH AX 
18dd:0cd4: PUSH BX 
18dd:0cd5: LES BX,[BP + -0x4] 
18dd:0cd8: POP AX 
18dd:0cd9: ADD BX,AX 
18dd:0cdb: POP AX 
18dd:0cdc: POP DX 
18dd:0cdd: MOV word ptr ES:[BX + 0x2],DX 
18dd:0ce1: MOV word ptr ES:[BX],AX 
18dd:0ce4: MOV DX,word ptr [0x60a4] 
18dd:0ce8: MOV AX,[0x60a2] 
18dd:0ceb: ADD AX,word ptr [BP + -0x8] 
18dd:0cee: ADD AX,0x1c 
18dd:0cf1: PUSH DX 
18dd:0cf2: PUSH AX 
18dd:0cf3: LES BX,[BP + -0xe] 
18dd:0cf6: PUSH word ptr ES:[BX] 
18dd:0cf9: MOV AX,[0x2e16] 
18dd:0cfc: ADD AX,0x3 
18dd:0cff: PUSH AX 
18dd:0d00: CALLF 0x1000:7387 
18dd:0d05: ADD SP,0x8 
18dd:0d08: ADD word ptr [BP + -0x8],AX 
18dd:0d0b: ADC word ptr [BP + -0x6],DX 
18dd:0d0e: PUSH word ptr [0x60a4] 
18dd:0d12: PUSH word ptr [0x60a2] 
18dd:0d16: MOV AX,word ptr [BP + -0xa] 
18dd:0d19: INC AX 
18dd:0d1a: PUSH AX 
18dd:0d1b: CALLF 0x1000:aad3 
18dd:0d20: ADD SP,0x6 
18dd:0d23: LES BX,[BP + -0xe] 
18dd:0d26: MOV word ptr ES:[BX + 0x4],DX 
18dd:0d2a: MOV word ptr ES:[BX + 0x2],AX 
18dd:0d2e: LES BX,[0x5e86] 
18dd:0d32: MOV DX,word ptr ES:[BX + 0x6] 
18dd:0d36: MOV AX,word ptr ES:[BX + 0x4] 
18dd:0d3a: LES BX,[BP + -0xe] 
18dd:0d3d: MOV word ptr ES:[BX + 0x8],DX 
18dd:0d41: MOV word ptr ES:[BX + 0x6],AX 
18dd:0d45: LES BX,[0x5e86] 
18dd:0d49: ADD word ptr ES:[BX + 0x4],0x2 
18dd:0d4e: ADD word ptr [BP + -0xe],0xa 
18dd:0d52: INC word ptr [BP + -0xa] 
18dd:0d55: MOV AX,word ptr [BP + -0xa] 
18dd:0d58: CMP AX,word ptr [0x5e66] 
18dd:0d5c: JGE 0x1000:9b31 
18dd:0d5e: JMP 0x1000:9a84 
18dd:0d61: MOV AX,[0x60b6] 
18dd:0d64: CMP AX,word ptr [0x5e9a] 
18dd:0d68: JNZ 0x1000:9b40 
18dd:0d6a: MOV word ptr [0x60b6],0xffff 
18dd:0d70: MOV word ptr [0x463c],0xffff 
18dd:0d76: MOV word ptr [0x3d56],0x0 
18dd:0d7c: MOV word ptr [0x3d54],0x1 
18dd:0d82: LES BX,[0x5e86] 
18dd:0d86: OR byte ptr ES:[BX + 0x9],0x10 
18dd:0d8b: MOV word ptr [0x60c6],0x1 
18dd:0d91: CALLF 0x1000:12a6 
18dd:0d96: CALLF 0x1000:bace 
18dd:0d9b: MOV SP,BP 
18dd:0d9d: POP BP 
18dd:0d9e: RETF 
