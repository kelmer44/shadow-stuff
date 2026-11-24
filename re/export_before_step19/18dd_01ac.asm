18dd:01ac: PUSH BP 
18dd:01ad: MOV BP,SP 
18dd:01af: SUB SP,0x2 
18dd:01b2: PUSH CS 
18dd:01b3: CALL 0x1000:8f24 
18dd:01b6: LES BX,[0x4216] 
18dd:01ba: MOV AX,word ptr ES:[BX] 
18dd:01bd: SHR AX,0x1 
18dd:01bf: MOV [0x2e02],AX 
18dd:01c2: MOV word ptr [BP + -0x2],0x0 
18dd:01c7: JMP 0x1000:8fa5 
18dd:01c9: PUSH word ptr [BP + -0x2] 
18dd:01cc: PUSH CS 
18dd:01cd: CALL 0x1000:8e8e 
18dd:01d0: INC SP 
18dd:01d1: INC SP 
18dd:01d2: INC word ptr [BP + -0x2] 
18dd:01d5: MOV AX,word ptr [BP + -0x2] 
18dd:01d8: CMP AX,word ptr [0x2e02] 
18dd:01dc: JC 0x1000:8f99 
18dd:01de: MOV byte ptr [0x3119],0x0 
18dd:01e3: PUSH CS 
18dd:01e4: CALL 0x1000:8ef5 
18dd:01e7: XOR AX,AX 
18dd:01e9: PUSH AX 
18dd:01ea: CALLF 0x1000:b259 
18dd:01ef: INC SP 
18dd:01f0: INC SP 
18dd:01f1: MOV SP,BP 
18dd:01f3: POP BP 
18dd:01f4: RETF 
