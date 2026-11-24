168f:1b29: PUSH BP 
168f:1b2a: MOV BP,SP 
168f:1b2c: SUB SP,0xa 
168f:1b2f: MOV word ptr [BP + -0x8],DS 
168f:1b32: MOV word ptr [BP + -0xa],0x41aa 
168f:1b37: MOV word ptr [BP + -0x6],0x0 
168f:1b3c: JMP 0x1000:845b 
168f:1b3e: LES BX,[BP + -0xa] 
168f:1b41: MOV AX,word ptr ES:[BX] 
168f:1b44: MOV word ptr [BP + -0x4],AX 
168f:1b47: ADD word ptr [BP + -0xa],0x2 
168f:1b4b: MOV BX,word ptr [BP + -0xa] 
168f:1b4e: MOV AX,word ptr ES:[BX] 
168f:1b51: MOV word ptr [BP + -0x2],AX 
168f:1b54: ADD word ptr [BP + -0xa],0x2 
168f:1b58: MOV AX,word ptr [BP + -0x4] 
168f:1b5b: CMP AX,word ptr [BP + 0x6] 
168f:1b5e: JLE 0x1000:8458 
168f:1b60: MOV AX,word ptr [BP + -0x2] 
168f:1b63: CMP AX,word ptr [BP + 0x8] 
168f:1b66: JGE 0x1000:8464 
168f:1b68: INC word ptr [BP + -0x6] 
168f:1b6b: MOV AX,word ptr [BP + -0x6] 
168f:1b6e: CMP AX,word ptr [0x2e04] 
168f:1b72: JC 0x1000:842e 
168f:1b74: CMP word ptr [BP + -0x2],0xc7 
168f:1b79: JL 0x1000:8470 
168f:1b7b: MOV word ptr [BP + -0x2],0xbe 
168f:1b80: MOV AX,word ptr [BP + -0x2] 
168f:1b83: MOV SP,BP 
168f:1b85: POP BP 
168f:1b86: RETF 
