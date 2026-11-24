1d54:0645: PUSH BP 
1d54:0646: MOV BP,SP 
1d54:0648: SUB SP,0x2 
1d54:064b: LES BX,[BP + 0x6] 
1d54:064e: MOV AX,word ptr ES:[BX + 0x1a] 
1d54:0652: MOV word ptr [BP + -0x2],AX 
1d54:0655: MOV AX,word ptr [BP + 0xa] 
1d54:0658: SUB word ptr [BP + -0x2],AX 
1d54:065b: CMP word ptr [BP + -0x2],0x0 
1d54:065f: JGE 0x1000:dba6 
1d54:0661: MOV word ptr [BP + -0x2],0x0 
1d54:0666: MOV AX,word ptr [BP + -0x2] 
1d54:0669: LES BX,[BP + 0x6] 
1d54:066c: MOV word ptr ES:[BX + 0x1a],AX 
1d54:0670: MOV SP,BP 
1d54:0672: POP BP 
1d54:0673: RETF 
