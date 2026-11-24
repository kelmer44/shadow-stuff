168f:00c9: PUSH BP 
168f:00ca: MOV BP,SP 
168f:00cc: SUB SP,0x6 
168f:00cf: MOV word ptr [BP + -0x4],DS 
168f:00d2: MOV word ptr [BP + -0x6],0x2e88 
168f:00d7: MOV word ptr [BP + -0x2],0x1 
168f:00dc: JMP 0x1000:69ec 
168f:00de: LES BX,[BP + -0x6] 
168f:00e1: MOV AL,byte ptr ES:[BX + 0xb] 
168f:00e5: CMP AL,byte ptr [BP + 0x6] 
168f:00e8: JNZ 0x1000:69e5 
168f:00ea: MOV byte ptr ES:[BX + 0xb],0xff 
168f:00ef: MOV word ptr ES:[BX + 0x1a],0x0 
168f:00f5: ADD word ptr [BP + -0x6],0x34 
168f:00f9: INC word ptr [BP + -0x2] 
168f:00fc: CMP word ptr [BP + -0x2],0xb 
168f:0100: JL 0x1000:69ce 
168f:0102: MOV SP,BP 
168f:0104: POP BP 
168f:0105: RETF 
