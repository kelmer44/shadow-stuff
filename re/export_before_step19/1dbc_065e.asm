1dbc:065e: PUSH BP 
1dbc:065f: MOV BP,SP 
1dbc:0661: SUB SP,0x6 
1dbc:0664: MOV word ptr [BP + -0x4],DS 
1dbc:0667: MOV word ptr [BP + -0x6],0x3286 
1dbc:066c: MOV word ptr [BP + -0x2],0x0 
1dbc:0671: JMP 0x1000:e25d 
1dbc:0673: LES BX,[BP + -0x6] 
1dbc:0676: CMP byte ptr ES:[BX],0x0 
1dbc:067a: JNZ 0x1000:e256 
1dbc:067c: MOV AX,word ptr ES:[BX + 0x2] 
1dbc:0680: OR AX,word ptr ES:[BX + 0x4] 
1dbc:0684: JZ 0x1000:e256 
1dbc:0686: PUSH word ptr ES:[BX + 0x4] 
1dbc:068a: PUSH word ptr ES:[BX + 0x2] 
1dbc:068e: CALLF 0x2000:3957 
1dbc:0693: ADD SP,0x4 
1dbc:0696: ADD word ptr [BP + -0x6],0x6 
1dbc:069a: INC word ptr [BP + -0x2] 
1dbc:069d: CMP word ptr [BP + -0x2],0x14 
1dbc:06a1: JL 0x1000:e233 
1dbc:06a3: PUSH CS 
1dbc:06a4: CALL 0x1000:e1a8 
1dbc:06a7: MOV SP,BP 
1dbc:06a9: POP BP 
1dbc:06aa: RETF 
