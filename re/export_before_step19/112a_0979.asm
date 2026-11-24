112a:0979: PUSH BP 
112a:097a: MOV BP,SP 
112a:097c: SUB SP,0x2c 
112a:097f: MOV word ptr [BP + -0x2c],0x0 
112a:0984: MOV word ptr [BP + -0x28],0x0 
112a:0989: MOV word ptr [BP + -0x8],0x5f 
112a:098e: MOV word ptr [BP + -0x6],0x40 
112a:0993: MOV word ptr [BP + -0x4],0xc 
112a:0998: MOV AX,0x1e 
112a:099b: PUSH AX 
112a:099c: PUSH SS 
112a:099d: LEA AX,[BP + -0x26] 
112a:09a0: PUSH AX 
112a:09a1: PUSH DS 
112a:09a2: MOV AX,word ptr [BP + 0x8] 
112a:09a5: MOV DX,0x1e 
112a:09a8: MUL DX 
112a:09aa: ADD AX,0x5c6 
112a:09ad: PUSH AX 
112a:09ae: CALLF 0x2000:699f 
112a:09b3: ADD SP,0xa 
112a:09b6: MOV AX,word ptr [BP + 0x8] 
112a:09b9: MOV DX,0x1e 
112a:09bc: MUL DX 
112a:09be: MOV BX,AX 
112a:09c0: ADD BX,0x5c6 
112a:09c4: MOV AX,DS 
112a:09c6: MOV ES,AX 
112a:09c8: MOV byte ptr ES:[BX],0x0 
112a:09cc: MOV AX,0x13 
112a:09cf: PUSH AX 
112a:09d0: MOV AX,word ptr [BP + 0x8] 
112a:09d3: MOV DX,0xc 
112a:09d6: MUL DX 
112a:09d8: ADD AX,0x48 
112a:09db: PUSH AX 
112a:09dc: MOV AX,0xe8 
112a:09df: PUSH AX 
112a:09e0: MOV AX,word ptr [BP + 0x8] 
112a:09e3: MOV DX,0xc 
112a:09e6: MUL DX 
112a:09e8: ADD AX,0x3f 
112a:09eb: PUSH AX 
112a:09ec: MOV AX,0x5e 
112a:09ef: PUSH AX 
112a:09f0: CALLF 0x2000:501a 
112a:09f5: ADD SP,0xa 
112a:09f8: MOV AX,0x78 
112a:09fb: PUSH AX 
112a:09fc: CALLF 0x1000:b664 
112a:0a01: INC SP 
112a:0a02: INC SP 
112a:0a03: PUSH DS 
112a:0a04: MOV AX,word ptr [BP + 0x8] 
112a:0a07: MOV DX,0x1e 
112a:0a0a: MUL DX 
112a:0a0c: ADD AX,0x5c6 
112a:0a0f: PUSH AX 
112a:0a10: CALLF 0x2000:541e 
112a:0a15: ADD SP,0x4 
112a:0a18: MOV DX,0x87 
112a:0a1b: SUB DX,AX 
112a:0a1d: SHR DX,0x1 
112a:0a1f: MOV word ptr [BP + -0x2],DX 
112a:0a22: PUSH DS 
112a:0a23: MOV AX,word ptr [BP + 0x8] 
112a:0a26: MOV DX,0x1e 
112a:0a29: MUL DX 
112a:0a2b: ADD AX,0x5c6 
112a:0a2e: PUSH AX 
112a:0a2f: PUSH word ptr [0x59f2] 
112a:0a33: PUSH word ptr [0x59f0] 
112a:0a37: MOV AX,word ptr [BP + -0x4] 
112a:0a3a: MUL word ptr [BP + 0x8] 
112a:0a3d: ADD AX,word ptr [BP + -0x6] 
112a:0a40: INC AX 
112a:0a41: PUSH AX 
112a:0a42: MOV AX,word ptr [BP + -0x2] 
112a:0a45: ADD AX,word ptr [BP + -0x8] 
