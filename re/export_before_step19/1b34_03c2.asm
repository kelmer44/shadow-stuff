1b34:03c2: PUSH BP 
1b34:03c3: MOV BP,SP 
1b34:03c5: SUB SP,0xc 
1b34:03c8: MOV word ptr [BP + -0x2],0x0 
1b34:03cd: MOV AX,word ptr [BP + 0xa] 
1b34:03d0: MOV word ptr [BP + -0x8],AX 
1b34:03d3: MOV AX,word ptr [BP + 0xc] 
1b34:03d6: MOV word ptr [BP + -0x4],AX 
1b34:03d9: CMP AX,0x3 
1b34:03dc: JL 0x1000:b721 
1b34:03de: JMP 0x1000:b7b0 
1b34:03e1: MOV word ptr [BP + -0x4],0x3 
1b34:03e6: JMP 0x1000:b7b0 
1b34:03e9: CMP word ptr [BP + 0x10],0x0 
1b34:03ed: JNZ 0x1000:b772 
1b34:03ef: PUSH word ptr [BP + 0x8] 
1b34:03f2: PUSH word ptr [BP + 0x6] 
1b34:03f5: CALLF 0x2000:541e 
1b34:03fa: ADD SP,0x4 
1b34:03fd: MOV word ptr [BP + -0xc],AX 
1b34:0400: SAR AX,0x1 
1b34:0402: MOV word ptr [BP + -0xa],AX 
1b34:0405: MOV AX,word ptr [BP + 0xa] 
1b34:0408: SUB AX,word ptr [BP + -0xa] 
1b34:040b: MOV word ptr [BP + -0x8],AX 
1b34:040e: MOV AX,word ptr [BP + 0xa] 
1b34:0411: ADD AX,word ptr [BP + -0xa] 
1b34:0414: MOV word ptr [BP + -0x6],AX 
1b34:0417: CMP word ptr [BP + -0x8],0x3 
1b34:041b: JGE 0x1000:b762 
1b34:041d: MOV word ptr [BP + -0x8],0x3 
1b34:0422: CMP word ptr [BP + -0x6],0x13c 
1b34:0427: JLE 0x1000:b772 
1b34:0429: MOV AX,word ptr [BP + -0x6] 
1b34:042c: ADD AX,0xfec4 
1b34:042f: SUB word ptr [BP + -0x8],AX 
1b34:0432: CMP word ptr [BP + -0xa],0x0 
1b34:0436: JZ 0x1000:b794 
1b34:0438: PUSH word ptr [BP + 0xe] 
1b34:043b: PUSH word ptr [BP + -0x4] 
1b34:043e: PUSH word ptr [BP + -0x8] 
1b34:0441: PUSH word ptr [BP + 0x8] 
1b34:0444: PUSH word ptr [BP + 0x6] 
1b34:0447: PUSH CS 
1b34:0448: CALL 0x1000:b6c2 
1b34:044b: ADD SP,0xa 
1b34:044e: MOV AX,[0x45fe] 
1b34:0451: ADD word ptr [BP + -0x4],AX 
1b34:0454: PUSH word ptr [BP + 0x8] 
1b34:0457: PUSH word ptr [BP + 0x6] 
1b34:045a: PUSH CS 
1b34:045b: CALL 0x1000:b6eb 
1b34:045e: ADD SP,0x4 
1b34:0461: MOV word ptr [BP + 0x8],DX 
1b34:0464: MOV word ptr [BP + 0x6],AX 
1b34:0467: INC word ptr [BP + -0x2] 
1b34:046a: CMP word ptr [BP + -0x2],0x3 
1b34:046e: JZ 0x1000:b7bc 
1b34:0470: LES BX,[BP + 0x6] 
1b34:0473: CMP byte ptr ES:[BX],0x2a 
1b34:0477: JZ 0x1000:b7bc 
1b34:0479: JMP 0x1000:b729 
1b34:047c: MOV AX,word ptr [BP + -0x4] 
1b34:047f: MOV SP,BP 
1b34:0481: POP BP 
1b34:0482: RETF 
