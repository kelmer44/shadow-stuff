18dd:0566: PUSH BP 
18dd:0567: MOV BP,SP 
18dd:0569: SUB SP,0x8 
18dd:056c: PUSH CS 
18dd:056d: CALL 0x1000:904f 
18dd:0570: PUSH CS 
18dd:0571: CALL 0x1000:9154 
18dd:0574: MOV word ptr [BP + -0x8],AX 
18dd:0577: PUSH CS 
18dd:0578: CALL 0x1000:91e8 
18dd:057b: MOV word ptr [BP + -0x6],AX 
18dd:057e: PUSH word ptr [BP + -0x8] 
18dd:0581: PUSH CS 
18dd:0582: CALL 0x1000:90f3 
18dd:0585: INC SP 
18dd:0586: INC SP 
18dd:0587: MOV word ptr [BP + -0x2],DX 
18dd:058a: MOV word ptr [BP + -0x4],AX 
18dd:058d: MOV AX,word ptr [BP + -0x6] 
18dd:0590: LES BX,[BP + -0x4] 
18dd:0593: SUB word ptr ES:[BX],AX 
18dd:0596: MOV SP,BP 
18dd:0598: POP BP 
18dd:0599: RETF 
