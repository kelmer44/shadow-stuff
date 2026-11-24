1617:00b7: PUSH BP 
1617:00b8: MOV BP,SP 
1617:00ba: SUB SP,0xc 
1617:00bd: LES BX,[BP + 0x8] 
1617:00c0: MOV word ptr [BP + -0x2],ES 
1617:00c3: MOV word ptr [BP + -0x4],BX 
1617:00c6: MOV AX,word ptr [BP + 0x6] 
1617:00c9: SHL AX,0x1 
1617:00cb: SHL AX,0x1 
1617:00cd: ADD BX,AX 
1617:00cf: MOV DX,word ptr ES:[BX + 0x2] 
1617:00d3: MOV AX,word ptr ES:[BX] 
1617:00d6: MOV word ptr [BP + -0x6],DX 
1617:00d9: MOV word ptr [BP + -0x8],AX 
1617:00dc: MOV BX,word ptr [BP + -0x4] 
1617:00df: MOV word ptr [BP + -0xa],ES 
1617:00e2: MOV word ptr [BP + -0xc],BX 
1617:00e5: MOV DX,word ptr [BP + -0xa] 
1617:00e8: MOV AX,BX 
1617:00ea: MOV CX,word ptr [BP + -0x6] 
1617:00ed: MOV BX,word ptr [BP + -0x8] 
1617:00f0: CALLF 0x1000:0395 
1617:00f5: XOR CX,CX 
1617:00f7: MOV BX,0x1 
1617:00fa: CALLF 0x1000:0395 
1617:00ff: MOV SP,BP 
1617:0101: POP BP 
1617:0102: RETF 
