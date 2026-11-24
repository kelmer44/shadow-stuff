18dd:0ef1: PUSH BP 
18dd:0ef2: MOV BP,SP 
18dd:0ef4: SUB SP,0x8 
18dd:0ef7: PUSH CS 
18dd:0ef8: CALL 0x1000:904f 
18dd:0efb: PUSH CS 
18dd:0efc: CALL 0x1000:8ffa 
18dd:0eff: MOV AH,0x0 
18dd:0f01: MOV word ptr [BP + -0x2],AX 
18dd:0f04: MOV word ptr [BP + -0x6],DS 
18dd:0f07: MOV word ptr [BP + -0x8],0x3090 
18dd:0f0c: MOV word ptr [BP + -0x4],0x0 
18dd:0f11: JMP 0x1000:9d20 
18dd:0f13: PUSH CS 
18dd:0f14: CALL 0x1000:8ffa 
18dd:0f17: LES BX,[BP + -0x8] 
18dd:0f1a: MOV byte ptr ES:[BX],AL 
18dd:0f1d: PUSH CS 
18dd:0f1e: CALL 0x1000:8ffa 
18dd:0f21: LES BX,[BP + -0x8] 
18dd:0f24: MOV byte ptr ES:[BX + 0x1],AL 
18dd:0f28: PUSH CS 
18dd:0f29: CALL 0x1000:8ffa 
18dd:0f2c: LES BX,[BP + -0x8] 
18dd:0f2f: MOV byte ptr ES:[BX + 0x2],AL 
18dd:0f33: PUSH CS 
18dd:0f34: CALL 0x1000:9012 
18dd:0f37: LES BX,[BP + -0x8] 
18dd:0f3a: MOV word ptr ES:[BX + 0x4],AX 
18dd:0f3e: PUSH CS 
18dd:0f3f: CALL 0x1000:9012 
18dd:0f42: LES BX,[BP + -0x8] 
18dd:0f45: MOV word ptr ES:[BX + 0x6],AX 
18dd:0f49: ADD word ptr [BP + -0x8],0x8 
18dd:0f4d: INC word ptr [BP + -0x4] 
18dd:0f50: MOV AX,word ptr [BP + -0x4] 
18dd:0f53: CMP AX,word ptr [BP + -0x2] 
18dd:0f56: JL 0x1000:9ce3 
18dd:0f58: MOV AX,word ptr [BP + -0x2] 
18dd:0f5b: MOV [0x2dfc],AX 
18dd:0f5e: MOV SP,BP 
18dd:0f60: POP BP 
18dd:0f61: RETF 
