1b34:0d5c: PUSH BP 
1b34:0d5d: MOV BP,SP 
1b34:0d5f: PUSH word ptr [BP + 0xa] 
1b34:0d62: PUSH word ptr [BP + 0x8] 
1b34:0d65: PUSH word ptr [BP + 0x6] 
1b34:0d68: MOV AX,0x2 
1b34:0d6b: PUSH AX 
1b34:0d6c: CALLF 0x1000:6e4d 
1b34:0d71: MOV SP,BP 
1b34:0d73: POP BP 
1b34:0d74: RETF 
