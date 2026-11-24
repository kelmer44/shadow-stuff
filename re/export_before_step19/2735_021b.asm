2735:021b: PUSH BP 
2735:021c: MOV BP,SP 
2735:021e: SUB SP,0x8 
2735:0221: LES BX,[BP + 0x6] 
2735:0224: SUB word ptr ES:[BX],0x1 
2735:0228: SBB word ptr ES:[BX + 0x2],0x0 
2735:022d: LES BX,[BP + 0x6] 
2735:0230: MOV CX,word ptr ES:[BX + 0x2] 
2735:0234: MOV BX,word ptr ES:[BX] 
2735:0237: MOV DX,word ptr [BP + 0x8] 
2735:023a: MOV AX,word ptr [BP + 0x6] 
2735:023d: CALLF 0x1000:0395 
2735:0242: MOV word ptr [BP + -0x6],DX 
2735:0245: MOV word ptr [BP + -0x8],AX 
2735:0248: LES BX,[BP + 0x6] 
2735:024b: LES BX,ES:[BX + 0x4] 
2735:024f: MOV word ptr [BP + -0x2],ES 
2735:0252: MOV word ptr [BP + -0x4],BX 
2735:0255: LES BX,[BP + -0x4] 
2735:0258: MOV DX,word ptr ES:[BX + 0x2] 
2735:025c: MOV AX,word ptr ES:[BX] 
2735:025f: AND AX,0x1 
2735:0262: AND DX,0x0 
2735:0266: OR DX,AX 
2735:0268: JNZ 0x2000:75ff 
2735:026a: MOV CX,word ptr [0x5af2] 
2735:026e: MOV BX,word ptr [0x5af0] 
2735:0272: MOV DX,word ptr [BP + 0x8] 
2735:0275: MOV AX,word ptr [BP + 0x6] 
2735:0278: CALLF 0x1000:03f0 
2735:027d: JZ 0x2000:75ff 
2735:027f: LES BX,[BP + 0x6] 
2735:0282: MOV DX,word ptr ES:[BX + 0x2] 
2735:0286: MOV AX,word ptr ES:[BX] 
2735:0289: LES BX,[BP + -0x4] 
2735:028c: ADD word ptr ES:[BX],AX 
2735:028f: ADC word ptr ES:[BX + 0x2],DX 
2735:0293: MOV DX,word ptr [BP + -0x2] 
2735:0296: MOV AX,word ptr [BP + -0x4] 
2735:0299: LES BX,[BP + -0x8] 
2735:029c: MOV word ptr ES:[BX + 0x6],DX 
2735:02a0: MOV word ptr ES:[BX + 0x4],AX 
2735:02a4: LES BX,[BP + -0x4] 
2735:02a7: MOV word ptr [BP + 0x8],ES 
2735:02aa: MOV word ptr [BP + 0x6],BX 
2735:02ad: JMP 0x2000:760b 
2735:02af: PUSH word ptr [BP + 0x8] 
2735:02b2: PUSH word ptr [BP + 0x6] 
2735:02b5: PUSH CS 
2735:02b6: CALL 0x2000:736f 
2735:02b9: POP CX 
2735:02ba: POP CX 
2735:02bb: LES BX,[BP + -0x8] 
2735:02be: MOV DX,word ptr ES:[BX + 0x2] 
2735:02c2: MOV AX,word ptr ES:[BX] 
2735:02c5: AND AX,0x1 
2735:02c8: AND DX,0x0 
2735:02cc: OR DX,AX 
2735:02ce: JNZ 0x2000:7633 
2735:02d0: PUSH word ptr [BP + -0x6] 
2735:02d3: PUSH word ptr [BP + -0x8] 
2735:02d6: PUSH word ptr [BP + 0x8] 
2735:02d9: PUSH word ptr [BP + 0x6] 
2735:02dc: PUSH CS 
2735:02dd: CALL 0x2000:740e 
2735:02e0: ADD SP,0x8 
2735:02e3: MOV SP,BP 
2735:02e5: POP BP 
2735:02e6: RETF 
