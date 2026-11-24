18dd:1d49: PUSH BP 
18dd:1d4a: MOV BP,SP 
18dd:1d4c: MOV AX,word ptr [BP + 0x6] 
18dd:1d4f: MOV [0x60d4],AX 
18dd:1d52: MOV AX,word ptr [BP + 0x8] 
18dd:1d55: MOV [0x60b2],AX 
18dd:1d58: LES BX,[0x60a2] 
18dd:1d5c: MOV word ptr ES:[BX + 0x2],0x0 
18dd:1d62: MOV word ptr ES:[BX],0x4 
18dd:1d67: MOV DX,word ptr [0x60a4] 
18dd:1d6b: MOV AX,BX 
18dd:1d6d: ADD AX,0x4 
18dd:1d70: PUSH DX 
18dd:1d71: PUSH AX 
18dd:1d72: PUSH word ptr [0x60b2] 
18dd:1d76: MOV AX,[0x2e16] 
18dd:1d79: ADD AX,0x3 
18dd:1d7c: PUSH AX 
18dd:1d7d: CALLF 0x1000:7387 
18dd:1d82: MOV SP,BP 
18dd:1d84: CMP byte ptr [0x568],0x0 
18dd:1d89: JNZ 0x1000:ab75 
18dd:1d8b: PUSH word ptr [0x60a4] 
18dd:1d8f: PUSH word ptr [0x60a2] 
18dd:1d93: XOR AX,AX 
18dd:1d95: PUSH AX 
18dd:1d96: PUSH CS 
18dd:1d97: CALL 0x1000:aad3 
18dd:1d9a: MOV SP,BP 
18dd:1d9c: PUSH DX 
18dd:1d9d: PUSH AX 
18dd:1d9e: CALLF 0x1000:b7c3 
18dd:1da3: MOV SP,BP 
18dd:1da5: CMP byte ptr [0x568],0x2 
18dd:1daa: JNZ 0x1000:ab87 
18dd:1dac: PUSH word ptr [0x60b2] 
18dd:1db0: CALLF 0x1000:f468 
18dd:1db5: MOV SP,BP 
18dd:1db7: CMP byte ptr [0x568],0x1 
18dd:1dbc: JNZ 0x1000:abb3 
18dd:1dbe: PUSH word ptr [0x60a4] 
18dd:1dc2: PUSH word ptr [0x60a2] 
18dd:1dc6: XOR AX,AX 
18dd:1dc8: PUSH AX 
18dd:1dc9: PUSH CS 
18dd:1dca: CALL 0x1000:aad3 
18dd:1dcd: MOV SP,BP 
18dd:1dcf: PUSH DX 
18dd:1dd0: PUSH AX 
18dd:1dd1: CALLF 0x1000:b7c3 
18dd:1dd6: MOV SP,BP 
18dd:1dd8: PUSH word ptr [0x60b2] 
18dd:1ddc: CALLF 0x1000:f468 
18dd:1de1: MOV SP,BP 
18dd:1de3: MOV word ptr [0x3d50],0x1 
18dd:1de9: MOV AX,word ptr [BP + 0xa] 
18dd:1dec: MOV [0x60a6],AX 
18dd:1def: POP BP 
18dd:1df0: RETF 
