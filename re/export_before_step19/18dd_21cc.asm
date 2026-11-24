18dd:21cc: PUSH BP 
18dd:21cd: MOV BP,SP 
18dd:21cf: SUB SP,0x8 
18dd:21d2: LES BX,[0x5e86] 
18dd:21d6: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:21da: CBW 
18dd:21db: PUSH AX 
18dd:21dc: PUSH CS 
18dd:21dd: CALL 0x1000:8e7c 
18dd:21e0: INC SP 
18dd:21e1: INC SP 
18dd:21e2: MOV word ptr [BP + -0x2],DX 
18dd:21e5: MOV word ptr [BP + -0x4],AX 
18dd:21e8: LES BX,[BP + -0x4] 
18dd:21eb: TEST word ptr ES:[BX + 0x22],0x3 
18dd:21f1: JZ 0x1000:afcc 
18dd:21f3: MOV BX,AX 
18dd:21f5: CMP word ptr ES:[BX + 0x1a],0x0 
18dd:21fa: JNZ 0x1000:afe8 
18dd:21fc: LES BX,[0x5e86] 
18dd:2200: AND byte ptr ES:[BX + 0x9],0xfe 
18dd:2205: XOR AX,AX 
18dd:2207: PUSH AX 
18dd:2208: PUSH word ptr [BP + -0x2] 
18dd:220b: PUSH word ptr [BP + -0x4] 
18dd:220e: CALLF 0x1000:7858 
18dd:2213: ADD SP,0x6 
18dd:2216: JMP 0x1000:afee 
18dd:2218: MOV word ptr [0x60c6],0x1 
18dd:221e: CMP word ptr [0x3d44],0x0 
18dd:2223: JZ 0x1000:b005 
18dd:2225: MOV AX,0x8 
18dd:2228: PUSH AX 
18dd:2229: PUSH CS 
18dd:222a: CALL 0x1000:90f3 
18dd:222d: INC SP 
18dd:222e: INC SP 
18dd:222f: MOV word ptr [BP + -0x6],DX 
18dd:2232: MOV word ptr [BP + -0x8],AX 
18dd:2235: MOV SP,BP 
18dd:2237: POP BP 
18dd:2238: RETF 
