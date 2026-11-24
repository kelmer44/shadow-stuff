262e:0009: PUSH BP 
262e:000a: MOV BP,SP 
262e:000c: PUSH SI 
262e:000d: PUSH DI 
262e:000e: MOV SI,word ptr [BP + 0x10] 
262e:0011: MOV DI,word ptr [BP + 0xe] 
262e:0014: LES BX,[BP + 0x6] 
262e:0017: MOV AX,word ptr ES:[BX + 0x12] 
262e:001b: MOV DX,word ptr [BP + 0x6] 
262e:001e: CMP AX,DX 
262e:0020: JNZ 0x2000:630d 
262e:0022: CMP DI,0x2 
262e:0025: JG 0x2000:630d 
262e:0027: CMP SI,0x7fff 
262e:002b: JBE 0x2000:6313 
262e:002d: MOV AX,0xffff 
262e:0030: JMP 0x2000:6427 
262e:0033: CMP word ptr [0x5cbc],0x0 
262e:0038: JNZ 0x2000:632e 
262e:003a: MOV AX,word ptr [BP + 0x6] 
262e:003d: MOV BX,0x5b12 
262e:0040: MOV CX,DS 
262e:0042: CMP AX,BX 
262e:0044: JNZ 0x2000:632e 
262e:0046: MOV word ptr [0x5cbc],0x1 
262e:004c: JMP 0x2000:6347 
262e:004e: CMP word ptr [0x5cba],0x0 
262e:0053: JNZ 0x2000:6347 
262e:0055: MOV AX,word ptr [BP + 0x6] 
262e:0058: MOV BX,0x5afe 
262e:005b: MOV CX,DS 
262e:005d: CMP AX,BX 
262e:005f: JNZ 0x2000:6347 
262e:0061: MOV word ptr [0x5cba],0x1 
262e:0067: LES BX,[BP + 0x6] 
262e:006a: CMP word ptr ES:[BX],0x0 
262e:006e: JZ 0x2000:6366 
262e:0070: MOV AX,0x1 
262e:0073: PUSH AX 
262e:0074: XOR AX,AX 
262e:0076: PUSH AX 
262e:0077: PUSH AX 
262e:0078: PUSH word ptr [BP + 0x8] 
262e:007b: PUSH word ptr [BP + 0x6] 
262e:007e: CALLF 0x2000:61a5 
262e:0083: ADD SP,0xa 
262e:0086: LES BX,[BP + 0x6] 
262e:0089: TEST word ptr ES:[BX + 0x2],0x4 
262e:008f: JZ 0x2000:6383 
262e:0091: LES BX,[BP + 0x6] 
262e:0094: PUSH word ptr ES:[BX + 0xa] 
262e:0098: PUSH word ptr ES:[BX + 0x8] 
262e:009c: CALLF 0x2000:735d 
262e:00a1: POP CX 
262e:00a2: POP CX 
262e:00a3: LES BX,[BP + 0x6] 
262e:00a6: AND word ptr ES:[BX + 0x2],0xfff3 
262e:00ac: LES BX,[BP + 0x6] 
262e:00af: MOV word ptr ES:[BX + 0x6],0x0 
262e:00b5: MOV DX,word ptr [BP + 0x8] 
262e:00b8: MOV AX,word ptr [BP + 0x6] 
262e:00bb: ADD AX,0x5 
262e:00be: LES BX,[BP + 0x6] 
262e:00c1: MOV word ptr ES:[BX + 0xa],DX 
262e:00c5: MOV word ptr ES:[BX + 0x8],AX 
262e:00c9: LES BX,[BP + 0x6] 
262e:00cc: MOV word ptr ES:[BX + 0xe],DX 
262e:00d0: MOV word ptr ES:[BX + 0xc],AX 
262e:00d4: CMP DI,0x2 
262e:00d7: JZ 0x2000:6423 
262e:00d9: OR SI,SI 
262e:00db: JBE 0x2000:6423 
262e:00dd: MOV word ptr [0x5ae2],0x2648 
262e:00e3: MOV word ptr [0x5ae0],0x2 
262e:00e9: MOV AX,word ptr [BP + 0xa] 
262e:00ec: OR AX,word ptr [BP + 0xc] 
262e:00ef: JNZ 0x2000:63f2 
262e:00f1: PUSH SI 
262e:00f2: CALLF 0x2000:5ae8 
262e:00f7: POP CX 
262e:00f8: MOV word ptr [BP + 0xc],DX 
262e:00fb: MOV word ptr [BP + 0xa],AX 
262e:00fe: OR DX,AX 
262e:0100: JZ 0x2000:63ed 
262e:0102: LES BX,[BP + 0x6] 
262e:0105: OR word ptr ES:[BX + 0x2],0x4 
262e:010b: JMP 0x2000:63f2 
262e:010d: MOV AX,0xffff 
262e:0110: JMP 0x2000:6427 
262e:0112: MOV DX,word ptr [BP + 0xc] 
262e:0115: MOV AX,word ptr [BP + 0xa] 
262e:0118: LES BX,[BP + 0x6] 
262e:011b: MOV word ptr ES:[BX + 0xe],DX 
262e:011f: MOV word ptr ES:[BX + 0xc],AX 
262e:0123: LES BX,[BP + 0x6] 
262e:0126: MOV word ptr ES:[BX + 0xa],DX 
262e:012a: MOV word ptr ES:[BX + 0x8],AX 
262e:012e: LES BX,[BP + 0x6] 
262e:0131: MOV word ptr ES:[BX + 0x6],SI 
262e:0135: CMP DI,0x1 
262e:0138: JNZ 0x2000:6423 
262e:013a: LES BX,[BP + 0x6] 
262e:013d: OR word ptr ES:[BX + 0x2],0x8 
262e:0143: XOR AX,AX 
262e:0145: JMP 0x2000:6427 
262e:0147: POP DI 
262e:0148: POP SI 
262e:0149: POP BP 
262e:014a: RETF 
