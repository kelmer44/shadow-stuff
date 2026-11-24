18dd:10cf: PUSH BP 
18dd:10d0: MOV BP,SP 
18dd:10d2: SUB SP,0x4 
18dd:10d5: PUSH CS 
18dd:10d6: CALL 0x1000:904f 
18dd:10d9: LES BX,[0x5e86] 
18dd:10dd: CMP byte ptr ES:[BX + 0x8],0x0 
18dd:10e2: JZ 0x1000:9ee2 
18dd:10e4: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:10e8: CBW 
18dd:10e9: PUSH AX 
18dd:10ea: PUSH CS 
18dd:10eb: CALL 0x1000:8e7c 
18dd:10ee: INC SP 
18dd:10ef: INC SP 
18dd:10f0: MOV word ptr [BP + -0x2],DX 
18dd:10f3: MOV word ptr [BP + -0x4],AX 
18dd:10f6: LES BX,[BP + -0x4] 
18dd:10f9: MOV word ptr ES:[BX + 0x1a],0x0 
18dd:10ff: MOV BX,AX 
18dd:1101: CMP byte ptr ES:[BX + 0xb],0xff 
18dd:1106: JZ 0x1000:9ee2 
18dd:1108: PUSH DX 
18dd:1109: PUSH AX 
18dd:110a: CALLF 0x1000:6a63 
18dd:110f: ADD SP,0x4 
18dd:1112: MOV SP,BP 
18dd:1114: POP BP 
18dd:1115: RETF 
