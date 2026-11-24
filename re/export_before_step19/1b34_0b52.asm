1b34:0b52: PUSH BP 
1b34:0b53: MOV BP,SP 
1b34:0b55: SUB SP,0x8 
1b34:0b58: PUSH word ptr [0x60d4] 
1b34:0b5c: CALLF 0x1000:8e7c 
1b34:0b61: INC SP 
1b34:0b62: INC SP 
1b34:0b63: MOV word ptr [BP + -0x6],DX 
1b34:0b66: MOV word ptr [BP + -0x8],AX 
1b34:0b69: LES BX,[BP + -0x8] 
1b34:0b6c: CMP word ptr ES:[BX + 0x1e],-0x1 
1b34:0b71: JZ 0x1000:bec8 
1b34:0b73: MOV BX,AX 
1b34:0b75: MOV AX,word ptr ES:[BX + 0x1e] 
1b34:0b79: MOV word ptr [BP + -0x4],AX 
1b34:0b7c: MOV BX,word ptr [BP + -0x8] 
1b34:0b7f: MOV AX,word ptr ES:[BX + 0x20] 
1b34:0b83: MOV word ptr [BP + -0x2],AX 
1b34:0b86: JMP 0x1000:bee1 
1b34:0b88: LES BX,[BP + -0x8] 
1b34:0b8b: MOV AX,word ptr ES:[BX] 
1b34:0b8e: MOV word ptr [BP + -0x4],AX 
1b34:0b91: MOV AX,word ptr ES:[BX + 0x2] 
1b34:0b95: MOV DX,word ptr [0x5ef0] 
1b34:0b99: ADD DX,0x32 
1b34:0b9c: SUB AX,DX 
1b34:0b9e: MOV word ptr [BP + -0x2],AX 
1b34:0ba1: CMP word ptr [0x420e],0x0 
1b34:0ba6: JNZ 0x1000:bf18 
1b34:0ba8: MOV AX,word ptr [BP + -0x2] 
1b34:0bab: ADD AX,word ptr [0x5ef0] 
1b34:0baf: PUSH AX 
1b34:0bb0: MOV AX,word ptr [BP + -0x4] 
1b34:0bb3: ADD AX,word ptr [0x5eee] 
1b34:0bb7: ADD AX,word ptr [0x4600] 
1b34:0bbb: PUSH AX 
1b34:0bbc: MOV AX,word ptr [BP + -0x2] 
1b34:0bbf: SUB AX,word ptr [0x4600] 
1b34:0bc3: PUSH AX 
1b34:0bc4: MOV AX,[0x5eee] 
1b34:0bc7: ADD AX,word ptr [0x4600] 
1b34:0bcb: MOV DX,word ptr [BP + -0x4] 
1b34:0bce: SUB DX,AX 
1b34:0bd0: PUSH DX 
1b34:0bd1: PUSH CS 
1b34:0bd2: CALL 0x1000:b8a3 
1b34:0bd5: ADD SP,0x8 
1b34:0bd8: XOR AX,AX 
1b34:0bda: PUSH AX 
1b34:0bdb: PUSH word ptr [0x60a6] 
1b34:0bdf: PUSH word ptr [BP + -0x2] 
1b34:0be2: MOV AX,word ptr [BP + -0x4] 
1b34:0be5: INC AX 
1b34:0be6: PUSH AX 
1b34:0be7: PUSH word ptr [0x6088] 
1b34:0beb: PUSH word ptr [0x6086] 
1b34:0bef: PUSH CS 
1b34:0bf0: CALL 0x1000:b702 
1b34:0bf3: ADD SP,0xc 
1b34:0bf6: DEC word ptr [0x60c4] 
1b34:0bfa: CMP byte ptr [0x568],0x0 
1b34:0bff: JNZ 0x1000:bf67 
1b34:0c01: CMP word ptr [0x60c4],0x0 
1b34:0c06: JG 0x1000:bf67 
1b34:0c08: MOV AX,[0x3d52] 
1b34:0c0b: MOV [0x3d50],AX 
1b34:0c0e: OR AX,AX 
1b34:0c10: JZ 0x1000:bf63 
1b34:0c12: PUSH word ptr [0x5e56] 
1b34:0c16: PUSH word ptr [0x5e54] 
1b34:0c1a: PUSH CS 
1b34:0c1b: CALL 0x1000:b7c3 
1b34:0c1e: ADD SP,0x4 
1b34:0c21: JMP 0x1000:bf67 
1b34:0c23: PUSH CS 
1b34:0c24: CALL 0x1000:babc 
1b34:0c27: CMP byte ptr [0x568],0x1 
1b34:0c2c: JNZ 0x1000:bfb0 
1b34:0c2e: CMP word ptr [0x60c4],0x0 
1b34:0c33: JG 0x1000:bfb0 
1b34:0c35: MOV AX,[0x3d52] 
1b34:0c38: MOV [0x3d50],AX 
1b34:0c3b: OR AX,AX 
1b34:0c3d: JZ 0x1000:bf90 
1b34:0c3f: PUSH word ptr [0x5e56] 
1b34:0c43: PUSH word ptr [0x5e54] 
1b34:0c47: PUSH CS 
1b34:0c48: CALL 0x1000:b7c3 
1b34:0c4b: ADD SP,0x4 
1b34:0c4e: JMP 0x1000:bfb0 
1b34:0c50: CMP word ptr [0x427e],0x0 
1b34:0c55: JNZ 0x1000:bfa4 
1b34:0c57: CMP byte ptr [0x4626],0x0 
1b34:0c5c: JNZ 0x1000:bfa4 
1b34:0c5e: PUSH CS 
1b34:0c5f: CALL 0x1000:babc 
1b34:0c62: JMP 0x1000:bfb0 
1b34:0c64: MOV word ptr [0x60c4],0x2 
1b34:0c6a: MOV word ptr [0x3d50],0x1 
1b34:0c70: CMP byte ptr [0x568],0x2 
1b34:0c75: JNZ 0x1000:bfeb 
1b34:0c77: CMP word ptr [0x60c4],0x0 
1b34:0c7c: JG 0x1000:bfeb 
1b34:0c7e: MOV AX,[0x3d52] 
1b34:0c81: MOV [0x3d50],AX 
1b34:0c84: OR AX,AX 
1b34:0c86: JZ 0x1000:bfd9 
1b34:0c88: PUSH word ptr [0x5e56] 
1b34:0c8c: PUSH word ptr [0x5e54] 
1b34:0c90: PUSH CS 
1b34:0c91: CALL 0x1000:b7c3 
1b34:0c94: ADD SP,0x4 
1b34:0c97: JMP 0x1000:bfeb 
1b34:0c99: CMP word ptr [0x427e],0x0 
1b34:0c9e: JNZ 0x1000:bfeb 
1b34:0ca0: CMP byte ptr [0x4626],0x0 
1b34:0ca5: JNZ 0x1000:bfeb 
1b34:0ca7: PUSH CS 
1b34:0ca8: CALL 0x1000:babc 
1b34:0cab: MOV SP,BP 
1b34:0cad: POP BP 
1b34:0cae: RETF 
