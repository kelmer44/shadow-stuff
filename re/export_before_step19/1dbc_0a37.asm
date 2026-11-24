1dbc:0a37: PUSH BP 
1dbc:0a38: MOV BP,SP 
1dbc:0a3a: SUB SP,0xa 
1dbc:0a3d: CALLF 0x1000:6ae2 
1dbc:0a42: LES BX,[0x60cc] 
1dbc:0a46: MOV word ptr [BP + -0x8],ES 
1dbc:0a49: MOV word ptr [BP + -0xa],BX 
1dbc:0a4c: XOR DX,DX 
1dbc:0a4e: MOV AX,0x2 
1dbc:0a51: PUSH DX 
1dbc:0a52: PUSH AX 
1dbc:0a53: MOV AX,0x3d2c 
1dbc:0a56: MOV DX,DS 
1dbc:0a58: MOV BX,0x2dee 
1dbc:0a5b: MOV CX,DS 
1dbc:0a5d: XOR DX,DX 
1dbc:0a5f: SUB AX,BX 
1dbc:0a61: SBB DX,0x0 
1dbc:0a64: PUSH DX 
1dbc:0a65: PUSH AX 
1dbc:0a66: CALLF 0x1000:0451 
1dbc:0a6b: SHL AX,0x1 
1dbc:0a6d: MOV word ptr [BP + -0x6],AX 
1dbc:0a70: PUSH AX 
1dbc:0a71: PUSH word ptr [BP + -0x8] 
1dbc:0a74: PUSH word ptr [BP + -0xa] 
1dbc:0a77: PUSH DS 
1dbc:0a78: MOV AX,0x2dee 
1dbc:0a7b: PUSH AX 
1dbc:0a7c: CALLF 0x2000:699f 
1dbc:0a81: ADD SP,0xa 
1dbc:0a84: PUSH word ptr [BP + -0x6] 
1dbc:0a87: PUSH word ptr [BP + -0x8] 
1dbc:0a8a: PUSH word ptr [BP + -0xa] 
1dbc:0a8d: PUSH CS 
1dbc:0a8e: CALL 0x1000:e26b 
1dbc:0a91: ADD SP,0x6 
1dbc:0a94: MOV AX,word ptr [BP + -0x6] 
1dbc:0a97: CWD 
1dbc:0a98: PUSH DX 
1dbc:0a99: PUSH AX 
1dbc:0a9a: PUSH word ptr [BP + -0x8] 
1dbc:0a9d: PUSH word ptr [BP + -0xa] 
1dbc:0aa0: PUSH word ptr [BP + 0x8] 
1dbc:0aa3: PUSH word ptr [BP + 0x6] 
1dbc:0aa6: CALLF 0x2000:3264 
1dbc:0aab: ADD SP,0xc 
1dbc:0aae: MOV word ptr [BP + -0x2],DX 
1dbc:0ab1: MOV word ptr [BP + -0x4],AX 
1dbc:0ab4: MOV AX,word ptr [BP + -0x6] 
1dbc:0ab7: CWD 
1dbc:0ab8: CMP DX,word ptr [BP + -0x2] 
1dbc:0abb: JNZ 0x1000:e682 
1dbc:0abd: CMP AX,word ptr [BP + -0x4] 
1dbc:0ac0: JZ 0x1000:e686 
1dbc:0ac2: XOR AX,AX 
1dbc:0ac4: JMP 0x1000:e689 
1dbc:0ac6: MOV AX,0x1 
1dbc:0ac9: MOV SP,BP 
1dbc:0acb: POP BP 
1dbc:0acc: RETF 
