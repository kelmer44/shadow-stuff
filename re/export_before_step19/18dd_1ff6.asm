18dd:1ff6: PUSH BP 
18dd:1ff7: MOV BP,SP 
18dd:1ff9: SUB SP,0x8 
18dd:1ffc: PUSH CS 
18dd:1ffd: CALL 0x1000:904f 
18dd:2000: PUSH CS 
18dd:2001: CALL 0x1000:902e 
18dd:2004: MOV word ptr [BP + -0x4],AX 
18dd:2007: PUSH CS 
18dd:2008: CALL 0x1000:8ffa 
18dd:200b: MOV AH,0x0 
18dd:200d: MOV word ptr [BP + -0x2],AX 
18dd:2010: LES BX,[0x5e86] 
18dd:2014: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:2018: CBW 
18dd:2019: PUSH AX 
18dd:201a: PUSH CS 
18dd:201b: CALL 0x1000:8e7c 
18dd:201e: INC SP 
18dd:201f: INC SP 
18dd:2020: MOV word ptr [BP + -0x6],DX 
18dd:2023: MOV word ptr [BP + -0x8],AX 
18dd:2026: LES BX,[BP + -0x8] 
18dd:2029: MOV AL,byte ptr ES:[BX + 0x1c] 
18dd:202d: MOV AH,0x0 
18dd:202f: PUSH AX 
18dd:2030: PUSH word ptr [BP + -0x4] 
18dd:2033: LES BX,[0x5e86] 
18dd:2037: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:203b: CBW 
18dd:203c: PUSH AX 
18dd:203d: PUSH CS 
18dd:203e: CALL 0x1000:ab19 
18dd:2041: ADD SP,0x6 
18dd:2044: MOV AX,word ptr [BP + -0x2] 
18dd:2047: MOV [0x60e8],AX 
18dd:204a: MOV SP,BP 
18dd:204c: POP BP 
18dd:204d: RETF 
