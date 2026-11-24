168f:108c: PUSH BP 
168f:108d: MOV BP,SP 
168f:108f: LES BX,[BP + 0x6] 
168f:1092: MOV AX,word ptr ES:[BX + 0x8] 
168f:1096: CMP AX,word ptr [BP + 0xa] 
168f:1099: JZ 0x1000:79a5 
168f:109b: CMP word ptr [BP + 0xa],0x0 
168f:109f: JZ 0x1000:79a5 
168f:10a1: CMP word ptr ES:[BX + 0x6],0x2 
168f:10a6: JZ 0x1000:79a5 
168f:10a8: MOV AX,word ptr [BP + 0xa] 
168f:10ab: MOV word ptr ES:[BX + 0x8],AX 
168f:10af: MOV word ptr ES:[BX + 0x6],0x1 
168f:10b5: POP BP 
168f:10b6: RETF 
