168f:0a97: PUSH BP 
168f:0a98: MOV BP,SP 
168f:0a9a: SUB SP,0x18 
168f:0a9d: MOV AX,0x3ed 
168f:0aa0: PUSH AX 
168f:0aa1: PUSH word ptr [0x423c] 
168f:0aa5: PUSH word ptr [0x423a] 
168f:0aa9: CALLF 0x2000:3181 
168f:0aae: ADD SP,0x6 
168f:0ab1: MOV word ptr [BP + -0x6],DX 
168f:0ab4: MOV word ptr [BP + -0x8],AX 
168f:0ab7: MOV DX,0xffff 
168f:0aba: MOV AX,DX 
168f:0abc: PUSH DX 
168f:0abd: PUSH AX 
168f:0abe: MOV AX,word ptr [BP + 0x6] 
168f:0ac1: CWD 
168f:0ac2: MOV CL,0x2 
168f:0ac4: CALLF 0x1000:0512 
168f:0ac9: PUSH DX 
168f:0aca: PUSH AX 
168f:0acb: PUSH word ptr [BP + -0x6] 
168f:0ace: PUSH word ptr [BP + -0x8] 
168f:0ad1: CALLF 0x2000:3156 
168f:0ad6: ADD SP,0xc 
168f:0ad9: XOR DX,DX 
168f:0adb: MOV AX,0x4 
168f:0ade: PUSH DX 
168f:0adf: PUSH AX 
168f:0ae0: PUSH SS 
168f:0ae1: LEA AX,[BP + -0x18] 
168f:0ae4: PUSH AX 
168f:0ae5: PUSH word ptr [BP + -0x6] 
168f:0ae8: PUSH word ptr [BP + -0x8] 
168f:0aeb: CALLF 0x2000:32e1 
168f:0af0: ADD SP,0xc 
168f:0af3: MOV DX,0xffff 
168f:0af6: MOV AX,DX 
168f:0af8: PUSH DX 
168f:0af9: PUSH AX 
168f:0afa: PUSH word ptr [BP + -0x16] 
168f:0afd: PUSH word ptr [BP + -0x18] 
168f:0b00: PUSH word ptr [BP + -0x6] 
168f:0b03: PUSH word ptr [BP + -0x8] 
168f:0b06: CALLF 0x2000:3156 
168f:0b0b: ADD SP,0xc 
168f:0b0e: XOR DX,DX 
168f:0b10: MOV AX,0x4 
168f:0b13: PUSH DX 
168f:0b14: PUSH AX 
168f:0b15: PUSH SS 
168f:0b16: LEA AX,[BP + -0x14] 
168f:0b19: PUSH AX 
168f:0b1a: PUSH word ptr [BP + -0x6] 
168f:0b1d: PUSH word ptr [BP + -0x8] 
168f:0b20: CALLF 0x2000:32e1 
168f:0b25: ADD SP,0xc 
168f:0b28: MOV DX,0xffff 
168f:0b2b: MOV AX,DX 
168f:0b2d: PUSH DX 
168f:0b2e: PUSH AX 
168f:0b2f: MOV AX,word ptr [BP + 0x8] 
168f:0b32: SHL AX,0x1 
168f:0b34: SHL AX,0x1 
168f:0b36: CWD 
168f:0b37: ADD AX,word ptr [BP + -0x18] 
168f:0b3a: ADC DX,word ptr [BP + -0x16] 
168f:0b3d: PUSH DX 
168f:0b3e: PUSH AX 
168f:0b3f: PUSH word ptr [BP + -0x6] 
168f:0b42: PUSH word ptr [BP + -0x8] 
168f:0b45: CALLF 0x2000:3156 
168f:0b4a: ADD SP,0xc 
168f:0b4d: XOR DX,DX 
168f:0b4f: MOV AX,0x4 
168f:0b52: PUSH DX 
168f:0b53: PUSH AX 
168f:0b54: PUSH SS 
168f:0b55: LEA AX,[BP + -0x10] 
168f:0b58: PUSH AX 
168f:0b59: PUSH word ptr [BP + -0x6] 
168f:0b5c: PUSH word ptr [BP + -0x8] 
168f:0b5f: CALLF 0x2000:32e1 
168f:0b64: ADD SP,0xc 
168f:0b67: XOR DX,DX 
168f:0b69: MOV AX,0x4 
168f:0b6c: PUSH DX 
168f:0b6d: PUSH AX 
168f:0b6e: PUSH SS 
168f:0b6f: LEA AX,[BP + -0xc] 
168f:0b72: PUSH AX 
168f:0b73: PUSH word ptr [BP + -0x6] 
168f:0b76: PUSH word ptr [BP + -0x8] 
168f:0b79: CALLF 0x2000:32e1 
168f:0b7e: ADD SP,0xc 
168f:0b81: MOV DX,0xffff 
168f:0b84: MOV AX,DX 
168f:0b86: PUSH DX 
168f:0b87: PUSH AX 
168f:0b88: MOV DX,word ptr [BP + -0x16] 
168f:0b8b: MOV AX,word ptr [BP + -0x18] 
168f:0b8e: ADD AX,word ptr [BP + -0x10] 
168f:0b91: ADC DX,word ptr [BP + -0xe] 
168f:0b94: PUSH DX 
168f:0b95: PUSH AX 
168f:0b96: PUSH word ptr [BP + -0x6] 
168f:0b99: PUSH word ptr [BP + -0x8] 
168f:0b9c: CALLF 0x2000:3156 
168f:0ba1: ADD SP,0xc 
168f:0ba4: MOV DX,word ptr [BP + -0xa] 
168f:0ba7: MOV AX,word ptr [BP + -0xc] 
168f:0baa: SUB AX,word ptr [BP + -0x10] 
168f:0bad: SBB DX,word ptr [BP + -0xe] 
168f:0bb0: ADD AX,0x1 
168f:0bb3: ADC DX,0x0 
168f:0bb6: MOV word ptr [BP + -0x2],DX 
168f:0bb9: MOV word ptr [BP + -0x4],AX 
168f:0bbc: PUSH DX 
168f:0bbd: PUSH AX 
168f:0bbe: PUSH word ptr [BP + 0xc] 
168f:0bc1: PUSH word ptr [BP + 0xa] 
168f:0bc4: PUSH word ptr [BP + -0x6] 
168f:0bc7: PUSH word ptr [BP + -0x8] 
168f:0bca: CALLF 0x2000:32e1 
168f:0bcf: ADD SP,0xc 
168f:0bd2: PUSH word ptr [BP + -0x6] 
168f:0bd5: PUSH word ptr [BP + -0x8] 
168f:0bd8: CALLF 0x2000:337d 
168f:0bdd: ADD SP,0x4 
168f:0be0: MOV DX,word ptr [BP + -0xe] 
168f:0be3: MOV AX,word ptr [BP + -0x10] 
168f:0be6: SUB AX,word ptr [BP + -0x14] 
168f:0be9: SBB DX,word ptr [BP + -0x12] 
168f:0bec: PUSH DX 
168f:0bed: PUSH AX 
168f:0bee: PUSH word ptr [BP + -0x2] 
168f:0bf1: PUSH word ptr [BP + -0x4] 
168f:0bf4: PUSH word ptr [BP + 0xc] 
168f:0bf7: PUSH word ptr [BP + 0xa] 
168f:0bfa: PUSH CS 
168f:0bfb: CALL 0x1000:72c2 
168f:0bfe: ADD SP,0xc 
168f:0c01: MOV DX,word ptr [BP + -0x2] 
168f:0c04: MOV AX,word ptr [BP + -0x4] 
168f:0c07: MOV SP,BP 
168f:0c09: POP BP 
168f:0c0a: RETF 
