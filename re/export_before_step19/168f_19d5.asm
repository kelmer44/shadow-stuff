168f:19d5: PUSH BP 
168f:19d6: MOV BP,SP 
168f:19d8: SUB SP,0x12 
168f:19db: MOV AX,word ptr [BP + 0x6] 
168f:19de: MOV DX,0x34 
168f:19e1: MUL DX 
168f:19e3: MOV BX,AX 
168f:19e5: ADD BX,0x2e54 
168f:19e9: MOV AX,DS 
168f:19eb: MOV ES,AX 
168f:19ed: MOV word ptr [BP + -0x2],ES 
168f:19f0: MOV word ptr [BP + -0x4],BX 
168f:19f3: CMP word ptr ES:[BX + 0x4],0x4 
168f:19f8: JZ 0x1000:82ef 
168f:19fa: XOR AX,AX 
168f:19fc: JMP 0x1000:8415 
168f:19ff: LES BX,[BP + -0x4] 
168f:1a02: MOV AX,word ptr ES:[BX] 
168f:1a05: MOV word ptr [BP + -0x12],AX 
168f:1a08: MOV AX,word ptr ES:[BX + 0x2] 
168f:1a0c: MOV word ptr [BP + -0x10],AX 
168f:1a0f: MOV AL,byte ptr ES:[BX + 0xb] 
168f:1a13: CBW 
168f:1a14: MOV DX,0x6 
168f:1a17: MUL DX 
168f:1a19: MOV BX,AX 
168f:1a1b: ADD BX,0x3286 
168f:1a1f: MOV AX,DS 
168f:1a21: MOV ES,AX 
168f:1a23: PUSH word ptr ES:[BX + 0x4] 
168f:1a27: PUSH word ptr ES:[BX + 0x2] 
168f:1a2b: LES BX,[BP + -0x4] 
168f:1a2e: PUSH word ptr ES:[BX + 0xc] 
168f:1a32: CALLF 0x1000:c09c 
168f:1a37: ADD SP,0x6 
168f:1a3a: INC AX 
168f:1a3b: INC AX 
168f:1a3c: MOV word ptr [BP + -0x8],DX 
168f:1a3f: MOV word ptr [BP + -0xa],AX 
168f:1a42: LES BX,[BP + -0x4] 
168f:1a45: MOV AX,word ptr ES:[BX + 0xe] 
168f:1a49: SHL AX,0x1 
168f:1a4b: SHL AX,0x1 
168f:1a4d: INC AX 
168f:1a4e: INC AX 
168f:1a4f: SHL AX,0x1 
168f:1a51: LES BX,[BP + -0xa] 
168f:1a54: ADD BX,AX 
168f:1a56: MOV AX,word ptr ES:[BX] 
168f:1a59: MOV word ptr [BP + -0xe],AX 
168f:1a5c: LES BX,[BP + -0x4] 
168f:1a5f: MOV AX,word ptr ES:[BX + 0xe] 
168f:1a63: SHL AX,0x1 
168f:1a65: SHL AX,0x1 
168f:1a67: ADD AX,0x3 
168f:1a6a: SHL AX,0x1 
168f:1a6c: LES BX,[BP + -0xa] 
168f:1a6f: ADD BX,AX 
168f:1a71: MOV AX,word ptr ES:[BX] 
168f:1a74: MOV word ptr [BP + -0xc],AX 
168f:1a77: PUSH SS 
168f:1a78: LEA AX,[BP + -0xc] 
168f:1a7b: PUSH AX 
168f:1a7c: PUSH SS 
168f:1a7d: LEA AX,[BP + -0xe] 
168f:1a80: PUSH AX 
168f:1a81: LES BX,[BP + -0x4] 
168f:1a84: PUSH word ptr ES:[BX + 0x8] 
168f:1a88: PUSH CS 
168f:1a89: CALL 0x1000:8243 
168f:1a8c: ADD SP,0xa 
168f:1a8f: MOV AX,word ptr [BP + -0xe] 
168f:1a92: ADD word ptr [BP + -0x12],AX 
168f:1a95: MOV AX,word ptr [BP + -0xc] 
168f:1a98: ADD word ptr [BP + -0x10],AX 
168f:1a9b: LES BX,[BP + -0x4] 
168f:1a9e: TEST word ptr ES:[BX + 0x22],0x3 
168f:1aa4: JZ 0x1000:83ab 
168f:1aa6: PUSH SS 
168f:1aa7: LEA AX,[BP + -0x10] 
168f:1aaa: PUSH AX 
168f:1aab: PUSH SS 
168f:1aac: LEA AX,[BP + -0x12] 
168f:1aaf: PUSH AX 
168f:1ab0: PUSH word ptr [BP + -0x2] 
168f:1ab3: PUSH BX 
168f:1ab4: PUSH CS 
168f:1ab5: CALL 0x1000:815c 
168f:1ab8: ADD SP,0xc 
168f:1abb: LES BX,[BP + -0x4] 
168f:1abe: CMP byte ptr ES:[BX + 0x17],0x8 
168f:1ac3: JZ 0x1000:8402 
168f:1ac5: PUSH word ptr ES:[BX + 0x8] 
168f:1ac9: MOV AL,byte ptr ES:[BX + 0x16] 
168f:1acd: MOV AH,0x0 
168f:1acf: PUSH AX 
168f:1ad0: MOV AL,byte ptr ES:[BX + 0x15] 
168f:1ad4: MOV AH,0x0 
168f:1ad6: PUSH AX 
168f:1ad7: PUSH word ptr [BP + -0x10] 
168f:1ada: PUSH word ptr [BP + -0x12] 
168f:1add: PUSH word ptr [BP + 0x6] 
168f:1ae0: CALLF 0x1000:d330 
168f:1ae5: ADD SP,0xc 
168f:1ae8: MOV word ptr [BP + -0x6],AX 
168f:1aeb: OR AX,AX 
168f:1aed: JZ 0x1000:83fa 
168f:1aef: PUSH AX 
168f:1af0: PUSH word ptr [BP + 0x6] 
168f:1af3: PUSH word ptr [BP + -0x2] 
168f:1af6: PUSH word ptr [BP + -0x4] 
168f:1af9: CALLF 0x1000:d3c6 
168f:1afe: ADD SP,0x8 
168f:1b01: MOV word ptr [BP + -0x6],AX 
168f:1b04: OR AX,AX 
168f:1b06: JNZ 0x1000:8402 
168f:1b08: JMP 0x1000:8415 
168f:1b0a: LES BX,[BP + -0x4] 
168f:1b0d: MOV byte ptr ES:[BX + 0x17],0x0 
168f:1b12: MOV AX,word ptr [BP + -0x12] 
168f:1b15: LES BX,[BP + -0x4] 
168f:1b18: MOV word ptr ES:[BX],AX 
168f:1b1b: MOV AX,word ptr [BP + -0x10] 
168f:1b1e: MOV word ptr ES:[BX + 0x2],AX 
168f:1b22: MOV AX,0x1 
168f:1b25: MOV SP,BP 
168f:1b27: POP BP 
168f:1b28: RETF 
