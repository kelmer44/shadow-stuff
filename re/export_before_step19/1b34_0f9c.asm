1b34:0f9c: PUSH BP 
1b34:0f9d: MOV BP,SP 
1b34:0f9f: SUB SP,0x16 
1b34:0fa2: MOV AX,word ptr [BP + 0x6] 
1b34:0fa5: MOV DX,0x34 
1b34:0fa8: MUL DX 
1b34:0faa: MOV BX,AX 
1b34:0fac: ADD BX,0x2e54 
1b34:0fb0: MOV AX,DS 
1b34:0fb2: MOV ES,AX 
1b34:0fb4: MOV word ptr [BP + -0x14],ES 
1b34:0fb7: MOV word ptr [BP + -0x16],BX 
1b34:0fba: MOV AX,word ptr ES:[BX] 
1b34:0fbd: MOV word ptr [BP + -0xc],AX 
1b34:0fc0: MOV AX,word ptr ES:[BX + 0x2] 
1b34:0fc4: MOV word ptr [BP + -0xa],AX 
1b34:0fc7: MOV AL,byte ptr ES:[BX + 0x15] 
1b34:0fcb: MOV AH,0x0 
1b34:0fcd: MOV word ptr [BP + -0x8],AX 
1b34:0fd0: MOV AL,byte ptr ES:[BX + 0x16] 
1b34:0fd4: MOV AH,0x0 
1b34:0fd6: MOV word ptr [BP + -0x6],AX 
1b34:0fd9: MOV AL,byte ptr ES:[BX + 0xb] 
1b34:0fdd: CBW 
1b34:0fde: MOV DX,0x6 
1b34:0fe1: MUL DX 
1b34:0fe3: MOV BX,AX 
1b34:0fe5: ADD BX,0x3286 
1b34:0fe9: MOV AX,DS 
1b34:0feb: MOV ES,AX 
1b34:0fed: LES BX,ES:[BX + 0x2] 
1b34:0ff1: MOV word ptr [BP + -0x10],ES 
1b34:0ff4: MOV word ptr [BP + -0x12],BX 
1b34:0ff7: PUSH word ptr [BP + -0x10] 
1b34:0ffa: PUSH BX 
1b34:0ffb: LES BX,[BP + -0x16] 
1b34:0ffe: PUSH word ptr ES:[BX + 0xc] 
1b34:1002: PUSH CS 
1b34:1003: CALL 0x1000:c09c 
1b34:1006: ADD SP,0x6 
1b34:1009: INC AX 
1b34:100a: INC AX 
1b34:100b: MOV word ptr [BP + -0x2],DX 
1b34:100e: MOV word ptr [BP + -0x4],AX 
1b34:1011: LES BX,[BP + -0x16] 
1b34:1014: MOV AL,byte ptr ES:[BX + 0x31] 
1b34:1018: MOV AH,0x0 
1b34:101a: PUSH AX 
1b34:101b: PUSH word ptr ES:[BX + 0x2e] 
1b34:101f: MOV AL,byte ptr ES:[BX + 0x30] 
1b34:1023: MOV AH,0x0 
1b34:1025: PUSH AX 
1b34:1026: PUSH word ptr ES:[BX + 0x2c] 
1b34:102a: PUSH CS 
1b34:102b: CALL 0x1000:b67b 
1b34:102e: ADD SP,0x8 
1b34:1031: LES BX,[BP + -0x16] 
1b34:1034: CMP word ptr ES:[BX + 0x6],0x2 
1b34:1039: JNZ 0x1000:c3a9 
1b34:103b: PUSH word ptr ES:[BX + 0x12] 
1b34:103f: PUSH word ptr [BP + -0xa] 
1b34:1042: PUSH word ptr [BP + -0xc] 
1b34:1045: PUSH word ptr ES:[BX + 0x10] 
1b34:1049: PUSH word ptr ES:[BX + 0xe] 
1b34:104d: PUSH word ptr [BP + -0x2] 
1b34:1050: PUSH word ptr [BP + -0x4] 
1b34:1053: PUSH word ptr [BP + -0x10] 
1b34:1056: PUSH word ptr [BP + -0x12] 
1b34:1059: PUSH CS 
1b34:105a: CALL 0x1000:c0b5 
1b34:105d: ADD SP,0x12 
1b34:1060: LES BX,[BP + -0x16] 
1b34:1063: MOV word ptr ES:[BX + 0x10],AX 
1b34:1067: JMP 0x1000:c3f1 
1b34:1069: CMP word ptr [BP + 0x6],0x0 
1b34:106d: JNZ 0x1000:c3c4 
1b34:106f: CMP word ptr [0x3d40],0x0 
1b34:1074: JZ 0x1000:c3c4 
1b34:1076: LES BX,[BP + -0x16] 
1b34:1079: CMP word ptr ES:[BX + 0x8],0x1 
1b34:107e: JNZ 0x1000:c3c4 
1b34:1080: PUSH CS 
1b34:1081: CALL 0x1000:c25e 
1b34:1084: LES BX,[BP + -0x16] 
1b34:1087: MOV AX,word ptr ES:[BX + 0xe] 
1b34:108b: SHL AX,0x1 
1b34:108d: SHL AX,0x1 
1b34:108f: SHL AX,0x1 
1b34:1091: LES BX,[BP + -0x4] 
1b34:1094: ADD BX,AX 
1b34:1096: MOV AX,word ptr ES:[BX] 
1b34:1099: MOV word ptr [BP + -0xe],AX 
1b34:109c: PUSH word ptr [BP + -0x10] 
1b34:109f: PUSH word ptr [BP + -0x12] 
1b34:10a2: PUSH word ptr [BP + -0xa] 
1b34:10a5: PUSH word ptr [BP + -0xc] 
1b34:10a8: PUSH AX 
1b34:10a9: CALLF 0x2000:0c43 
1b34:10ae: ADD SP,0xa 
1b34:10b1: PUSH CS 
1b34:10b2: CALL 0x1000:b69a 
1b34:10b5: MOV SP,BP 
1b34:10b7: POP BP 
1b34:10b8: RETF 
