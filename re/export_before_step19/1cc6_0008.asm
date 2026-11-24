1cc6:0008: PUSH BP 
1cc6:0009: MOV BP,SP 
1cc6:000b: SUB SP,0x2 
1cc6:000e: MOV word ptr [BP + -0x2],0x0 
1cc6:0013: MOV AX,word ptr [BP + 0x6] 
1cc6:0016: CMP AX,word ptr [BP + 0xa] 
1cc6:0019: JNZ 0x1000:cc80 
1cc6:001b: OR word ptr [BP + -0x2],0x1 
1cc6:0020: MOV AX,word ptr [BP + 0x8] 
1cc6:0023: CMP AX,word ptr [BP + 0xc] 
1cc6:0026: JNZ 0x1000:cc8d 
1cc6:0028: OR word ptr [BP + -0x2],0x2 
1cc6:002d: MOV AX,word ptr [BP + -0x2] 
1cc6:0030: MOV SP,BP 
1cc6:0032: POP BP 
1cc6:0033: RETF 
