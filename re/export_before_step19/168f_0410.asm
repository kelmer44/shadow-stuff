168f:0410: PUSH BP 
168f:0411: MOV BP,SP 
168f:0413: SUB SP,0x4 
168f:0416: PUSH word ptr [BP + 0xa] 
168f:0419: PUSH word ptr [BP + 0x8] 
168f:041c: PUSH word ptr [BP + 0x6] 
168f:041f: CALLF 0x1000:ecda 
168f:0424: ADD SP,0x6 
168f:0427: MOV word ptr [BP + -0x2],DX 
168f:042a: MOV word ptr [BP + -0x4],AX 
168f:042d: OR AX,DX 
168f:042f: JNZ 0x1000:6d6a 
168f:0431: PUSH CS 
168f:0432: CALL 0x1000:6ae2 
168f:0435: PUSH word ptr [BP + 0xa] 
168f:0438: PUSH word ptr [BP + 0x8] 
168f:043b: PUSH word ptr [BP + 0x6] 
168f:043e: CALLF 0x1000:ecda 
168f:0443: ADD SP,0x6 
168f:0446: MOV word ptr [BP + -0x2],DX 
168f:0449: MOV word ptr [BP + -0x4],AX 
168f:044c: OR AX,DX 
168f:044e: JNZ 0x1000:6d6a 
168f:0450: CALLF 0x1000:e21e 
168f:0455: PUSH word ptr [BP + 0xa] 
168f:0458: PUSH word ptr [BP + 0x8] 
168f:045b: PUSH word ptr [BP + 0x6] 
168f:045e: CALLF 0x1000:ecda 
168f:0463: ADD SP,0x6 
168f:0466: MOV word ptr [BP + -0x2],DX 
168f:0469: MOV word ptr [BP + -0x4],AX 
168f:046c: OR AX,DX 
168f:046e: JNZ 0x1000:6d6a 
168f:0470: MOV AX,0x1 
168f:0473: PUSH AX 
168f:0474: PUSH CS 
168f:0475: CALL 0x1000:6c22 
168f:0478: INC SP 
168f:0479: INC SP 
168f:047a: MOV DX,word ptr [BP + -0x2] 
168f:047d: MOV AX,word ptr [BP + -0x4] 
168f:0480: MOV SP,BP 
168f:0482: POP BP 
168f:0483: RETF 
