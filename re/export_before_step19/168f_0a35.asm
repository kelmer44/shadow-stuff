168f:0a35: PUSH BP 
168f:0a36: MOV BP,SP 
168f:0a38: SUB SP,0x8 
168f:0a3b: PUSH word ptr [BP + 0xe] 
168f:0a3e: PUSH word ptr [BP + 0xc] 
168f:0a41: PUSH word ptr [BP + 0x8] 
168f:0a44: PUSH word ptr [BP + 0x6] 
168f:0a47: PUSH word ptr [BP + 0xa] 
168f:0a4a: PUSH word ptr [0x423c] 
168f:0a4e: PUSH word ptr [0x423a] 
168f:0a52: CALLF 0x1000:8ddb 
168f:0a57: ADD SP,0xe 
168f:0a5a: LES BX,[BP + 0x6] 
168f:0a5d: MOV word ptr [BP + -0x6],ES 
168f:0a60: MOV word ptr [BP + -0x8],BX 
168f:0a63: MOV DX,word ptr ES:[BX + 0x2] 
168f:0a67: MOV AX,word ptr ES:[BX] 
168f:0a6a: MOV word ptr [BP + -0x2],DX 
168f:0a6d: MOV word ptr [BP + -0x4],AX 
168f:0a70: XOR AX,AX 
168f:0a72: PUSH AX 
168f:0a73: PUSH AX 
168f:0a74: MOV DX,word ptr [BP + 0xe] 
168f:0a77: MOV AX,word ptr [BP + 0xc] 
168f:0a7a: SUB AX,word ptr [BP + -0x4] 
168f:0a7d: SBB DX,word ptr [BP + -0x2] 
168f:0a80: PUSH DX 
168f:0a81: PUSH AX 
168f:0a82: MOV DX,word ptr [BP + 0x8] 
168f:0a85: MOV AX,BX 
168f:0a87: ADD AX,word ptr [BP + -0x4] 
168f:0a8a: PUSH DX 
168f:0a8b: PUSH AX 
168f:0a8c: PUSH CS 
168f:0a8d: CALL 0x1000:72c2 
168f:0a90: ADD SP,0xc 
168f:0a93: MOV SP,BP 
168f:0a95: POP BP 
168f:0a96: RETF 
