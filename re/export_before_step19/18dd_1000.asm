18dd:1000: PUSH BP 
18dd:1001: MOV BP,SP 
18dd:1003: SUB SP,0x8 
18dd:1006: PUSH CS 
18dd:1007: CALL 0x1000:904f 
18dd:100a: PUSH CS 
18dd:100b: CALL 0x1000:8ffa 
18dd:100e: MOV AH,0x0 
18dd:1010: MOV word ptr [BP + -0x8],AX 
18dd:1013: MOV word ptr [BP + -0x2],DS 
18dd:1016: MOV word ptr [BP + -0x4],0x32fe 
18dd:101b: MOV word ptr [BP + -0x6],0x0 
18dd:1020: JMP 0x1000:9e10 
18dd:1022: LES BX,[BP + -0x4] 
18dd:1025: MOV AX,word ptr ES:[BX] 
18dd:1028: CMP AX,word ptr [BP + -0x8] 
18dd:102b: JNZ 0x1000:9e09 
18dd:102d: CMP byte ptr ES:[BX + 0x2],0x1 
18dd:1032: JNZ 0x1000:9e09 
18dd:1034: MOV byte ptr ES:[BX + 0x2],0x0 
18dd:1039: ADD word ptr [BP + -0x4],0x8 
18dd:103d: INC word ptr [BP + -0x6] 
18dd:1040: CMP word ptr [BP + -0x6],0x14 
18dd:1044: JL 0x1000:9df2 
18dd:1046: MOV SP,BP 
18dd:1048: POP BP 
18dd:1049: RETF 
