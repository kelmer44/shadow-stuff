14ce:0005: PUSH BP 
14ce:0006: MOV BP,SP 
14ce:0008: PUSH word ptr [0x5df4] 
14ce:000c: PUSH word ptr [0x5df2] 
14ce:0010: MOV AX,word ptr [BP + 0x8] 
14ce:0013: DEC AX 
14ce:0014: MOV DX,0x18 
14ce:0017: MUL DX 
14ce:0019: ADD AX,word ptr [BP + 0xc] 
14ce:001c: ADD AX,0x3c 
14ce:001f: PUSH AX 
14ce:0020: MOV AX,word ptr [BP + 0x6] 
14ce:0023: DEC AX 
14ce:0024: MOV DX,0x18 
14ce:0027: MUL DX 
14ce:0029: ADD AX,word ptr [BP + 0xa] 
14ce:002c: ADD AX,0x77 
14ce:002f: PUSH AX 
14ce:0030: MOV AX,word ptr [BP + 0x6] 
14ce:0033: MOV DX,0xc 
14ce:0036: MUL DX 
14ce:0038: MOV BX,AX 
14ce:003a: ADD BX,0xa34 
14ce:003e: MOV AX,DS 
14ce:0040: MOV ES,AX 
14ce:0042: MOV AX,word ptr [BP + 0x8] 
14ce:0045: SHL AX,0x1 
14ce:0047: ADD BX,AX 
14ce:0049: PUSH word ptr ES:[BX] 
14ce:004c: CALLF 0x2000:0c43 
14ce:0051: MOV SP,BP 
14ce:0053: POP BP 
14ce:0054: RETF 
