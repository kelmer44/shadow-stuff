168f:1cbf: PUSH BP 
168f:1cc0: MOV BP,SP 
168f:1cc2: SUB SP,0x4 
168f:1cc5: LES BX,[BP + 0x8] 
168f:1cc8: MOV AX,word ptr ES:[BX] 
168f:1ccb: MOV word ptr [BP + -0x4],AX 
168f:1cce: MOV AX,word ptr ES:[BX + 0x2] 
168f:1cd2: MOV word ptr [BP + -0x2],AX 
168f:1cd5: MOV AX,word ptr ES:[BX + 0x8] 
168f:1cd9: DEC AX 
168f:1cda: CMP AX,0x3 
168f:1cdd: JA 0x1000:8643 
168f:1cdf: MOV BX,AX 
168f:1ce1: SHL BX,0x1 
168f:1ce3: JMP word ptr CS:[BX + 0x1ce8] 
168f:1cf0: MOV AX,0x2 
168f:1cf3: PUSH AX 
168f:1cf4: PUSH CS 
168f:1cf5: CALL 0x1000:7052 
168f:1cf8: INC SP 
168f:1cf9: INC SP 
168f:1cfa: OR AX,AX 
168f:1cfc: JNZ 0x1000:8604 
168f:1cfe: LES BX,[BP + 0x8] 
168f:1d01: MOV AL,byte ptr ES:[BX + 0x15] 
168f:1d05: MOV AH,0x0 
168f:1d07: INC AX 
168f:1d08: INC AX 
168f:1d09: MOV DX,word ptr [0x5e42] 
168f:1d0d: SUB DX,AX 
168f:1d0f: MOV word ptr [BP + -0x4],DX 
168f:1d12: JMP 0x1000:8643 
168f:1d14: LES BX,[BP + 0x8] 
168f:1d17: MOV AL,byte ptr ES:[BX + 0x15] 
168f:1d1b: MOV AH,0x0 
168f:1d1d: ADD AX,word ptr [0x5e46] 
168f:1d21: INC AX 
168f:1d22: INC AX 
168f:1d23: MOV word ptr [BP + -0x4],AX 
168f:1d26: JMP 0x1000:8643 
168f:1d28: MOV AX,0x2 
168f:1d2b: PUSH AX 
168f:1d2c: PUSH CS 
168f:1d2d: CALL 0x1000:7052 
168f:1d30: INC SP 
168f:1d31: INC SP 
168f:1d32: OR AX,AX 
168f:1d34: JNZ 0x1000:8631 
168f:1d36: MOV AX,[0x5e44] 
168f:1d39: ADD AX,0xfffe 
168f:1d3c: MOV word ptr [BP + -0x2],AX 
168f:1d3f: JMP 0x1000:8643 
168f:1d41: LES BX,[BP + 0x8] 
168f:1d44: MOV AL,byte ptr ES:[BX + 0x16] 
168f:1d48: MOV AH,0x0 
168f:1d4a: ADD AX,word ptr [0x5e48] 
168f:1d4e: INC AX 
168f:1d4f: INC AX 
168f:1d50: MOV word ptr [BP + -0x2],AX 
168f:1d53: PUSH word ptr [BP + -0x2] 
168f:1d56: PUSH word ptr [BP + -0x4] 
168f:1d59: PUSH word ptr [BP + 0x6] 
168f:1d5c: CALLF 0x1000:ceb0 
168f:1d61: ADD SP,0x6 
168f:1d64: MOV SP,BP 
168f:1d66: POP BP 
168f:1d67: RETF 
