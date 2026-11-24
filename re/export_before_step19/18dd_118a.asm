18dd:118a: PUSH BP 
18dd:118b: MOV BP,SP 
18dd:118d: SUB SP,0x2 
18dd:1190: PUSH CS 
18dd:1191: CALL 0x1000:904f 
18dd:1194: PUSH CS 
18dd:1195: CALL 0x1000:8ffa 
18dd:1198: MOV AH,0x0 
18dd:119a: MOV word ptr [BP + -0x2],AX 
18dd:119d: CMP AX,0xff 
18dd:11a0: JNZ 0x1000:9f77 
18dd:11a2: MOV word ptr [BP + -0x2],0xffff 
18dd:11a7: MOV AX,word ptr [BP + -0x2] 
18dd:11aa: MOV [0x2dfa],AX 
18dd:11ad: MOV SP,BP 
18dd:11af: POP BP 
18dd:11b0: RETF 
