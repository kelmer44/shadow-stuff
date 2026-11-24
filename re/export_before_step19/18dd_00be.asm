18dd:00be: PUSH BP 
18dd:00bf: MOV BP,SP 
18dd:00c1: SUB SP,0xa 
18dd:00c4: LES BX,[0x4216] 
18dd:00c8: MOV word ptr [BP + -0x4],ES 
18dd:00cb: MOV word ptr [BP + -0x6],BX 
18dd:00ce: MOV AX,word ptr [BP + 0x6] 
18dd:00d1: SHL AX,0x1 
18dd:00d3: ADD BX,AX 
18dd:00d5: MOV AX,word ptr ES:[BX] 
18dd:00d8: MOV word ptr [BP + -0x2],AX 
18dd:00db: ADD word ptr [BP + -0x6],AX 
18dd:00de: MOV AX,word ptr [BP + 0x6] 
18dd:00e1: MOV DX,0x16 
18dd:00e4: MUL DX 
18dd:00e6: MOV BX,AX 
18dd:00e8: ADD BX,0x3110 
18dd:00ec: MOV AX,DS 
18dd:00ee: MOV ES,AX 
18dd:00f0: MOV word ptr [BP + -0x8],ES 
18dd:00f3: MOV word ptr [BP + -0xa],BX 
18dd:00f6: MOV DX,word ptr [BP + -0x4] 
18dd:00f9: MOV AX,word ptr [BP + -0x6] 
18dd:00fc: MOV word ptr ES:[BX + 0x6],DX 
18dd:0100: MOV word ptr ES:[BX + 0x4],AX 
18dd:0104: MOV word ptr ES:[BX + 0x2],DX 
18dd:0108: MOV word ptr ES:[BX],AX 
18dd:010b: MOV byte ptr ES:[BX + 0x8],0x0 
18dd:0110: MOV byte ptr ES:[BX + 0x9],0x20 
18dd:0115: MOV word ptr ES:[BX + 0xa],0x0 
18dd:011b: MOV word ptr ES:[BX + 0xc],0x0 
18dd:0121: MOV SP,BP 
18dd:0123: POP BP 
18dd:0124: RETF 
