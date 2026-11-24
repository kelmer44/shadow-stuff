18dd:0e93: PUSH BP 
18dd:0e94: MOV BP,SP 
18dd:0e96: SUB SP,0x8 
18dd:0e99: PUSH CS 
18dd:0e9a: CALL 0x1000:904f 
18dd:0e9d: PUSH CS 
18dd:0e9e: CALL 0x1000:8ffa 
18dd:0ea1: MOV AH,0x0 
18dd:0ea3: MOV word ptr [BP + -0x4],AX 
18dd:0ea6: MOV word ptr [BP + -0x6],DS 
18dd:0ea9: MOV word ptr [BP + -0x8],0x41a8 
18dd:0eae: LES BX,[BP + -0x8] 
18dd:0eb1: MOV word ptr ES:[BX],AX 
18dd:0eb4: ADD word ptr [BP + -0x8],0x2 
18dd:0eb8: MOV word ptr [BP + -0x2],0x0 
18dd:0ebd: JMP 0x1000:9cb0 
18dd:0ebf: PUSH CS 
18dd:0ec0: CALL 0x1000:9012 
18dd:0ec3: LES BX,[BP + -0x8] 
18dd:0ec6: MOV word ptr ES:[BX],AX 
18dd:0ec9: ADD word ptr [BP + -0x8],0x2 
18dd:0ecd: PUSH CS 
18dd:0ece: CALL 0x1000:8ffa 
18dd:0ed1: MOV AH,0x0 
18dd:0ed3: LES BX,[BP + -0x8] 
18dd:0ed6: MOV word ptr ES:[BX],AX 
18dd:0ed9: ADD word ptr [BP + -0x8],0x2 
18dd:0edd: INC word ptr [BP + -0x2] 
18dd:0ee0: MOV AX,word ptr [BP + -0x2] 
18dd:0ee3: CMP AX,word ptr [BP + -0x4] 
18dd:0ee6: JL 0x1000:9c8f 
18dd:0ee8: CALLF 0x1000:782a 
18dd:0eed: MOV SP,BP 
18dd:0eef: POP BP 
18dd:0ef0: RETF 
