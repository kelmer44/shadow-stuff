168f:1ef4: PUSH BP 
168f:1ef5: MOV BP,SP 
168f:1ef7: SUB SP,0x4 
168f:1efa: MOV AX,word ptr [BP + 0x6] 
168f:1efd: MOV DX,0x34 
168f:1f00: MUL DX 
168f:1f02: MOV BX,AX 
168f:1f04: ADD BX,0x2e54 
168f:1f08: MOV AX,DS 
168f:1f0a: MOV ES,AX 
168f:1f0c: MOV word ptr [BP + -0x2],ES 
168f:1f0f: MOV word ptr [BP + -0x4],BX 
168f:1f12: MOV AX,word ptr [BP + 0x8] 
168f:1f15: MOV word ptr ES:[BX],AX 
168f:1f18: MOV AX,word ptr [BP + 0xa] 
168f:1f1b: MOV word ptr ES:[BX + 0x2],AX 
168f:1f1f: MOV byte ptr ES:[BX + 0x19],0x0 
168f:1f24: MOV word ptr ES:[BX + 0x22],0x0 
168f:1f2a: MOV SP,BP 
168f:1f2c: POP BP 
168f:1f2d: RETF 
