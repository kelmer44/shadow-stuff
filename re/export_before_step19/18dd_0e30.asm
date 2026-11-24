18dd:0e30: PUSH BP 
18dd:0e31: MOV BP,SP 
18dd:0e33: SUB SP,0xa 
18dd:0e36: PUSH CS 
18dd:0e37: CALL 0x1000:904f 
18dd:0e3a: LES BX,[0x5e86] 
18dd:0e3e: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:0e42: CBW 
18dd:0e43: PUSH AX 
18dd:0e44: PUSH CS 
18dd:0e45: CALL 0x1000:8e7c 
18dd:0e48: INC SP 
18dd:0e49: INC SP 
18dd:0e4a: MOV word ptr [BP + -0x8],DX 
18dd:0e4d: MOV word ptr [BP + -0xa],AX 
18dd:0e50: MOV word ptr [BP + -0x4],DS 
18dd:0e53: MOV word ptr [BP + -0x6],0x2e54 
18dd:0e58: LES BX,[BP + -0x6] 
18dd:0e5b: PUSH word ptr ES:[BX + 0x2] 
18dd:0e5f: PUSH word ptr ES:[BX] 
18dd:0e62: LES BX,[BP + -0xa] 
18dd:0e65: PUSH word ptr ES:[BX + 0x2] 
18dd:0e69: MOV BX,AX 
18dd:0e6b: PUSH word ptr ES:[BX] 
18dd:0e6e: CALLF 0x1000:79cc 
18dd:0e73: ADD SP,0x8 
18dd:0e76: MOV word ptr [BP + -0x2],AX 
18dd:0e79: LES BX,[BP + -0xa] 
18dd:0e7c: MOV word ptr ES:[BX + 0x6],0x0 
18dd:0e82: PUSH AX 
18dd:0e83: PUSH word ptr [BP + -0x8] 
18dd:0e86: PUSH BX 
18dd:0e87: CALLF 0x1000:797c 
18dd:0e8c: ADD SP,0x6 
18dd:0e8f: MOV SP,BP 
18dd:0e91: POP BP 
18dd:0e92: RETF 
