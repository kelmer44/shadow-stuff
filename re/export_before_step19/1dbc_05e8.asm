1dbc:05e8: PUSH BP 
1dbc:05e9: MOV BP,SP 
1dbc:05eb: SUB SP,0x6 
1dbc:05ee: MOV word ptr [BP + -0x4],DS 
1dbc:05f1: MOV word ptr [BP + -0x6],0x3286 
1dbc:05f6: MOV word ptr [BP + -0x2],0x0 
1dbc:05fb: JMP 0x1000:e214 
1dbc:05fd: LES BX,[BP + -0x6] 
1dbc:0600: CMP byte ptr ES:[BX],0x0 
1dbc:0604: JNZ 0x1000:e1f3 
1dbc:0606: MOV AX,word ptr ES:[BX + 0x2] 
1dbc:060a: OR AX,word ptr ES:[BX + 0x4] 
1dbc:060e: JZ 0x1000:e1f3 
1dbc:0610: MOV AL,byte ptr ES:[BX + 0x1] 
1dbc:0614: CBW 
1dbc:0615: PUSH AX 
1dbc:0616: PUSH word ptr [0x4230] 
1dbc:061a: PUSH word ptr [0x422e] 
1dbc:061e: CALLF 0x1000:6d00 
1dbc:0623: ADD SP,0x6 
1dbc:0626: LES BX,[BP + -0x6] 
1dbc:0629: MOV word ptr ES:[BX + 0x4],DX 
1dbc:062d: MOV word ptr ES:[BX + 0x2],AX 
1dbc:0631: JMP 0x1000:e20d 
1dbc:0633: LES BX,[BP + -0x6] 
1dbc:0636: MOV AL,byte ptr ES:[BX] 
1dbc:0639: CBW 
1dbc:063a: PUSH AX 
1dbc:063b: CALLF 0x1000:6cb6 
1dbc:0640: INC SP 
1dbc:0641: INC SP 
1dbc:0642: LES BX,[BP + -0x6] 
1dbc:0645: MOV word ptr ES:[BX + 0x4],DX 
1dbc:0649: MOV word ptr ES:[BX + 0x2],AX 
1dbc:064d: ADD word ptr [BP + -0x6],0x6 
1dbc:0651: INC word ptr [BP + -0x2] 
1dbc:0654: CMP word ptr [BP + -0x2],0x14 
1dbc:0658: JL 0x1000:e1bd 
1dbc:065a: MOV SP,BP 
1dbc:065c: POP BP 
1dbc:065d: RETF 
