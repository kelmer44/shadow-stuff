25ae:0209: PUSH BP 
25ae:020a: MOV BP,SP 
25ae:020c: SUB SP,0x4 
25ae:020f: MOV AX,word ptr [BP + 0x6] 
25ae:0212: OR AX,word ptr [BP + 0x8] 
25ae:0215: JNZ 0x2000:5cfe 
25ae:0217: XOR DX,DX 
25ae:0219: XOR AX,AX 
25ae:021b: JMP 0x2000:5df4 
25ae:021e: MOV DX,word ptr [BP + 0x8] 
25ae:0221: MOV AX,word ptr [BP + 0x6] 
25ae:0224: ADD AX,0x17 
25ae:0227: ADC DX,0x0 
25ae:022a: AND AX,0xfff0 
25ae:022d: AND DX,0xffff 
25ae:0231: MOV word ptr [BP + 0x8],DX 
25ae:0234: MOV word ptr [BP + 0x6],AX 
25ae:0237: XOR CX,CX 
25ae:0239: XOR BX,BX 
25ae:023b: MOV DX,word ptr [0x5af2] 
25ae:023f: MOV AX,[0x5af0] 
25ae:0242: CALLF 0x1000:03f0 
25ae:0247: JNZ 0x2000:5d38 
25ae:0249: PUSH word ptr [BP + 0x8] 
25ae:024c: PUSH word ptr [BP + 0x6] 
25ae:024f: PUSH CS 
25ae:0250: CALL 0x2000:5c83 
25ae:0253: POP CX 
25ae:0254: POP CX 
25ae:0255: JMP 0x2000:5df4 
25ae:0258: MOV DX,word ptr [0x5afa] 
25ae:025c: MOV AX,[0x5af8] 
25ae:025f: MOV word ptr [BP + -0x2],DX 
25ae:0262: MOV word ptr [BP + -0x4],AX 
25ae:0265: XOR CX,CX 
25ae:0267: XOR BX,BX 
25ae:0269: CALLF 0x1000:03f0 
25ae:026e: JNZ 0x2000:5d53 
25ae:0270: JMP 0x2000:5de6 
25ae:0273: LES BX,[BP + -0x4] 
25ae:0276: MOV DX,word ptr ES:[BX + 0x2] 
25ae:027a: MOV AX,word ptr ES:[BX] 
25ae:027d: MOV CX,word ptr [BP + 0x8] 
25ae:0280: MOV BX,word ptr [BP + 0x6] 
25ae:0283: ADD BX,0x30 
25ae:0286: ADC CX,0x0 
25ae:0289: CMP DX,CX 
25ae:028b: JC 0x2000:5d88 
25ae:028d: JNZ 0x2000:5d73 
25ae:028f: CMP AX,BX 
25ae:0291: JC 0x2000:5d88 
25ae:0293: PUSH word ptr [BP + 0x8] 
25ae:0296: PUSH word ptr [BP + 0x6] 
25ae:0299: PUSH word ptr [BP + -0x2] 
25ae:029c: PUSH word ptr [BP + -0x4] 
25ae:029f: PUSH CS 
25ae:02a0: CALL 0x2000:5b65 
25ae:02a3: ADD SP,0x8 
25ae:02a6: JMP 0x2000:5df4 
25ae:02a8: LES BX,[BP + -0x4] 
25ae:02ab: MOV DX,word ptr ES:[BX + 0x2] 
25ae:02af: MOV AX,word ptr ES:[BX] 
25ae:02b2: CMP DX,word ptr [BP + 0x8] 
25ae:02b5: JC 0x2000:5dc1 
25ae:02b7: JNZ 0x2000:5d9e 
25ae:02b9: CMP AX,word ptr [BP + 0x6] 
25ae:02bc: JC 0x2000:5dc1 
25ae:02be: PUSH word ptr [BP + -0x2] 
25ae:02c1: PUSH word ptr [BP + -0x4] 
25ae:02c4: PUSH CS 
25ae:02c5: CALL 0x2000:5afd 
25ae:02c8: POP CX 
25ae:02c9: POP CX 
25ae:02ca: LES BX,[BP + -0x4] 
25ae:02cd: ADD word ptr ES:[BX],0x1 
25ae:02d1: ADC word ptr ES:[BX + 0x2],0x0 
25ae:02d6: MOV DX,word ptr [BP + -0x2] 
25ae:02d9: MOV AX,word ptr [BP + -0x4] 
25ae:02dc: ADD AX,0x8 
25ae:02df: JMP 0x2000:5df4 
25ae:02e1: LES BX,[BP + -0x4] 
25ae:02e4: LES BX,ES:[BX + 0xc] 
25ae:02e8: MOV word ptr [BP + -0x2],ES 
25ae:02eb: MOV word ptr [BP + -0x4],BX 
25ae:02ee: MOV CX,word ptr [0x5afa] 
25ae:02f2: MOV BX,word ptr [0x5af8] 
25ae:02f6: MOV DX,word ptr [BP + -0x2] 
25ae:02f9: MOV AX,word ptr [BP + -0x4] 
25ae:02fc: CALLF 0x1000:03f0 
25ae:0301: JZ 0x2000:5de6 
25ae:0303: JMP 0x2000:5d53 
25ae:0306: PUSH word ptr [BP + 0x8] 
25ae:0309: PUSH word ptr [BP + 0x6] 
25ae:030c: PUSH CS 
25ae:030d: CALL 0x2000:5c15 
25ae:0310: POP CX 
25ae:0311: POP CX 
25ae:0312: JMP 0x2000:5df4 
25ae:0314: MOV SP,BP 
25ae:0316: POP BP 
25ae:0317: RETF 
