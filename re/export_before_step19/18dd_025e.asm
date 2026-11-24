18dd:025e: PUSH BP 
18dd:025f: MOV BP,SP 
18dd:0261: SUB SP,0x2 
18dd:0264: LES BX,[0x5e86] 
18dd:0268: LES BX,ES:[BX + 0x4] 
18dd:026c: MOV AX,word ptr ES:[BX] 
18dd:026f: MOV word ptr [BP + -0x2],AX 
18dd:0272: LES BX,[0x5e86] 
18dd:0276: ADD word ptr ES:[BX + 0x4],0x2 
18dd:027b: MOV SP,BP 
18dd:027d: POP BP 
18dd:027e: RETF 
