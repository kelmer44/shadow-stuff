18dd:15dc: PUSH BP 
18dd:15dd: MOV BP,SP 
18dd:15df: SUB SP,0x4 
18dd:15e2: PUSH CS 
18dd:15e3: CALL 0x1000:904f 
18dd:15e6: PUSH CS 
18dd:15e7: CALL 0x1000:9012 
18dd:15ea: MOV word ptr [BP + -0x4],AX 
18dd:15ed: PUSH CS 
18dd:15ee: CALL 0x1000:8ffa 
18dd:15f1: MOV AH,0x0 
18dd:15f3: MOV word ptr [BP + -0x2],AX 
18dd:15f6: PUSH AX 
18dd:15f7: PUSH word ptr [BP + -0x4] 
18dd:15fa: LES BX,[0x5e86] 
18dd:15fe: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:1602: CBW 
18dd:1603: PUSH AX 
18dd:1604: CALLF 0x1000:87e4 
18dd:1609: ADD SP,0x6 
18dd:160c: MOV SP,BP 
18dd:160e: POP BP 
18dd:160f: RETF 
