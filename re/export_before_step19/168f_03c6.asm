168f:03c6: PUSH BP 
168f:03c7: MOV BP,SP 
168f:03c9: SUB SP,0x4 
168f:03cc: MOV word ptr [BP + -0x2],0x0 
168f:03d1: MOV word ptr [BP + -0x4],0x0 
168f:03d6: CMP word ptr [BP + 0x6],0x1 
168f:03da: JNZ 0x1000:6cd6 
168f:03dc: LES BX,[0x609e] 
168f:03e0: MOV word ptr [BP + -0x2],ES 
168f:03e3: MOV word ptr [BP + -0x4],BX 
168f:03e6: CMP word ptr [BP + 0x6],0x2 
168f:03ea: JNZ 0x1000:6ce6 
168f:03ec: LES BX,[0x4212] 
168f:03f0: MOV word ptr [BP + -0x2],ES 
168f:03f3: MOV word ptr [BP + -0x4],BX 
168f:03f6: CMP word ptr [BP + 0x6],0x3 
168f:03fa: JNZ 0x1000:6cf6 
168f:03fc: LES BX,[0x421a] 
168f:0400: MOV word ptr [BP + -0x2],ES 
168f:0403: MOV word ptr [BP + -0x4],BX 
168f:0406: MOV DX,word ptr [BP + -0x2] 
168f:0409: MOV AX,word ptr [BP + -0x4] 
168f:040c: MOV SP,BP 
168f:040e: POP BP 
168f:040f: RETF 
