1cc6:03f4: PUSH BP 
1cc6:03f5: MOV BP,SP 
1cc6:03f7: SUB SP,0xa 
1cc6:03fa: MOV word ptr [BP + -0x8],DS 
1cc6:03fd: MOV word ptr [BP + -0xa],0x2e54 
1cc6:0402: MOV word ptr [BP + -0x6],0x0 
1cc6:0407: JMP 0x1000:d108 
1cc6:040a: MOV AX,word ptr [BP + -0x6] 
1cc6:040d: CMP AX,word ptr [BP + 0x6] 
1cc6:0410: JNZ 0x1000:d075 
1cc6:0412: JMP 0x1000:d101 
1cc6:0415: LES BX,[BP + -0xa] 
1cc6:0418: CMP word ptr ES:[BX + 0x1a],0x0 
1cc6:041d: JNZ 0x1000:d082 
1cc6:041f: JMP 0x1000:d101 
1cc6:0422: CMP byte ptr ES:[BX + 0x17],0x8 
1cc6:0427: JZ 0x1000:d101 
1cc6:0429: MOV word ptr [BP + -0x2],DS 
1cc6:042c: MOV word ptr [BP + -0x4],0x5e42 
1cc6:0431: MOV AL,byte ptr ES:[BX + 0x15] 
1cc6:0435: MOV AH,0x0 
1cc6:0437: MOV DX,word ptr ES:[BX] 
1cc6:043a: SUB DX,AX 
1cc6:043c: LES BX,[BP + -0x4] 
1cc6:043f: MOV word ptr ES:[BX],DX 
1cc6:0442: ADD word ptr [BP + -0x4],0x2 
1cc6:0446: LES BX,[BP + -0xa] 
1cc6:0449: MOV AX,word ptr ES:[BX + 0x2] 
1cc6:044d: MOV DL,byte ptr ES:[BX + 0x16] 
1cc6:0451: MOV DH,0x0 
1cc6:0453: SUB AX,DX 
1cc6:0455: LES BX,[BP + -0x4] 
1cc6:0458: MOV word ptr ES:[BX],AX 
1cc6:045b: ADD word ptr [BP + -0x4],0x2 
1cc6:045f: LES BX,[BP + -0xa] 
1cc6:0462: MOV AL,byte ptr ES:[BX + 0x15] 
1cc6:0466: MOV AH,0x0 
1cc6:0468: ADD AX,word ptr ES:[BX] 
1cc6:046b: LES BX,[BP + -0x4] 
1cc6:046e: MOV word ptr ES:[BX],AX 
1cc6:0471: ADD word ptr [BP + -0x4],0x2 
1cc6:0475: LES BX,[BP + -0xa] 
1cc6:0478: MOV AX,word ptr ES:[BX + 0x2] 
1cc6:047c: LES BX,[BP + -0x4] 
1cc6:047f: MOV word ptr ES:[BX],AX 
1cc6:0482: PUSH DS 
1cc6:0483: MOV AX,0x5e42 
1cc6:0486: PUSH AX 
1cc6:0487: PUSH word ptr [BP + 0xa] 
1cc6:048a: PUSH word ptr [BP + 0x8] 
1cc6:048d: CALLF 0x2000:34ae 
1cc6:0492: ADD SP,0x8 
1cc6:0495: OR AL,AL 
1cc6:0497: JZ 0x1000:d101 
1cc6:0499: MOV AX,0x600 
1cc6:049c: OR AX,word ptr [BP + -0x6] 
1cc6:049f: JMP 0x1000:d113 
1cc6:04a1: ADD word ptr [BP + -0xa],0x34 
1cc6:04a5: INC word ptr [BP + -0x6] 
1cc6:04a8: CMP word ptr [BP + -0x6],0xb 
1cc6:04ac: JNC 0x1000:d111 
1cc6:04ae: JMP 0x1000:d06a 
1cc6:04b1: XOR AX,AX 
1cc6:04b3: MOV SP,BP 
1cc6:04b5: POP BP 
1cc6:04b6: RETF 
