15d7:003f: PUSH BP 
15d7:0040: MOV BP,SP 
15d7:0042: SUB SP,0x10 
15d7:0045: PUSH SI 
15d7:0046: PUSH DS 
15d7:0047: MOV AX,0x5d6e 
15d7:004a: PUSH AX 
15d7:004b: CALLF 0x2000:7840 
15d7:0050: POP CX 
15d7:0051: POP CX 
15d7:0052: MOV word ptr [BP + -0x2],DX 
15d7:0055: MOV word ptr [BP + -0x4],AX 
15d7:0058: OR DX,AX 
15d7:005a: JNZ 0x1000:5dd8 
15d7:005c: MOV word ptr [0x7f],0x2 
15d7:0062: MOV AX,0xffff 
15d7:0065: JMP 0x1000:5ef4 
15d7:0068: PUSH word ptr [BP + 0x8] 
15d7:006b: PUSH word ptr [BP + 0x6] 
15d7:006e: CALLF 0x2000:68be 
15d7:0073: POP CX 
15d7:0074: POP CX 
15d7:0075: MOV SI,AX 
15d7:0077: ADD SI,0x5 
15d7:007a: CMP SI,0x80 
15d7:007e: JG 0x1000:5e01 
15d7:0080: PUSH SI 
15d7:0081: CALLF 0x2000:5ae8 
15d7:0086: POP CX 
15d7:0087: MOV word ptr [BP + -0xe],DX 
15d7:008a: MOV word ptr [BP + -0x10],AX 
15d7:008d: OR DX,AX 
15d7:008f: JNZ 0x1000:5e0d 
15d7:0091: MOV word ptr [0x7f],0x8 
15d7:0097: MOV AX,0xffff 
15d7:009a: JMP 0x1000:5ef4 
15d7:009d: CMP SI,0x5 
15d7:00a0: JNZ 0x1000:5e23 
15d7:00a2: LES BX,[BP + -0x10] 
15d7:00a5: MOV byte ptr ES:[BX],0x0 
15d7:00a9: LES BX,[BP + -0x10] 
15d7:00ac: MOV byte ptr ES:[BX + 0x1],0xd 
15d7:00b1: JMP 0x1000:5e7e 
15d7:00b3: MOV AX,SI 
15d7:00b5: ADD AL,0xfe 
15d7:00b7: LES BX,[BP + -0x10] 
15d7:00ba: MOV byte ptr ES:[BX],AL 
15d7:00bd: INC word ptr [BP + -0x10] 
15d7:00c0: CALLF 0x2000:78b3 
15d7:00c5: LES BX,[BP + -0x10] 
15d7:00c8: MOV byte ptr ES:[BX],AL 
15d7:00cb: INC word ptr [BP + -0x10] 
15d7:00ce: PUSH DS 
15d7:00cf: MOV AX,0x5d76 
15d7:00d2: PUSH AX 
15d7:00d3: PUSH word ptr [BP + -0xe] 
15d7:00d6: PUSH word ptr [BP + -0x10] 
15d7:00d9: CALLF 0x2000:7ba6 
15d7:00de: ADD SP,0x8 
15d7:00e1: MOV word ptr [BP + -0xe],DX 
15d7:00e4: MOV word ptr [BP + -0x10],AX 
15d7:00e7: PUSH word ptr [BP + 0x8] 
15d7:00ea: PUSH word ptr [BP + 0x6] 
15d7:00ed: PUSH word ptr [BP + -0xe] 
15d7:00f0: PUSH word ptr [BP + -0x10] 
15d7:00f3: CALLF 0x2000:7ba6 
15d7:00f8: ADD SP,0x8 
15d7:00fb: MOV word ptr [BP + -0xe],DX 
15d7:00fe: MOV word ptr [BP + -0x10],AX 
15d7:0101: LES BX,[BP + -0x10] 
15d7:0104: MOV byte ptr ES:[BX],0xd 
15d7:0108: INC word ptr [BP + -0x10] 
15d7:010b: SUB word ptr [BP + -0x10],SI 
15d7:010e: PUSH word ptr [0x73] 
15d7:0112: PUSH word ptr [0x71] 
15d7:0116: PUSH word ptr [BP + -0x2] 
15d7:0119: PUSH word ptr [BP + -0x4] 
15d7:011c: PUSH SS 
15d7:011d: LEA AX,[BP + -0x8] 
15d7:0120: PUSH AX 
15d7:0121: CALLF 0x2000:76c6 
15d7:0126: MOV word ptr [BP + -0xa],DX 
15d7:0129: MOV word ptr [BP + -0xc],AX 
15d7:012c: OR DX,AX 
15d7:012e: JNZ 0x1000:5eb8 
15d7:0130: MOV word ptr [0x7f],0x8 
15d7:0136: PUSH word ptr [BP + -0xe] 
15d7:0139: PUSH word ptr [BP + -0x10] 
15d7:013c: CALLF 0x2000:735d 
15d7:0141: POP CX 
15d7:0142: POP CX 
15d7:0143: MOV AX,0xffff 
15d7:0146: JMP 0x1000:5ef4 
15d7:0148: CALLF [0x5ae0] 
15d7:014c: PUSH word ptr [BP + -0xa] 
15d7:014f: PUSH word ptr [BP + -0xc] 
15d7:0152: PUSH word ptr [BP + -0xe] 
15d7:0155: PUSH word ptr [BP + -0x10] 
15d7:0158: PUSH word ptr [BP + -0x2] 
15d7:015b: PUSH word ptr [BP + -0x4] 
15d7:015e: CALLF 0x1000:0570 
15d7:0163: ADD SP,0xc 
15d7:0166: PUSH word ptr [BP + -0x6] 
15d7:0169: PUSH word ptr [BP + -0x8] 
15d7:016c: CALLF 0x2000:735d 
15d7:0171: POP CX 
15d7:0172: POP CX 
15d7:0173: PUSH word ptr [BP + -0xe] 
15d7:0176: PUSH word ptr [BP + -0x10] 
15d7:0179: CALLF 0x2000:735d 
15d7:017e: POP CX 
15d7:017f: POP CX 
15d7:0180: XOR AX,AX 
15d7:0182: JMP 0x1000:5ef4 
15d7:0184: POP SI 
15d7:0185: MOV SP,BP 
15d7:0187: POP BP 
15d7:0188: RETF 
