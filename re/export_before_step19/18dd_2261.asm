18dd:2261: PUSH BP 
18dd:2262: MOV BP,SP 
18dd:2264: SUB SP,0x4 
18dd:2267: CMP word ptr [0x3d50],0x0 
18dd:226c: JZ 0x1000:b041 
18dd:226e: JMP 0x1000:b0bb 
18dd:2271: LES BX,[0x5e86] 
18dd:2275: AND byte ptr ES:[BX + 0x9],0xbf 
18dd:227a: CMP word ptr [0x60d4],0xa 
18dd:227f: JNZ 0x1000:b07d 
18dd:2281: CMP word ptr [0x3d34],-0x1 
18dd:2286: JZ 0x1000:b06f 
18dd:2288: MOV AX,[0x3d34] 
18dd:228b: MOV DX,0x34 
18dd:228e: MUL DX 
18dd:2290: MOV BX,AX 
18dd:2292: ADD BX,0x2e54 
18dd:2296: MOV AX,DS 
18dd:2298: MOV ES,AX 
18dd:229a: MOV byte ptr ES:[BX + 0x32],0x1 
18dd:229f: MOV word ptr [0x3076],0x0 
18dd:22a5: MOV word ptr [0x3d5c],0x1 
18dd:22ab: JMP 0x1000:b0c1 
18dd:22ad: CMP word ptr [0x3d34],-0x1 
18dd:22b2: JZ 0x1000:b0c1 
18dd:22b4: PUSH word ptr [0x60d4] 
18dd:22b8: PUSH CS 
18dd:22b9: CALL 0x1000:8e7c 
18dd:22bc: INC SP 
18dd:22bd: INC SP 
18dd:22be: MOV word ptr [BP + -0x2],DX 
18dd:22c1: MOV word ptr [BP + -0x4],AX 
18dd:22c4: PUSH word ptr [0x3d34] 
18dd:22c8: PUSH DX 
18dd:22c9: PUSH AX 
18dd:22ca: CALLF 0x1000:7858 
18dd:22cf: ADD SP,0x6 
18dd:22d2: MOV AL,[0x60e6] 
18dd:22d5: LES BX,[BP + -0x4] 
18dd:22d8: MOV byte ptr ES:[BX + 0x14],AL 
18dd:22dc: MOV AX,[0x60d6] 
18dd:22df: MOV word ptr ES:[BX + 0xe],AX 
18dd:22e3: MOV word ptr [0x3d34],0xffff 
18dd:22e9: JMP 0x1000:b0c1 
18dd:22eb: MOV word ptr [0x60c6],0x1 
18dd:22f1: MOV SP,BP 
18dd:22f3: POP BP 
18dd:22f4: RETF 
