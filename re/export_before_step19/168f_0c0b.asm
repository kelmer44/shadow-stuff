168f:0c0b: PUSH BP 
168f:0c0c: MOV BP,SP 
168f:0c0e: SUB SP,0x4 
168f:0c11: MOV AX,word ptr [BP + 0x6] 
168f:0c14: MOV BX,0xa 
168f:0c17: CWD 
168f:0c18: IDIV BX 
168f:0c1a: ADD AX,0x30 
168f:0c1d: MOV word ptr [BP + -0x4],AX 
168f:0c20: MOV AX,word ptr [BP + 0x6] 
168f:0c23: CWD 
168f:0c24: IDIV BX 
168f:0c26: ADD DX,0x30 
168f:0c29: MOV word ptr [BP + -0x2],DX 
168f:0c2c: MOV AL,byte ptr [BP + -0x4] 
168f:0c2f: LES BX,[0x422e] 
168f:0c33: MOV byte ptr ES:[BX + 0x1],AL 
168f:0c37: MOV AL,byte ptr [BP + -0x2] 
168f:0c3a: MOV byte ptr ES:[BX + 0x2],AL 
168f:0c3e: MOV AL,byte ptr [BP + -0x4] 
168f:0c41: LES BX,[0x4232] 
168f:0c45: MOV byte ptr ES:[BX + 0x1],AL 
168f:0c49: MOV AL,byte ptr [BP + -0x2] 
168f:0c4c: MOV byte ptr ES:[BX + 0x2],AL 
168f:0c50: MOV AL,byte ptr [BP + -0x4] 
168f:0c53: LES BX,[0x4236] 
168f:0c57: MOV byte ptr ES:[BX + 0x1],AL 
168f:0c5b: MOV AL,byte ptr [BP + -0x2] 
168f:0c5e: MOV byte ptr ES:[BX + 0x2],AL 
168f:0c62: MOV SP,BP 
168f:0c64: POP BP 
168f:0c65: RETF 
