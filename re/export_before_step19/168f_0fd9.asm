168f:0fd9: PUSH BP 
168f:0fda: MOV BP,SP 
168f:0fdc: SUB SP,0x4 
168f:0fdf: MOV AX,word ptr [BP + 0x6] 
168f:0fe2: MOV DX,0x34 
168f:0fe5: MUL DX 
168f:0fe7: MOV BX,AX 
168f:0fe9: ADD BX,0x2e54 
168f:0fed: MOV AX,DS 
168f:0fef: MOV ES,AX 
168f:0ff1: MOV word ptr [BP + -0x2],ES 
168f:0ff4: MOV word ptr [BP + -0x4],BX 
168f:0ff7: XOR AX,AX 
168f:0ff9: PUSH AX 
168f:0ffa: MOV AX,0x34 
168f:0ffd: PUSH AX 
168f:0ffe: PUSH word ptr [BP + -0x2] 
168f:1001: PUSH BX 
168f:1002: CALLF 0x2000:695a 
168f:1007: ADD SP,0x8 
168f:100a: LES BX,[BP + -0x4] 
168f:100d: MOV word ptr ES:[BX + 0x4],0x4 
168f:1013: MOV word ptr ES:[BX + 0x8],0x1 
168f:1019: XOR AX,AX 
168f:101b: PUSH AX 
168f:101c: PUSH word ptr [BP + -0x2] 
168f:101f: PUSH BX 
168f:1020: CALLF 0x1000:79a7 
168f:1025: ADD SP,0x6 
168f:1028: XOR AX,AX 
168f:102a: PUSH AX 
168f:102b: PUSH word ptr [BP + -0x2] 
168f:102e: PUSH word ptr [BP + -0x4] 
168f:1031: PUSH CS 
168f:1032: CALL 0x1000:7858 
168f:1035: ADD SP,0x6 
168f:1038: MOV AL,byte ptr [BP + 0x8] 
168f:103b: LES BX,[BP + -0x4] 
168f:103e: MOV byte ptr ES:[BX + 0xb],AL 
168f:1042: MOV byte ptr ES:[BX + 0x15],0x4 
168f:1047: MOV byte ptr ES:[BX + 0x16],0x2 
168f:104c: MOV byte ptr ES:[BX + 0xa],0x0 
168f:1051: MOV word ptr ES:[BX + 0x2e],0x13f 
168f:1057: MOV byte ptr ES:[BX + 0x31],0xc7 
168f:105c: MOV byte ptr ES:[BX + 0x32],0x1 
168f:1061: MOV word ptr ES:[BX + 0x1e],0xffff 
168f:1067: MOV word ptr ES:[BX + 0x20],0xffff 
168f:106d: MOV byte ptr ES:[BX + 0x14],0xff 
168f:1072: CMP word ptr [BP + 0x6],0x0 
168f:1076: JNZ 0x1000:796f 
168f:1078: MOV byte ptr ES:[BX + 0x1c],0x15 
168f:107d: JMP 0x1000:7978 
168f:107f: LES BX,[BP + -0x4] 
168f:1082: MOV word ptr ES:[BX + 0x1a],0xa 
168f:1088: MOV SP,BP 
168f:108a: POP BP 
168f:108b: RETF 
