18dd:04ca: PUSH BP 
18dd:04cb: MOV BP,SP 
18dd:04cd: SUB SP,0x8 
18dd:04d0: PUSH CS 
18dd:04d1: CALL 0x1000:904f 
18dd:04d4: PUSH CS 
18dd:04d5: CALL 0x1000:9154 
18dd:04d8: MOV word ptr [BP + -0x8],AX 
18dd:04db: PUSH CS 
18dd:04dc: CALL 0x1000:91e8 
18dd:04df: MOV word ptr [BP + -0x6],AX 
18dd:04e2: PUSH word ptr [BP + -0x8] 
18dd:04e5: PUSH CS 
18dd:04e6: CALL 0x1000:90f3 
18dd:04e9: INC SP 
18dd:04ea: INC SP 
18dd:04eb: MOV word ptr [BP + -0x2],DX 
18dd:04ee: MOV word ptr [BP + -0x4],AX 
18dd:04f1: MOV AX,word ptr [BP + -0x6] 
18dd:04f4: LES BX,[BP + -0x4] 
18dd:04f7: ADD word ptr ES:[BX],AX 
18dd:04fa: MOV SP,BP 
18dd:04fc: POP BP 
18dd:04fd: RETF 
