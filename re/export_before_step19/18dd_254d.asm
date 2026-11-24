18dd:254d: PUSH BP 
18dd:254e: MOV BP,SP 
18dd:2550: SUB SP,0x2 
18dd:2553: MOV word ptr [BP + -0x2],0x1 
18dd:2558: JMP 0x1000:b336 
18dd:255a: PUSH word ptr [BP + -0x2] 
18dd:255d: PUSH CS 
18dd:255e: CALL 0x1000:b259 
18dd:2561: INC SP 
18dd:2562: INC SP 
18dd:2563: INC word ptr [BP + -0x2] 
18dd:2566: MOV AX,word ptr [BP + -0x2] 
18dd:2569: CMP AX,word ptr [0x2e02] 
18dd:256d: JC 0x1000:b32a 
18dd:256f: MOV SP,BP 
18dd:2571: POP BP 
18dd:2572: RETF 
