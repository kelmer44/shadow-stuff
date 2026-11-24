25ae:01a3: PUSH BP 
25ae:01a4: MOV BP,SP 
25ae:01a6: SUB SP,0x4 
25ae:01a9: PUSH word ptr [BP + 0x8] 
25ae:01ac: PUSH word ptr [BP + 0x6] 
25ae:01af: CALLF 0x2000:5ecf 
25ae:01b4: POP CX 
25ae:01b5: POP CX 
25ae:01b6: MOV word ptr [BP + -0x2],DX 
25ae:01b9: MOV word ptr [BP + -0x4],AX 
25ae:01bc: CMP word ptr [BP + -0x2],-0x1 
25ae:01c0: JNZ 0x2000:5cae 
25ae:01c2: CMP word ptr [BP + -0x4],-0x1 
25ae:01c6: JNZ 0x2000:5cae 
25ae:01c8: XOR DX,DX 
25ae:01ca: XOR AX,AX 
25ae:01cc: JMP 0x2000:5ce5 
25ae:01ce: LES BX,[BP + -0x4] 
25ae:01d1: MOV word ptr [0x5af2],ES 
25ae:01d5: MOV word ptr [0x5af0],BX 
25ae:01d9: LES BX,[BP + -0x4] 
25ae:01dc: MOV word ptr [0x5af6],ES 
25ae:01e0: MOV word ptr [0x5af4],BX 
25ae:01e4: MOV DX,word ptr [BP + 0x8] 
25ae:01e7: MOV AX,word ptr [BP + 0x6] 
25ae:01ea: ADD AX,0x1 
25ae:01ed: ADC DX,0x0 
25ae:01f0: LES BX,[BP + -0x4] 
25ae:01f3: MOV word ptr ES:[BX + 0x2],DX 
25ae:01f7: MOV word ptr ES:[BX],AX 
25ae:01fa: MOV DX,word ptr [BP + -0x2] 
25ae:01fd: MOV AX,word ptr [BP + -0x4] 
25ae:0200: ADD AX,0x8 
25ae:0203: JMP 0x2000:5ce5 
25ae:0205: MOV SP,BP 
25ae:0207: POP BP 
25ae:0208: RETF 
