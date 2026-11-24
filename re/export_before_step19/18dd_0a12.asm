18dd:0a12: PUSH BP 
18dd:0a13: MOV BP,SP 
18dd:0a15: SUB SP,0x4 
18dd:0a18: MOV AX,word ptr [BP + 0x6] 
18dd:0a1b: MOV CL,0x4 
18dd:0a1d: SHL AX,CL 
18dd:0a1f: MOV word ptr [BP + -0x4],AX 
18dd:0a22: MOV DX,0x3 
18dd:0a25: MUL DX 
18dd:0a27: MOV word ptr [BP + -0x2],AX 
18dd:0a2a: MOV AX,0x10 
18dd:0a2d: PUSH AX 
18dd:0a2e: PUSH word ptr [BP + 0x8] 
18dd:0a31: MOV DX,word ptr [0x5e60] 
18dd:0a35: MOV AX,[0x5e5e] 
18dd:0a38: ADD AX,word ptr [BP + -0x2] 
18dd:0a3b: PUSH DX 
18dd:0a3c: PUSH AX 
18dd:0a3d: MOV DX,word ptr [0x5e78] 
18dd:0a41: MOV AX,[0x5e76] 
18dd:0a44: ADD AX,word ptr [BP + -0x2] 
18dd:0a47: PUSH DX 
18dd:0a48: PUSH AX 
18dd:0a49: CALLF 0x2000:073e 
18dd:0a4e: ADD SP,0xc 
18dd:0a51: CALLF 0x2000:07b7 
18dd:0a56: MOV AX,0x10 
18dd:0a59: PUSH AX 
18dd:0a5a: PUSH word ptr [BP + -0x4] 
18dd:0a5d: MOV DX,word ptr [0x5e60] 
18dd:0a61: MOV AX,[0x5e5e] 
18dd:0a64: ADD AX,word ptr [BP + -0x2] 
18dd:0a67: PUSH DX 
18dd:0a68: PUSH AX 
18dd:0a69: CALLF 0x2000:560d 
18dd:0a6e: ADD SP,0x8 
18dd:0a71: MOV SP,BP 
18dd:0a73: POP BP 
18dd:0a74: RETF 
