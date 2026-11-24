2735:00be: PUSH BP 
2735:00bf: MOV BP,SP 
2735:00c1: SUB SP,0x4 
2735:00c4: LES BX,[BP + 0xa] 
2735:00c7: MOV DX,word ptr ES:[BX + 0x2] 
2735:00cb: MOV AX,word ptr ES:[BX] 
2735:00ce: LES BX,[BP + 0x6] 
2735:00d1: ADD word ptr ES:[BX],AX 
2735:00d4: ADC word ptr ES:[BX + 0x2],DX 
2735:00d8: MOV CX,word ptr [BP + 0xc] 
2735:00db: MOV BX,word ptr [BP + 0xa] 
2735:00de: MOV DX,word ptr [0x5af6] 
2735:00e2: MOV AX,[0x5af4] 
2735:00e5: CALLF 0x1000:03f0 
2735:00ea: JNZ 0x2000:7449 
2735:00ec: LES BX,[BP + 0x6] 
2735:00ef: MOV word ptr [0x5af6],ES 
2735:00f3: MOV word ptr [0x5af4],BX 
2735:00f7: JMP 0x2000:7475 
2735:00f9: LES BX,[BP + 0xa] 
2735:00fc: MOV CX,word ptr ES:[BX + 0x2] 
2735:0100: MOV BX,word ptr ES:[BX] 
2735:0103: MOV DX,word ptr [BP + 0xc] 
2735:0106: MOV AX,word ptr [BP + 0xa] 
2735:0109: CALLF 0x1000:0395 
2735:010e: MOV word ptr [BP + -0x2],DX 
2735:0111: MOV word ptr [BP + -0x4],AX 
2735:0114: MOV DX,word ptr [BP + 0x8] 
2735:0117: MOV AX,word ptr [BP + 0x6] 
2735:011a: LES BX,[BP + -0x4] 
2735:011d: MOV word ptr ES:[BX + 0x6],DX 
2735:0121: MOV word ptr ES:[BX + 0x4],AX 
2735:0125: PUSH word ptr [BP + 0xc] 
2735:0128: PUSH word ptr [BP + 0xa] 
2735:012b: CALLF 0x2000:5afd 
2735:0130: POP CX 
2735:0131: POP CX 
2735:0132: MOV SP,BP 
2735:0134: POP BP 
2735:0135: RETF 
