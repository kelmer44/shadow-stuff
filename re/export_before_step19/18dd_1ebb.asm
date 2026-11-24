18dd:1ebb: PUSH BP 
18dd:1ebc: MOV BP,SP 
18dd:1ebe: SUB SP,0x6 
18dd:1ec1: PUSH CS 
18dd:1ec2: CALL 0x1000:904f 
18dd:1ec5: PUSH CS 
18dd:1ec6: CALL 0x1000:8ffa 
18dd:1ec9: MOV AH,0x0 
18dd:1ecb: MOV word ptr [BP + -0x6],AX 
18dd:1ece: PUSH CS 
18dd:1ecf: CALL 0x1000:902e 
18dd:1ed2: MOV word ptr [BP + -0x4],AX 
18dd:1ed5: PUSH CS 
18dd:1ed6: CALL 0x1000:8ffa 
18dd:1ed9: MOV AH,0x0 
18dd:1edb: MOV word ptr [BP + -0x2],AX 
18dd:1ede: MOV word ptr [0x420e],0x0 
18dd:1ee4: PUSH AX 
18dd:1ee5: PUSH word ptr [BP + -0x4] 
18dd:1ee8: PUSH word ptr [BP + -0x6] 
18dd:1eeb: PUSH CS 
18dd:1eec: CALL 0x1000:abe8 
18dd:1eef: ADD SP,0x6 
18dd:1ef2: MOV SP,BP 
18dd:1ef4: POP BP 
18dd:1ef5: RETF 
