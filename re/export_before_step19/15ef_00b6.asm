15ef:00b6: PUSH BP 
15ef:00b7: MOV BP,SP 
15ef:00b9: SUB SP,0x18 
15ef:00bc: MOV word ptr [BP + -0x18],0x3567 
15ef:00c1: PUSH SS 
15ef:00c2: LEA AX,[BP + -0x8] 
15ef:00c5: PUSH AX 
15ef:00c6: PUSH SS 
15ef:00c7: LEA AX,[BP + -0x18] 
15ef:00ca: PUSH AX 
15ef:00cb: PUSH SS 
15ef:00cc: LEA AX,[BP + -0x18] 
15ef:00cf: PUSH AX 
15ef:00d0: CALLF 0x2000:79f1 
15ef:00d5: ADD SP,0xc 
15ef:00d8: MOV AX,0x8 
15ef:00db: PUSH AX 
15ef:00dc: PUSH DS 
15ef:00dd: MOV AX,0x2b44 
15ef:00e0: PUSH AX 
15ef:00e1: MOV DX,word ptr [BP + -0x8] 
15ef:00e4: MOV AX,0xa 
15ef:00e7: PUSH DX 
15ef:00e8: PUSH AX 
15ef:00e9: CALLF 0x2000:7b24 
15ef:00ee: ADD SP,0xa 
15ef:00f1: OR AX,AX 
15ef:00f3: JNZ 0x1000:5fe9 
15ef:00f5: MOV AL,0x1 
15ef:00f7: JMP 0x1000:5ffd 
15ef:00f9: MOV BX,word ptr [BP + -0x8] 
15ef:00fc: MOV ES,BX 
15ef:00fe: MOV BX,0xd 
15ef:0101: CMP byte ptr ES:[BX],0x51 
15ef:0105: JNZ 0x1000:5ffb 
15ef:0107: MOV AL,0x2 
15ef:0109: JMP 0x1000:5ffd 
15ef:010b: MOV AL,0x0 
15ef:010d: MOV SP,BP 
15ef:010f: POP BP 
15ef:0110: RETF 
