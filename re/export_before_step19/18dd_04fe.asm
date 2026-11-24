18dd:04fe: PUSH BP 
18dd:04ff: MOV BP,SP 
18dd:0501: SUB SP,0x8 
18dd:0504: PUSH CS 
18dd:0505: CALL 0x1000:904f 
18dd:0508: PUSH CS 
18dd:0509: CALL 0x1000:9154 
18dd:050c: MOV word ptr [BP + -0x8],AX 
18dd:050f: PUSH CS 
18dd:0510: CALL 0x1000:91e8 
18dd:0513: MOV word ptr [BP + -0x6],AX 
18dd:0516: PUSH word ptr [BP + -0x8] 
18dd:0519: PUSH CS 
18dd:051a: CALL 0x1000:90f3 
18dd:051d: INC SP 
18dd:051e: INC SP 
18dd:051f: MOV word ptr [BP + -0x2],DX 
18dd:0522: MOV word ptr [BP + -0x4],AX 
18dd:0525: MOV AX,word ptr [BP + -0x6] 
18dd:0528: LES BX,[BP + -0x4] 
18dd:052b: OR word ptr ES:[BX],AX 
18dd:052e: MOV SP,BP 
18dd:0530: POP BP 
18dd:0531: RETF 
