18dd:0395: PUSH BP 
18dd:0396: MOV BP,SP 
18dd:0398: SUB SP,0x6 
18dd:039b: PUSH CS 
18dd:039c: CALL 0x1000:9154 
18dd:039f: MOV word ptr [BP + -0x6],AX 
18dd:03a2: PUSH AX 
18dd:03a3: PUSH CS 
18dd:03a4: CALL 0x1000:90f3 
18dd:03a7: INC SP 
18dd:03a8: INC SP 
18dd:03a9: MOV word ptr [BP + -0x2],DX 
18dd:03ac: MOV word ptr [BP + -0x4],AX 
18dd:03af: LES BX,[BP + -0x4] 
18dd:03b2: MOV AX,word ptr ES:[BX] 
18dd:03b5: MOV word ptr [BP + -0x6],AX 
18dd:03b8: MOV SP,BP 
18dd:03ba: POP BP 
18dd:03bb: RETF 
