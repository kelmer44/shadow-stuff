25ae:0085: PUSH BP 
25ae:0086: MOV BP,SP 
25ae:0088: SUB SP,0x4 
25ae:008b: MOV DX,word ptr [BP + 0xc] 
25ae:008e: MOV AX,word ptr [BP + 0xa] 
25ae:0091: LES BX,[BP + 0x6] 
25ae:0094: SUB word ptr ES:[BX],AX 
25ae:0097: SBB word ptr ES:[BX + 0x2],DX 
25ae:009b: LES BX,[BP + 0x6] 
25ae:009e: MOV CX,word ptr ES:[BX + 0x2] 
25ae:00a2: MOV BX,word ptr ES:[BX] 
25ae:00a5: MOV DX,word ptr [BP + 0x8] 
25ae:00a8: MOV AX,word ptr [BP + 0x6] 
25ae:00ab: CALLF 0x1000:0395 
25ae:00b0: MOV word ptr [BP + -0x2],DX 
25ae:00b3: MOV word ptr [BP + -0x4],AX 
25ae:00b6: MOV DX,word ptr [BP + 0xc] 
25ae:00b9: MOV AX,word ptr [BP + 0xa] 
25ae:00bc: ADD AX,0x1 
25ae:00bf: ADC DX,0x0 
25ae:00c2: LES BX,[BP + -0x4] 
25ae:00c5: MOV word ptr ES:[BX + 0x2],DX 
25ae:00c9: MOV word ptr ES:[BX],AX 
25ae:00cc: MOV DX,word ptr [BP + 0x8] 
25ae:00cf: MOV AX,word ptr [BP + 0x6] 
25ae:00d2: LES BX,[BP + -0x4] 
25ae:00d5: MOV word ptr ES:[BX + 0x6],DX 
25ae:00d9: MOV word ptr ES:[BX + 0x4],AX 
25ae:00dd: MOV CX,word ptr [BP + 0x8] 
25ae:00e0: MOV BX,word ptr [BP + 0x6] 
25ae:00e3: MOV DX,word ptr [0x5af6] 
25ae:00e7: MOV AX,[0x5af4] 
25ae:00ea: CALLF 0x1000:03f0 
25ae:00ef: JNZ 0x2000:5bde 
25ae:00f1: LES BX,[BP + -0x4] 
25ae:00f4: MOV word ptr [0x5af6],ES 
25ae:00f8: MOV word ptr [0x5af4],BX 
25ae:00fc: JMP 0x2000:5c06 
25ae:00fe: MOV DX,word ptr [BP + -0x2] 
25ae:0101: MOV AX,word ptr [BP + -0x4] 
25ae:0104: MOV CX,word ptr [BP + 0xc] 
25ae:0107: MOV BX,word ptr [BP + 0xa] 
25ae:010a: CALLF 0x1000:0395 
25ae:010f: MOV word ptr [BP + 0x8],DX 
25ae:0112: MOV word ptr [BP + 0x6],AX 
25ae:0115: MOV DX,word ptr [BP + -0x2] 
25ae:0118: MOV AX,word ptr [BP + -0x4] 
25ae:011b: LES BX,[BP + 0x6] 
25ae:011e: MOV word ptr ES:[BX + 0x6],DX 
25ae:0122: MOV word ptr ES:[BX + 0x4],AX 
25ae:0126: MOV DX,word ptr [BP + -0x2] 
25ae:0129: MOV AX,word ptr [BP + -0x4] 
25ae:012c: ADD AX,0x8 
25ae:012f: JMP 0x2000:5c11 
25ae:0131: MOV SP,BP 
25ae:0133: POP BP 
25ae:0134: RETF 
