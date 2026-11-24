18dd:1e18: PUSH BP 
18dd:1e19: MOV BP,SP 
18dd:1e1b: SUB SP,0x4 
18dd:1e1e: PUSH word ptr [BP + 0x6] 
18dd:1e21: PUSH CS 
18dd:1e22: CALL 0x1000:8e7c 
18dd:1e25: INC SP 
18dd:1e26: INC SP 
18dd:1e27: MOV word ptr [BP + -0x2],DX 
18dd:1e2a: MOV word ptr [BP + -0x4],AX 
18dd:1e2d: LES BX,[BP + -0x4] 
18dd:1e30: MOV AL,byte ptr ES:[BX + 0x1c] 
18dd:1e34: MOV AH,0x0 
18dd:1e36: PUSH AX 
18dd:1e37: PUSH word ptr [BP + 0x8] 
18dd:1e3a: PUSH word ptr [BP + 0x6] 
18dd:1e3d: PUSH CS 
18dd:1e3e: CALL 0x1000:ab19 
18dd:1e41: ADD SP,0x6 
18dd:1e44: CMP word ptr [BP + 0xa],0xff 
18dd:1e49: JZ 0x1000:ac4e 
18dd:1e4b: LES BX,[BP + -0x4] 
18dd:1e4e: MOV AX,word ptr ES:[BX + 0xc] 
18dd:1e52: MOV [0x3d34],AX 
18dd:1e55: MOV AL,byte ptr ES:[BX + 0x14] 
18dd:1e59: CBW 
18dd:1e5a: MOV [0x60e6],AX 
18dd:1e5d: MOV AX,word ptr ES:[BX + 0xe] 
18dd:1e61: MOV [0x60d6],AX 
18dd:1e64: PUSH word ptr [BP + 0xa] 
18dd:1e67: PUSH word ptr [BP + -0x2] 
18dd:1e6a: PUSH BX 
18dd:1e6b: CALLF 0x1000:7858 
18dd:1e70: ADD SP,0x6 
18dd:1e73: LES BX,[BP + -0x4] 
18dd:1e76: MOV word ptr ES:[BX + 0x6],0x2 
18dd:1e7c: JMP 0x1000:ac54 
18dd:1e7e: MOV word ptr [0x3d34],0xffff 
18dd:1e84: LES BX,[0x5e86] 
18dd:1e88: OR byte ptr ES:[BX + 0x9],0x40 
18dd:1e8d: MOV word ptr [0x60c6],0x1 
18dd:1e93: MOV SP,BP 
18dd:1e95: POP BP 
18dd:1e96: RETF 
