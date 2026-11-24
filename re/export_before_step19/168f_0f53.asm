168f:0f53: PUSH BP 
168f:0f54: MOV BP,SP 
168f:0f56: CMP word ptr [BP + 0x6],0x0 
168f:0f5a: JGE 0x1000:7853 
168f:0f5c: MOV AX,word ptr [BP + 0x6] 
168f:0f5f: NEG AX 
168f:0f61: JMP 0x1000:7856 
168f:0f63: MOV AX,word ptr [BP + 0x6] 
168f:0f66: POP BP 
168f:0f67: RETF 
