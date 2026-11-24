18dd:20c8: PUSH BP 
18dd:20c9: MOV BP,SP 
18dd:20cb: SUB SP,0x6 
18dd:20ce: LES BX,[0x5e86] 
18dd:20d2: MOV AX,word ptr ES:[BX + 0xa] 
18dd:20d6: MOV word ptr [BP + -0x2],AX 
18dd:20d9: MOV DX,0x16 
18dd:20dc: MUL DX 
18dd:20de: MOV BX,AX 
18dd:20e0: ADD BX,0x3110 
18dd:20e4: MOV AX,DS 
18dd:20e6: MOV ES,AX 
18dd:20e8: MOV word ptr [BP + -0x4],ES 
18dd:20eb: MOV word ptr [BP + -0x6],BX 
18dd:20ee: TEST byte ptr ES:[BX + 0x9],0x8 
18dd:20f3: JZ 0x1000:aeeb 
18dd:20f5: MOV AX,word ptr ES:[BX + 0xa] 
18dd:20f9: CMP AX,word ptr [0x5eea] 
18dd:20fd: JNZ 0x1000:aeeb 
18dd:20ff: AND byte ptr ES:[BX + 0x9],0xf7 
18dd:2104: MOV word ptr ES:[BX + 0xa],0x0 
18dd:210a: LES BX,[0x5e86] 
18dd:210e: AND byte ptr ES:[BX + 0x9],0xf7 
18dd:2113: MOV word ptr ES:[BX + 0xa],0x0 
18dd:2119: JMP 0x1000:aef1 
18dd:211b: MOV word ptr [0x60c6],0x1 
18dd:2121: MOV SP,BP 
18dd:2123: POP BP 
18dd:2124: RETF 
