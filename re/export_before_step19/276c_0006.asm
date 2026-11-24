276c:0006: PUSH BP 
276c:0007: MOV BP,SP 
276c:0009: SUB SP,0x8 
276c:000c: PUSH SI 
276c:000d: MOV SI,0x1 
276c:0010: MOV DX,word ptr [BP + 0x10] 
276c:0013: MOV AX,word ptr [BP + 0xe] 
276c:0016: MOV word ptr [BP + -0x6],DX 
276c:0019: MOV word ptr [BP + -0x8],AX 
276c:001c: OR DX,AX 
276c:001e: JZ 0x2000:7714 
276c:0020: XOR SI,SI 
276c:0022: JMP 0x2000:76fc 
276c:0024: LES BX,[BP + -0x8] 
276c:0027: ADD word ptr [BP + -0x8],0x4 
276c:002b: PUSH word ptr ES:[BX + 0x2] 
276c:002f: PUSH word ptr ES:[BX] 
276c:0032: CALLF 0x2000:68be 
276c:0037: POP CX 
276c:0038: POP CX 
276c:0039: INC AX 
276c:003a: ADD SI,AX 
276c:003c: LES BX,[BP + -0x8] 
276c:003f: MOV AX,word ptr ES:[BX] 
276c:0042: OR AX,word ptr ES:[BX + 0x2] 
276c:0046: JZ 0x2000:7714 
276c:0048: LES BX,[BP + -0x8] 
276c:004b: LES BX,ES:[BX] 
276c:004e: CMP byte ptr ES:[BX],0x0 
276c:0052: JNZ 0x2000:76e4 
276c:0054: INC SI 
276c:0055: MOV AX,word ptr [BP + 0xa] 
276c:0058: OR AX,word ptr [BP + 0xc] 
276c:005b: JZ 0x2000:772f 
276c:005d: PUSH word ptr [BP + 0xc] 
276c:0060: PUSH word ptr [BP + 0xa] 
276c:0063: CALLF 0x2000:68be 
276c:0068: POP CX 
276c:0069: POP CX 
276c:006a: ADD AX,0x3 
276c:006d: ADD SI,AX 
276c:006f: CMP SI,0x2000 
276c:0073: JC 0x2000:773c 
276c:0075: XOR DX,DX 
276c:0077: XOR AX,AX 
276c:0079: JMP 0x2000:7818 
276c:007c: MOV AX,SI 
276c:007e: ADD AX,0xf 
276c:0081: PUSH AX 
276c:0082: CALLF 0x2000:5ae8 
276c:0087: POP CX 
276c:0088: MOV word ptr [BP + -0x2],DX 
276c:008b: MOV word ptr [BP + -0x4],AX 
276c:008e: OR DX,AX 
276c:0090: JNZ 0x2000:7755 
276c:0092: JMP 0x2000:7812 
276c:0095: MOV DX,word ptr [BP + -0x2] 
276c:0098: MOV AX,word ptr [BP + -0x4] 
276c:009b: LES BX,[BP + 0x6] 
276c:009e: MOV word ptr ES:[BX + 0x2],DX 
276c:00a2: MOV word ptr ES:[BX],AX 
276c:00a5: ADD word ptr [BP + -0x4],0xf 
276c:00a9: AND word ptr [BP + -0x4],0xfff0 
276c:00ae: MOV DX,word ptr [BP + 0x10] 
276c:00b1: MOV AX,word ptr [BP + 0xe] 
276c:00b4: MOV word ptr [BP + -0x6],DX 
276c:00b7: MOV word ptr [BP + -0x8],AX 
276c:00ba: OR DX,AX 
276c:00bc: JZ 0x2000:77c4 
276c:00be: JMP 0x2000:77ac 
276c:00c0: LES BX,[BP + -0x8] 
276c:00c3: ADD word ptr [BP + -0x8],0x4 
276c:00c7: PUSH word ptr ES:[BX + 0x2] 
276c:00cb: PUSH word ptr ES:[BX] 
276c:00ce: PUSH word ptr [BP + -0x2] 
276c:00d1: PUSH word ptr [BP + -0x4] 
276c:00d4: CALLF 0x2000:7ba6 
276c:00d9: ADD SP,0x8 
276c:00dc: MOV word ptr [BP + -0x2],DX 
276c:00df: MOV word ptr [BP + -0x4],AX 
276c:00e2: LES BX,[BP + -0x4] 
276c:00e5: MOV byte ptr ES:[BX],0x0 
276c:00e9: INC word ptr [BP + -0x4] 
276c:00ec: LES BX,[BP + -0x8] 
276c:00ef: MOV AX,word ptr ES:[BX] 
276c:00f2: OR AX,word ptr ES:[BX + 0x2] 
276c:00f6: JZ 0x2000:77c4 
276c:00f8: LES BX,[BP + -0x8] 
276c:00fb: LES BX,ES:[BX] 
276c:00fe: CMP byte ptr ES:[BX],0x0 
276c:0102: JNZ 0x2000:7780 
276c:0104: LES BX,[BP + -0x4] 
276c:0107: MOV byte ptr ES:[BX],0x0 
276c:010b: INC word ptr [BP + -0x4] 
276c:010e: MOV AX,word ptr [BP + 0xa] 
276c:0111: OR AX,word ptr [BP + 0xc] 
276c:0114: JZ 0x2000:7806 
276c:0116: LES BX,[BP + -0x4] 
276c:0119: MOV word ptr ES:[BX],0x1 
276c:011e: ADD word ptr [BP + -0x4],0x2 
276c:0122: PUSH word ptr [BP + 0xc] 
276c:0125: PUSH word ptr [BP + 0xa] 
276c:0128: PUSH word ptr [BP + -0x2] 
276c:012b: PUSH word ptr [BP + -0x4] 
276c:012e: CALLF 0x2000:7ba6 
276c:0133: ADD SP,0x8 
276c:0136: MOV word ptr [BP + -0x2],DX 
276c:0139: MOV word ptr [BP + -0x4],AX 
276c:013c: LES BX,[BP + -0x4] 
276c:013f: MOV byte ptr ES:[BX],0x0 
276c:0143: INC word ptr [BP + -0x4] 
276c:0146: MOV DX,word ptr [BP + -0x2] 
276c:0149: MOV AX,word ptr [BP + -0x4] 
276c:014c: SUB AX,SI 
276c:014e: JMP 0x2000:7818 
2781:0002: XOR DX,DX 
2781:0004: XOR AX,AX 
2781:0006: JMP 0x2000:7818 
2781:0008: POP SI 
2781:0009: MOV SP,BP 
2781:000b: POP BP 
2781:000c: RETF 0xc 
