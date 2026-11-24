168f:0cb3: PUSH BP 
168f:0cb4: MOV BP,SP 
168f:0cb6: MOV AX,word ptr [BP + 0x6] 
168f:0cb9: MOV [0x2df4],AX 
168f:0cbc: MOV AX,word ptr [BP + 0x8] 
168f:0cbf: MOV [0x2dfa],AX 
168f:0cc2: PUSH word ptr [BP + 0x6] 
168f:0cc5: PUSH CS 
168f:0cc6: CALL 0x1000:74fb 
168f:0cc9: MOV SP,BP 
168f:0ccb: POP BP 
168f:0ccc: RETF 
