18dd:1ef6: PUSH BP 
18dd:1ef7: MOV BP,SP 
18dd:1ef9: SUB SP,0x2 
18dd:1efc: PUSH CS 
18dd:1efd: CALL 0x1000:904f 
18dd:1f00: PUSH CS 
18dd:1f01: CALL 0x1000:8ffa 
18dd:1f04: MOV AH,0x0 
18dd:1f06: MOV word ptr [BP + -0x2],AX 
18dd:1f09: PUSH AX 
18dd:1f0a: CALLF 0x1000:d751 
18dd:1f0f: INC SP 
18dd:1f10: INC SP 
18dd:1f11: MOV SP,BP 
18dd:1f13: POP BP 
18dd:1f14: RETF 
