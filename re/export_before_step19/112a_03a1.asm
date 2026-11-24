112a:03a1: PUSH BP 
112a:03a2: MOV BP,SP 
112a:03a4: SUB SP,0x14 
112a:03a7: PUSH word ptr [BP + 0x10] 
112a:03aa: PUSH word ptr [BP + 0xe] 
112a:03ad: PUSH word ptr [BP + 0x6] 
112a:03b0: MOV AX,0x2 
112a:03b3: PUSH AX 
112a:03b4: CALLF 0x1000:6e4d 
112a:03b9: ADD SP,0x8 
112a:03bc: MOV word ptr [BP + -0x12],DX 
112a:03bf: MOV word ptr [BP + -0x14],AX 
112a:03c2: LES BX,[BP + -0x14] 
112a:03c5: MOV AL,byte ptr ES:[BX + 0x1] 
112a:03c9: MOV AH,0x0 
112a:03cb: MOV word ptr [BP + -0x10],AX 
112a:03ce: ADD word ptr [BP + -0x14],0x2 
112a:03d2: MOV AX,word ptr [BP + 0x8] 
112a:03d5: MOV word ptr [BP + -0x6],AX 
112a:03d8: MOV AX,word ptr [BP + 0xa] 
112a:03db: MOV word ptr [BP + -0x4],AX 
112a:03de: CMP word ptr [BP + -0x10],0x1 
112a:03e2: JLE 0x1000:16f1 
112a:03e4: MOV AL,byte ptr [BP + 0xc] 
112a:03e7: MOV byte ptr [BP + -0xb],AL 
112a:03ea: JMP 0x1000:1692 
112a:03ec: MOV AL,byte ptr [BP + -0x10] 
112a:03ef: SUB byte ptr [BP + -0xb],AL 
112a:03f2: MOV AL,byte ptr [BP + -0xb] 
112a:03f5: MOV AH,0x0 
112a:03f7: MOV DX,word ptr [BP + -0x10] 
112a:03fa: DEC DX 
112a:03fb: CMP AX,DX 
112a:03fd: JG 0x1000:168c 
112a:03ff: MOV AL,byte ptr [BP + -0xb] 
112a:0402: MOV AH,0x0 
112a:0404: SHL AX,0x1 
112a:0406: SHL AX,0x1 
112a:0408: SHL AX,0x1 
112a:040a: LES BX,[BP + -0x14] 
112a:040d: ADD BX,AX 
112a:040f: MOV AX,word ptr ES:[BX] 
112a:0412: MOV word ptr [BP + -0xe],AX 
112a:0415: MOV BX,word ptr [BP + -0x14] 
112a:0418: ADD BX,0x4 
112a:041b: MOV word ptr [BP + -0x8],ES 
112a:041e: MOV word ptr [BP + -0xa],BX 
112a:0421: MOV word ptr [BP + -0x2],0x0 
112a:0426: JMP 0x1000:16e5 
112a:0428: LES BX,[BP + -0xa] 
112a:042b: MOV AX,word ptr ES:[BX] 
112a:042e: ADD word ptr [BP + -0x6],AX 
112a:0431: ADD word ptr [BP + -0xa],0x2 
112a:0435: MOV BX,word ptr [BP + -0xa] 
112a:0438: MOV AX,word ptr ES:[BX] 
112a:043b: ADD word ptr [BP + -0x4],AX 
112a:043e: ADD word ptr [BP + -0xa],0x6 
112a:0442: INC word ptr [BP + -0x2] 
112a:0445: MOV AL,byte ptr [BP + -0xb] 
112a:0448: MOV AH,0x0 
112a:044a: CMP AX,word ptr [BP + -0x2] 
112a:044d: JGE 0x1000:16c8 
112a:044f: JMP 0x1000:16fa 
112a:0451: LES BX,[BP + -0x14] 
112a:0454: MOV AX,word ptr ES:[BX] 
112a:0457: MOV word ptr [BP + -0xe],AX 
112a:045a: PUSH word ptr [BP + 0x10] 
112a:045d: PUSH word ptr [BP + 0xe] 
112a:0460: PUSH word ptr [BP + -0x4] 
112a:0463: PUSH word ptr [BP + -0x6] 
112a:0466: PUSH word ptr [BP + -0xe] 
112a:0469: CALLF 0x2000:0c43 
112a:046e: ADD SP,0xa 
112a:0471: MOV SP,BP 
112a:0473: POP BP 
112a:0474: RETF 
