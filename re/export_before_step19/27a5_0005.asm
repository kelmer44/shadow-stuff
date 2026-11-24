27a5:0005: PUSH BP 
27a5:0006: MOV BP,SP 
27a5:0008: SUB SP,0x12 
27a5:000b: PUSH SI 
27a5:000c: PUSH DI 
27a5:000d: PUSH BP 
27a5:000e: PUSH DS 
27a5:000f: PUSHF 
27a5:0010: LEA CX,[BP + -0xe] 
27a5:0013: MOV word ptr [BP + -0x12],CX 
27a5:0016: MOV word ptr [BP + -0x10],SS 
27a5:0019: MOV word ptr [BP + -0xe],0x6e8b 
27a5:001e: MOV byte ptr [BP + -0xc],0xe2 
27a5:0022: MOV byte ptr [BP + -0xb],0xcd 
27a5:0026: MOV AX,word ptr [BP + 0x6] 
27a5:0029: MOV byte ptr [BP + -0xa],AL 
27a5:002c: CMP AL,0x25 
27a5:002e: JC 0x2000:7a9d 
27a5:0030: CMP AL,0x26 
27a5:0032: JA 0x2000:7a9d 
27a5:0034: MOV byte ptr [BP + -0x9],0x36 
27a5:0038: MOV word ptr [BP + -0x8],0x68f 
27a5:003d: MOV word ptr [BP + -0x6],CX 
27a5:0040: MOV byte ptr [BP + -0x4],0xca 
27a5:0044: MOV word ptr [BP + -0x3],0x2 
27a5:0049: JMP 0x2000:7aa6 
27a5:004c: IRET 
27a5:004d: MOV byte ptr [BP + -0x9],0xca 
27a5:0051: MOV word ptr [BP + -0x8],0x2 
27a5:0056: LDS DI,[BP + 0x8] 
27a5:0059: PUSH DS 
27a5:005a: PUSH DI 
27a5:005b: MOV AX,word ptr [DI] 
27a5:005d: MOV BX,word ptr [DI + 0x2] 
27a5:0060: MOV CX,word ptr [DI + 0x4] 
27a5:0063: MOV DX,word ptr [DI + 0x6] 
27a5:0066: PUSH word ptr [DI + 0x8] 
27a5:0069: MOV SI,word ptr [DI + 0xa] 
27a5:006c: MOV ES,word ptr [DI + 0x10] 
27a5:006f: LDS DI,[DI + 0xc] 
27a5:0072: CALLF [BP + -0x12] 
27a5:0075: PUSH DS 
27a5:0076: PUSH DI 
27a5:0077: PUSH BP 
27a5:0078: PUSHF 
27a5:0079: MOV BP,SP 
27a5:007b: LDS DI,[BP + 0x8] 
27a5:007e: MOV word ptr [DI],AX 
27a5:0080: MOV word ptr [DI + 0x2],BX 
27a5:0083: MOV word ptr [DI + 0x4],CX 
27a5:0086: MOV word ptr [DI + 0x6],DX 
27a5:0089: MOV word ptr [DI + 0xa],SI 
27a5:008c: MOV word ptr [DI + 0x10],ES 
27a5:008f: POP word ptr [DI + 0x12] 
27a5:0092: POP word ptr [DI + 0x8] 
27a5:0095: POP word ptr [DI + 0xc] 
27a5:0098: POP word ptr [DI + 0xe] 
27a5:009b: ADD SP,0x4 
27a5:009e: PUSH CS 
27a5:009f: CALL 0x2000:7a9c 
27a5:00a2: POP DS 
27a5:00a3: POP BP 
27a5:00a4: POP DI 
27a5:00a5: POP SI 
27a5:00a6: MOV SP,BP 
27a5:00a8: POP BP 
27a5:00a9: RETF 
