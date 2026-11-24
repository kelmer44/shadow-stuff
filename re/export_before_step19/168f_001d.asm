168f:001d: PUSH BP 
168f:001e: MOV BP,SP 
168f:0020: SUB SP,0x2 
168f:0023: LES BX,[BP + 0x6] 
168f:0026: MOV AX,word ptr ES:[BX] 
168f:0029: MOV word ptr [BP + -0x2],AX 
168f:002c: LES BX,[BP + 0xa] 
168f:002f: MOV AX,word ptr ES:[BX] 
168f:0032: LES BX,[BP + 0x6] 
168f:0035: MOV word ptr ES:[BX],AX 
168f:0038: MOV AX,word ptr [BP + -0x2] 
168f:003b: LES BX,[BP + 0xa] 
168f:003e: MOV word ptr ES:[BX],AX 
168f:0041: MOV SP,BP 
168f:0043: POP BP 
168f:0044: RETF 
