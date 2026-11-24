18dd:0125: PUSH BP 
18dd:0126: MOV BP,SP 
18dd:0128: SUB SP,0x6 
18dd:012b: MOV word ptr [BP + -0x4],DS 
18dd:012e: MOV word ptr [BP + -0x6],0x2e88 
18dd:0133: MOV word ptr [BP + -0x2],0x1 
18dd:0138: JMP 0x1000:8f1a 
18dd:013a: LES BX,[BP + -0x6] 
18dd:013d: MOV word ptr ES:[BX + 0x1a],0x0 
18dd:0143: ADD word ptr [BP + -0x6],0x34 
18dd:0147: INC word ptr [BP + -0x2] 
18dd:014a: CMP word ptr [BP + -0x2],0xb 
18dd:014e: JL 0x1000:8f0a 
18dd:0150: MOV SP,BP 
18dd:0152: POP BP 
18dd:0153: RETF 
