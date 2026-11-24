1f04:0799: PUSH BP 
1f04:079a: MOV BP,SP 
1f04:079c: SUB SP,0xc 
1f04:079f: MOV DX,word ptr [BP + 0x8] 
1f04:07a2: MOV AX,word ptr [BP + 0x6] 
1f04:07a5: AND AX,0xff 
1f04:07a8: AND DX,0x0 
1f04:07ac: MOV word ptr [BP + -0x2],DX 
1f04:07af: MOV word ptr [BP + -0x4],AX 
1f04:07b2: MOV DX,word ptr [BP + 0x8] 
1f04:07b5: MOV AX,word ptr [BP + 0x6] 
1f04:07b8: AND AX,0xff00 
1f04:07bb: AND DX,0x0 
1f04:07bf: MOV CL,0x8 
1f04:07c1: CALLF 0x1000:04f4 
1f04:07c6: MOV word ptr [BP + -0x6],DX 
1f04:07c9: MOV word ptr [BP + -0x8],AX 
1f04:07cc: MOV DX,word ptr [BP + 0x8] 
1f04:07cf: MOV AX,word ptr [BP + 0x6] 
1f04:07d2: AND AX,0x0 
1f04:07d5: AND DX,0xff 
1f04:07d9: MOV AX,DX 
1f04:07db: CWD 
1f04:07dc: MOV word ptr [BP + -0xa],DX 
1f04:07df: MOV word ptr [BP + -0xc],AX 
1f04:07e2: XOR CX,CX 
1f04:07e4: MOV BX,0x3c 
1f04:07e7: CALLF 0x1000:0411 
1f04:07ec: ADD AX,word ptr [BP + -0x8] 
1f04:07ef: ADC DX,word ptr [BP + -0x6] 
1f04:07f2: XOR CX,CX 
1f04:07f4: MOV BX,0x4b 
1f04:07f7: CALLF 0x1000:0411 
1f04:07fc: ADD AX,word ptr [BP + -0x4] 
1f04:07ff: ADC DX,word ptr [BP + -0x2] 
1f04:0802: MOV SP,BP 
1f04:0804: POP BP 
1f04:0805: RETF 
