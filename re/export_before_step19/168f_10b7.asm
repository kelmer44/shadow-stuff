168f:10b7: PUSH BP 
168f:10b8: MOV BP,SP 
168f:10ba: LES BX,[BP + 0x6] 
168f:10bd: MOV AX,word ptr ES:[BX + 0x4] 
168f:10c1: CMP AX,word ptr [BP + 0xa] 
168f:10c4: JZ 0x1000:79ca 
168f:10c6: CMP word ptr ES:[BX + 0x6],0x2 
168f:10cb: JZ 0x1000:79ca 
168f:10cd: MOV AX,word ptr [BP + 0xa] 
168f:10d0: MOV word ptr ES:[BX + 0x4],AX 
168f:10d4: MOV word ptr ES:[BX + 0x6],0x1 
168f:10da: POP BP 
168f:10db: RETF 
