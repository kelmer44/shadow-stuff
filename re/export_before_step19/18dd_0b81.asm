18dd:0b81: PUSH BP 
18dd:0b82: MOV BP,SP 
18dd:0b84: SUB SP,0x2 
18dd:0b87: PUSH CS 
18dd:0b88: CALL 0x1000:904f 
18dd:0b8b: PUSH CS 
18dd:0b8c: CALL 0x1000:9012 
18dd:0b8f: MOV [0x2e1e],AX 
18dd:0b92: PUSH CS 
18dd:0b93: CALL 0x1000:8ffa 
18dd:0b96: MOV AH,0x0 
18dd:0b98: MOV [0x2e20],AX 
18dd:0b9b: MOV AX,[0x3d46] 
18dd:0b9e: MOV word ptr [BP + -0x2],AX 
18dd:0ba1: PUSH CS 
18dd:0ba2: CALL 0x1000:8ffa 
18dd:0ba5: MOV AH,0x0 
18dd:0ba7: MOV [0x3d46],AX 
18dd:0baa: CMP word ptr [BP + -0x2],0x0 
18dd:0bae: JZ 0x1000:998a 
18dd:0bb0: OR AX,AX 
18dd:0bb2: JNZ 0x1000:998a 
18dd:0bb4: MOV word ptr [0x3d38],0x1 
18dd:0bba: MOV SP,BP 
18dd:0bbc: POP BP 
18dd:0bbd: RETF 
