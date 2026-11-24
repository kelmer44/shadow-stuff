168f:0484: PUSH BP 
168f:0485: MOV BP,SP 
168f:0487: SUB SP,0x6 
168f:048a: PUSH word ptr [BP + 0x8] 
168f:048d: PUSH word ptr [BP + 0x6] 
168f:0490: PUSH CS 
168f:0491: CALL 0x1000:6935 
168f:0494: ADD SP,0x4 
168f:0497: MOV word ptr [BP + -0x2],AX 
168f:049a: CMP AX,0xffff 
168f:049d: JNZ 0x1000:6da6 
168f:049f: PUSH CS 
168f:04a0: CALL 0x1000:6c7b 
168f:04a3: MOV word ptr [BP + -0x2],AX 
168f:04a6: CMP AX,0xffff 
168f:04a9: JNZ 0x1000:6da6 
168f:04ab: PUSH CS 
168f:04ac: CALL 0x1000:6ae2 
168f:04af: PUSH CS 
168f:04b0: CALL 0x1000:6c7b 
168f:04b3: MOV word ptr [BP + -0x2],AX 
168f:04b6: MOV AX,word ptr [BP + -0x2] 
168f:04b9: MOV DX,0x6 
168f:04bc: MUL DX 
168f:04be: MOV BX,AX 
168f:04c0: ADD BX,0x3286 
168f:04c4: MOV AX,DS 
168f:04c6: MOV ES,AX 
168f:04c8: MOV word ptr [BP + -0x4],ES 
168f:04cb: MOV word ptr [BP + -0x6],BX 
168f:04ce: MOV AL,byte ptr [BP + 0x6] 
168f:04d1: MOV byte ptr ES:[BX],AL 
168f:04d4: MOV AL,byte ptr [BP + 0x8] 
168f:04d7: MOV byte ptr ES:[BX + 0x1],AL 
168f:04db: CMP word ptr [BP + 0x6],0x0 
168f:04df: JZ 0x1000:6de7 
168f:04e1: PUSH word ptr [BP + 0x6] 
168f:04e4: PUSH CS 
168f:04e5: CALL 0x1000:6cb6 
168f:04e8: INC SP 
168f:04e9: INC SP 
168f:04ea: LES BX,[BP + -0x6] 
168f:04ed: MOV word ptr ES:[BX + 0x4],DX 
168f:04f1: MOV word ptr ES:[BX + 0x2],AX 
168f:04f5: JMP 0x1000:6e11 
168f:04f7: LES BX,[BP + -0x6] 
168f:04fa: MOV AX,word ptr ES:[BX + 0x2] 
168f:04fe: OR AX,word ptr ES:[BX + 0x4] 
168f:0502: JNZ 0x1000:6e11 
168f:0504: PUSH word ptr [BP + 0x8] 
168f:0507: PUSH word ptr [0x4230] 
168f:050b: PUSH word ptr [0x422e] 
168f:050f: PUSH CS 
168f:0510: CALL 0x1000:6d00 
168f:0513: ADD SP,0x6 
168f:0516: LES BX,[BP + -0x6] 
168f:0519: MOV word ptr ES:[BX + 0x4],DX 
168f:051d: MOV word ptr ES:[BX + 0x2],AX 
168f:0521: MOV AL,byte ptr [BP + -0x2] 
168f:0524: MOV SP,BP 
168f:0526: POP BP 
168f:0527: RETF 
