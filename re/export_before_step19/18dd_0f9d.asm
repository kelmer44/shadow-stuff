18dd:0f9d: PUSH BP 
18dd:0f9e: MOV BP,SP 
18dd:0fa0: SUB SP,0xa 
18dd:0fa3: PUSH CS 
18dd:0fa4: CALL 0x1000:904f 
18dd:0fa7: CMP word ptr [BP + 0x6],0x0 
18dd:0fab: JNZ 0x1000:9d88 
18dd:0fad: PUSH CS 
18dd:0fae: CALL 0x1000:8ffa 
18dd:0fb1: MOV AH,0x0 
18dd:0fb3: MOV word ptr [BP + -0x6],AX 
18dd:0fb6: JMP 0x1000:9d8f 
18dd:0fb8: PUSH CS 
18dd:0fb9: CALL 0x1000:902e 
18dd:0fbc: MOV word ptr [BP + -0x6],AX 
18dd:0fbf: PUSH CS 
18dd:0fc0: CALL 0x1000:9012 
18dd:0fc3: MOV word ptr [BP + -0x4],AX 
18dd:0fc6: PUSH CS 
18dd:0fc7: CALL 0x1000:8ffa 
18dd:0fca: MOV AH,0x0 
18dd:0fcc: MOV word ptr [BP + -0x2],AX 
18dd:0fcf: PUSH CS 
18dd:0fd0: CALL 0x1000:9d32 
18dd:0fd3: MOV word ptr [BP + -0x8],DX 
18dd:0fd6: MOV word ptr [BP + -0xa],AX 
18dd:0fd9: MOV AX,word ptr [BP + -0x6] 
18dd:0fdc: LES BX,[BP + -0xa] 
18dd:0fdf: MOV word ptr ES:[BX],AX 
18dd:0fe2: MOV byte ptr ES:[BX + 0x2],0x1 
18dd:0fe7: MOV AL,byte ptr [BP + 0x6] 
18dd:0fea: MOV byte ptr ES:[BX + 0x3],AL 
18dd:0fee: MOV AX,word ptr [BP + -0x4] 
18dd:0ff1: MOV word ptr ES:[BX + 0x4],AX 
18dd:0ff5: MOV AX,word ptr [BP + -0x2] 
18dd:0ff8: MOV word ptr ES:[BX + 0x6],AX 
18dd:0ffc: MOV SP,BP 
18dd:0ffe: POP BP 
18dd:0fff: RETF 
