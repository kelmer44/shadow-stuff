18dd:1597: PUSH BP 
18dd:1598: MOV BP,SP 
18dd:159a: SUB SP,0x2 
18dd:159d: PUSH CS 
18dd:159e: CALL 0x1000:904f 
18dd:15a1: LES BX,[0x5e86] 
18dd:15a5: LES BX,ES:[BX + 0x4] 
18dd:15a9: MOV AL,byte ptr ES:[BX + 0x2] 
18dd:15ad: MOV AH,0x0 
18dd:15af: MOV word ptr [BP + -0x2],AX 
18dd:15b2: LES BX,[0x5e86] 
18dd:15b6: INC word ptr ES:[BX + 0xc] 
18dd:15ba: MOV AX,word ptr ES:[BX + 0xc] 
18dd:15be: CMP AX,word ptr [BP + -0x2] 
18dd:15c1: JNC 0x1000:a399 
18dd:15c3: PUSH CS 
18dd:15c4: CALL 0x1000:9058 
18dd:15c7: JMP 0x1000:a3a8 
18dd:15c9: LES BX,[0x5e86] 
18dd:15cd: MOV word ptr ES:[BX + 0xc],0x0 
18dd:15d3: ADD word ptr ES:[BX + 0x4],0x3 
18dd:15d8: MOV SP,BP 
18dd:15da: POP BP 
18dd:15db: RETF 
