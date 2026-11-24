1d54:03ee: PUSH BP 
1d54:03ef: MOV BP,SP 
1d54:03f1: SUB SP,0xe 
1d54:03f4: PUSH SI 
1d54:03f5: PUSH DI 
1d54:03f6: MOV DI,word ptr [BP + 0x8] 
1d54:03f9: MOV SI,word ptr [BP + 0x6] 
1d54:03fc: MOV word ptr [BP + -0xa],SI 
1d54:03ff: MOV word ptr [BP + -0x8],DI 
1d54:0402: MOV word ptr [BP + -0xe],0x1 
1d54:0407: JMP 0x1000:d9d5 
1d54:040a: CALLF 0x2000:38d4 
1d54:040f: MOV BX,0xa 
1d54:0412: XOR DX,DX 
1d54:0414: DIV BX 
1d54:0416: INC DX 
1d54:0417: MOV word ptr [BP + -0x2],DX 
1d54:041a: CALLF 0x2000:38d4 
1d54:041f: MOV BX,0x7 
1d54:0422: XOR DX,DX 
1d54:0424: DIV BX 
1d54:0426: ADD DX,0x90 
1d54:042a: MOV word ptr [BP + -0xc],DX 
1d54:042d: CALLF 0x2000:38d4 
1d54:0432: AND AX,0x3 
1d54:0435: PUSH AX 
1d54:0436: MOV AX,word ptr [BP + 0xa] 
1d54:0439: SUB AX,SI 
1d54:043b: MUL word ptr [BP + -0xe] 
1d54:043e: MOV BX,0xa 
1d54:0441: CWD 
1d54:0442: IDIV BX 
1d54:0444: ADD AX,SI 
1d54:0446: ADD AX,0xfffe 
1d54:0449: POP DX 
1d54:044a: ADD DX,AX 
1d54:044c: MOV word ptr [BP + -0x6],DX 
1d54:044f: CALLF 0x2000:38d4 
1d54:0454: AND AX,0x3 
1d54:0457: PUSH AX 
1d54:0458: MOV AX,word ptr [BP + 0xc] 
1d54:045b: SUB AX,DI 
1d54:045d: MUL word ptr [BP + -0xe] 
1d54:0460: MOV BX,0xa 
1d54:0463: CWD 
1d54:0464: IDIV BX 
1d54:0466: ADD AX,DI 
1d54:0468: ADD AX,0xfffe 
1d54:046b: POP DX 
1d54:046c: ADD DX,AX 
1d54:046e: MOV word ptr [BP + -0x4],DX 
1d54:0471: PUSH word ptr [BP + -0xc] 
1d54:0474: PUSH DX 
1d54:0475: PUSH word ptr [BP + -0x6] 
1d54:0478: PUSH word ptr [BP + -0x8] 
1d54:047b: PUSH word ptr [BP + -0xa] 
1d54:047e: CALLF 0x2000:4d5a 
1d54:0483: ADD SP,0xa 
1d54:0486: MOV AX,word ptr [BP + -0x6] 
1d54:0489: MOV word ptr [BP + -0xa],AX 
1d54:048c: MOV AX,word ptr [BP + -0x4] 
1d54:048f: MOV word ptr [BP + -0x8],AX 
1d54:0492: INC word ptr [BP + -0xe] 
1d54:0495: CMP word ptr [BP + -0xe],0xa 
1d54:0499: JG 0x1000:d9de 
1d54:049b: JMP 0x1000:d94a 
1d54:049e: POP DI 
1d54:049f: POP SI 
1d54:04a0: MOV SP,BP 
1d54:04a2: POP BP 
1d54:04a3: RETF 
