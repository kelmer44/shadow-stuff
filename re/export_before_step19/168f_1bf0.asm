168f:1bf0: PUSH BP 
168f:1bf1: MOV BP,SP 
168f:1bf3: SUB SP,0x4 
168f:1bf6: LES BX,[BP + 0x8] 
168f:1bf9: MOV AX,word ptr ES:[BX] 
168f:1bfc: MOV word ptr [BP + -0x4],AX 
168f:1bff: MOV AX,word ptr ES:[BX + 0x26] 
168f:1c03: MOV word ptr [BP + -0x2],AX 
168f:1c06: MOV AX,word ptr ES:[BX + 0x8] 
168f:1c0a: DEC AX 
168f:1c0b: CMP AX,0x3 
168f:1c0e: JBE 0x1000:8503 
168f:1c10: JMP 0x1000:859a 
168f:1c13: MOV BX,AX 
168f:1c15: SHL BX,0x1 
168f:1c17: JMP word ptr CS:[BX + 0x1c1c] 
168f:1c24: LES BX,[BP + 0x8] 
168f:1c27: MOV AX,word ptr ES:[BX + 0x24] 
168f:1c2b: MOV word ptr [BP + -0x4],AX 
168f:1c2e: JMP 0x1000:859a 
168f:1c31: LES BX,[BP + 0x8] 
168f:1c34: MOV AX,word ptr ES:[BX + 0x26] 
168f:1c38: CMP AX,word ptr ES:[BX + 0x2] 
168f:1c3c: JG 0x1000:859a 
168f:1c3e: MOV AX,word ptr ES:[BX + 0x2] 
168f:1c42: MOV DL,byte ptr ES:[BX + 0x16] 
168f:1c46: MOV DH,0x0 
168f:1c48: SUB AX,DX 
168f:1c4a: PUSH AX 
168f:1c4b: MOV AL,byte ptr ES:[BX + 0x15] 
168f:1c4f: MOV AH,0x0 
168f:1c51: ADD AX,word ptr [BP + -0x4] 
168f:1c54: PUSH AX 
168f:1c55: PUSH CS 
168f:1c56: CALL 0x1000:8419 
168f:1c59: ADD SP,0x4 
168f:1c5c: LES BX,[BP + 0x8] 
168f:1c5f: MOV DL,byte ptr ES:[BX + 0x16] 
168f:1c63: MOV DH,0x0 
168f:1c65: ADD AX,DX 
168f:1c67: INC AX 
168f:1c68: INC AX 
168f:1c69: MOV word ptr [BP + -0x2],AX 
168f:1c6c: JMP 0x1000:859a 
168f:1c6e: LES BX,[BP + 0x8] 
168f:1c71: MOV AX,word ptr ES:[BX + 0x26] 
168f:1c75: CMP AX,word ptr ES:[BX + 0x2] 
168f:1c79: JG 0x1000:859a 
168f:1c7b: MOV AX,word ptr ES:[BX + 0x2] 
168f:1c7f: MOV DL,byte ptr ES:[BX + 0x16] 
168f:1c83: MOV DH,0x0 
168f:1c85: SUB AX,DX 
168f:1c87: PUSH AX 
168f:1c88: MOV AL,byte ptr ES:[BX + 0x15] 
168f:1c8c: MOV AH,0x0 
168f:1c8e: MOV DX,word ptr [BP + -0x4] 
168f:1c91: SUB DX,AX 
168f:1c93: PUSH DX 
168f:1c94: PUSH CS 
168f:1c95: CALL 0x1000:8477 
168f:1c98: ADD SP,0x4 
168f:1c9b: LES BX,[BP + 0x8] 
168f:1c9e: MOV DL,byte ptr ES:[BX + 0x16] 
168f:1ca2: MOV DH,0x0 
168f:1ca4: ADD AX,DX 
168f:1ca6: INC AX 
168f:1ca7: MOV word ptr [BP + -0x2],AX 
168f:1caa: PUSH word ptr [BP + -0x2] 
168f:1cad: PUSH word ptr [BP + -0x4] 
168f:1cb0: PUSH word ptr [BP + 0x6] 
168f:1cb3: CALLF 0x1000:ceb0 
168f:1cb8: ADD SP,0x6 
168f:1cbb: MOV SP,BP 
168f:1cbd: POP BP 
168f:1cbe: RETF 
