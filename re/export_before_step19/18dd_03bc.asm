18dd:03bc: PUSH BP 
18dd:03bd: MOV BP,SP 
18dd:03bf: SUB SP,0x2 
18dd:03c2: LES BX,[0x5e86] 
18dd:03c6: MOV DX,word ptr ES:[BX + 0x6] 
18dd:03ca: MOV AX,word ptr ES:[BX + 0x4] 
18dd:03ce: INC word ptr ES:[BX + 0x4] 
18dd:03d2: MOV BX,AX 
18dd:03d4: MOV ES,DX 
18dd:03d6: CMP byte ptr ES:[BX],0xc 
18dd:03da: JNZ 0x1000:91ca 
18dd:03dc: LES BX,[0x5e86] 
18dd:03e0: MOV DX,word ptr ES:[BX + 0x6] 
18dd:03e4: MOV AX,word ptr ES:[BX + 0x4] 
18dd:03e8: INC word ptr ES:[BX + 0x4] 
18dd:03ec: MOV BX,AX 
18dd:03ee: MOV ES,DX 
18dd:03f0: MOV AL,byte ptr ES:[BX] 
18dd:03f3: MOV AH,0x0 
18dd:03f5: MOV word ptr [BP + -0x2],AX 
18dd:03f8: JMP 0x1000:91e1 
18dd:03fa: LES BX,[0x5e86] 
18dd:03fe: LES BX,ES:[BX + 0x4] 
18dd:0402: MOV AX,word ptr ES:[BX] 
18dd:0405: MOV word ptr [BP + -0x2],AX 
18dd:0408: LES BX,[0x5e86] 
18dd:040c: ADD word ptr ES:[BX + 0x4],0x2 
18dd:0411: MOV AX,word ptr [BP + -0x2] 
18dd:0414: MOV SP,BP 
18dd:0416: POP BP 
18dd:0417: RETF 
