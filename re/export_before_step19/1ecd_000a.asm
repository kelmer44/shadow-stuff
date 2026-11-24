1ecd:000a: PUSH BP 
1ecd:000b: MOV BP,SP 
1ecd:000d: SUB SP,0x1f2 
1ecd:0011: PUSH DS 
1ecd:0012: MOV AX,0x4620 
1ecd:0015: PUSH AX 
1ecd:0016: PUSH word ptr [BP + 0x8] 
1ecd:0019: PUSH word ptr [BP + 0x6] 
1ecd:001c: PUSH SS 
1ecd:001d: LEA AX,[BP + 0xfe0e] 
1ecd:0021: PUSH AX 
1ecd:0022: CALLF 0x2000:3c71 
1ecd:0027: ADD SP,0xc 
1ecd:002a: MOV AX,0x3ed 
1ecd:002d: PUSH AX 
1ecd:002e: PUSH SS 
1ecd:002f: LEA AX,[BP + 0xfe0e] 
1ecd:0033: PUSH AX 
1ecd:0034: CALLF 0x2000:3181 
1ecd:0039: ADD SP,0x6 
1ecd:003c: MOV word ptr [BP + 0xfe4e],DX 
1ecd:0040: MOV word ptr [BP + 0xfe4c],AX 
1ecd:0044: OR DX,AX 
1ecd:0046: JNZ 0x1000:ed1b 
1ecd:0048: JMP 0x1000:ef6c 
1ecd:004b: MOV DX,0xffff 
1ecd:004e: MOV AX,DX 
1ecd:0050: PUSH DX 
1ecd:0051: PUSH AX 
1ecd:0052: MOV AX,word ptr [BP + 0xa] 
1ecd:0055: INC AX 
1ecd:0056: SHL AX,0x1 
1ecd:0058: SHL AX,0x1 
1ecd:005a: XOR DX,DX 
1ecd:005c: PUSH DX 
1ecd:005d: PUSH AX 
1ecd:005e: PUSH word ptr [BP + 0xfe4e] 
1ecd:0062: PUSH word ptr [BP + 0xfe4c] 
1ecd:0066: CALLF 0x2000:3156 
1ecd:006b: ADD SP,0xc 
1ecd:006e: XOR DX,DX 
1ecd:0070: MOV AX,0x4 
1ecd:0073: PUSH DX 
1ecd:0074: PUSH AX 
1ecd:0075: PUSH SS 
1ecd:0076: LEA AX,[BP + 0xfe48] 
1ecd:007a: PUSH AX 
1ecd:007b: PUSH word ptr [BP + 0xfe4e] 
1ecd:007f: PUSH word ptr [BP + 0xfe4c] 
1ecd:0083: CALLF 0x2000:32e1 
1ecd:0088: ADD SP,0xc 
1ecd:008b: MOV DX,0xffff 
1ecd:008e: MOV AX,DX 
1ecd:0090: PUSH DX 
1ecd:0091: PUSH AX 
1ecd:0092: PUSH word ptr [BP + 0xfe4a] 
1ecd:0096: PUSH word ptr [BP + 0xfe48] 
1ecd:009a: PUSH word ptr [BP + 0xfe4e] 
1ecd:009e: PUSH word ptr [BP + 0xfe4c] 
1ecd:00a2: CALLF 0x2000:3156 
1ecd:00a7: ADD SP,0xc 
1ecd:00aa: XOR DX,DX 
1ecd:00ac: MOV AX,0x4 
1ecd:00af: PUSH DX 
1ecd:00b0: PUSH AX 
1ecd:00b1: PUSH SS 
1ecd:00b2: LEA AX,[BP + 0xfe64] 
1ecd:00b6: PUSH AX 
1ecd:00b7: PUSH word ptr [BP + 0xfe4e] 
1ecd:00bb: PUSH word ptr [BP + 0xfe4c] 
1ecd:00bf: CALLF 0x2000:32e1 
1ecd:00c4: ADD SP,0xc 
1ecd:00c7: MOV AX,word ptr [BP + 0xfe64] 
1ecd:00cb: OR AX,word ptr [BP + 0xfe66] 
1ecd:00cf: JZ 0x1000:edc7 
1ecd:00d1: MOV DX,word ptr [BP + 0xfe66] 
1ecd:00d5: MOV AX,word ptr [BP + 0xfe64] 
1ecd:00d9: ADD AX,0xfffc 
1ecd:00dc: ADC DX,-0x1 
1ecd:00df: PUSH DX 
1ecd:00e0: PUSH AX 
1ecd:00e1: PUSH SS 
1ecd:00e2: LEA AX,[BP + 0xfe68] 
1ecd:00e6: PUSH AX 
1ecd:00e7: PUSH word ptr [BP + 0xfe4e] 
1ecd:00eb: PUSH word ptr [BP + 0xfe4c] 
1ecd:00ef: CALLF 0x2000:32e1 
1ecd:00f4: ADD SP,0xc 
1ecd:00f7: XOR DX,DX 
1ecd:00f9: MOV AX,0xc 
1ecd:00fc: PUSH DX 
1ecd:00fd: PUSH AX 
1ecd:00fe: PUSH SS 
1ecd:00ff: LEA AX,[BP + 0xfe50] 
1ecd:0103: PUSH AX 
1ecd:0104: PUSH word ptr [BP + 0xfe4e] 
1ecd:0108: PUSH word ptr [BP + 0xfe4c] 
1ecd:010c: CALLF 0x2000:32e1 
1ecd:0111: ADD SP,0xc 
1ecd:0114: XOR AX,AX 
1ecd:0116: PUSH AX 
1ecd:0117: PUSH AX 
1ecd:0118: MOV AX,word ptr [BP + 0xfe5a] 
1ecd:011c: XOR DX,DX 
1ecd:011e: PUSH DX 
1ecd:011f: PUSH AX 
1ecd:0120: PUSH word ptr [BP + 0xfe4e] 
1ecd:0124: PUSH word ptr [BP + 0xfe4c] 
1ecd:0128: CALLF 0x2000:3156 
1ecd:012d: ADD SP,0xc 
1ecd:0130: MOV DX,0xffff 
1ecd:0133: MOV AX,DX 
1ecd:0135: PUSH DX 
1ecd:0136: PUSH AX 
1ecd:0137: CALLF 0x2000:38fa 
1ecd:013c: ADD SP,0x4 
1ecd:013f: MOV word ptr [BP + -0x6],DX 
1ecd:0142: MOV word ptr [BP + -0x8],AX 
1ecd:0145: MOV DX,word ptr [BP + 0xfe56] 
1ecd:0149: MOV AX,word ptr [BP + 0xfe54] 
1ecd:014d: ADD AX,0x10cc 
1ecd:0150: ADC DX,0x0 
1ecd:0153: MOV word ptr [BP + -0x2],DX 
1ecd:0156: MOV word ptr [BP + -0x4],AX 
1ecd:0159: MOV DX,word ptr [BP + -0x6] 
1ecd:015c: MOV AX,word ptr [BP + -0x8] 
1ecd:015f: CMP DX,word ptr [BP + -0x2] 
1ecd:0162: JC 0x1000:ee55 
1ecd:0164: JNZ 0x1000:ee3b 
1ecd:0166: CMP AX,word ptr [BP + -0x4] 
1ecd:0169: JC 0x1000:ee55 
1ecd:016b: PUSH word ptr [BP + -0x6] 
1ecd:016e: PUSH word ptr [BP + -0x8] 
1ecd:0171: CALLF 0x2000:38fa 
1ecd:0176: ADD SP,0x4 
1ecd:0179: MOV word ptr [BP + 0xfe62],DX 
1ecd:017d: MOV word ptr [BP + 0xfe60],AX 
1ecd:0181: OR DX,AX 
1ecd:0183: JNZ 0x1000:ee6c 
1ecd:0185: PUSH word ptr [BP + 0xfe4e] 
1ecd:0189: PUSH word ptr [BP + 0xfe4c] 
1ecd:018d: CALLF 0x2000:337d 
1ecd:0192: ADD SP,0x4 
1ecd:0195: XOR DX,DX 
1ecd:0197: MOV AX,DX 
1ecd:0199: JMP 0x1000:f047 
1ecd:019c: MOV AL,byte ptr [BP + 0xfe58] 
1ecd:01a0: MOV AH,0x0 
1ecd:01a2: OR AX,AX 
1ecd:01a4: JNZ 0x1000:ee79 
1ecd:01a6: JMP 0x1000:ef24 
1ecd:01a9: CMP AX,0x1 
1ecd:01ac: JZ 0x1000:ee81 
1ecd:01ae: JMP 0x1000:ef5c 
1ecd:01b1: MOV DX,word ptr [BP + 0xfe56] 
1ecd:01b5: MOV AX,word ptr [BP + 0xfe54] 
1ecd:01b9: ADD AX,0x12c 
1ecd:01bc: ADC DX,0x0 
1ecd:01bf: SUB AX,word ptr [BP + 0xfe50] 
1ecd:01c3: SBB DX,word ptr [BP + 0xfe52] 
1ecd:01c7: MOV BX,AX 
1ecd:01c9: MOV CX,DX 
1ecd:01cb: MOV DX,word ptr [BP + 0xfe62] 
1ecd:01cf: MOV AX,word ptr [BP + 0xfe60] 
1ecd:01d3: CALLF 0x1000:0395 
1ecd:01d8: MOV word ptr [BP + 0xfe5e],DX 
1ecd:01dc: MOV word ptr [BP + 0xfe5c],AX 
1ecd:01e0: PUSH word ptr [BP + 0xfe52] 
1ecd:01e4: PUSH word ptr [BP + 0xfe50] 
1ecd:01e8: PUSH DX 
1ecd:01e9: PUSH AX 
1ecd:01ea: PUSH word ptr [BP + 0xfe4e] 
1ecd:01ee: PUSH word ptr [BP + 0xfe4c] 
1ecd:01f2: CALLF 0x2000:32e1 
1ecd:01f7: ADD SP,0xc 
1ecd:01fa: PUSH word ptr [BP + 0xfe4e] 
1ecd:01fe: PUSH word ptr [BP + 0xfe4c] 
1ecd:0202: CALLF 0x2000:337d 
1ecd:0207: ADD SP,0x4 
1ecd:020a: MOV DX,word ptr [BP + 0xfe62] 
1ecd:020e: MOV AX,word ptr [BP + 0xfe60] 
1ecd:0212: MOV CX,word ptr [BP + 0xfe56] 
1ecd:0216: MOV BX,word ptr [BP + 0xfe54] 
1ecd:021a: CALLF 0x1000:0395 
1ecd:021f: XOR CX,CX 
1ecd:0221: MOV BX,0x12c 
1ecd:0224: CALLF 0x1000:0395 
1ecd:0229: PUSH DX 
1ecd:022a: PUSH AX 
1ecd:022b: PUSH word ptr [BP + 0xfe56] 
1ecd:022f: PUSH word ptr [BP + 0xfe54] 
1ecd:0233: PUSH word ptr [BP + 0xfe62] 
1ecd:0237: PUSH word ptr [BP + 0xfe60] 
1ecd:023b: PUSH word ptr [BP + 0xfe5e] 
1ecd:023f: PUSH word ptr [BP + 0xfe5c] 
1ecd:0243: MOV AL,byte ptr [BP + 0xfe59] 
1ecd:0247: MOV AH,0x0 
1ecd:0249: PUSH AX 
1ecd:024a: CALLF 0x2000:40d8 
1ecd:024f: ADD SP,0x12 
1ecd:0252: JMP 0x1000:ef44 
1ecd:0254: PUSH word ptr [BP + 0xfe52] 
1ecd:0258: PUSH word ptr [BP + 0xfe50] 
1ecd:025c: PUSH word ptr [BP + 0xfe62] 
1ecd:0260: PUSH word ptr [BP + 0xfe60] 
1ecd:0264: PUSH word ptr [BP + 0xfe4e] 
1ecd:0268: PUSH word ptr [BP + 0xfe4c] 
1ecd:026c: CALLF 0x2000:32e1 
1ecd:0271: ADD SP,0xc 
1ecd:0274: PUSH word ptr [BP + 0xfe56] 
1ecd:0278: PUSH word ptr [BP + 0xfe54] 
1ecd:027c: PUSH word ptr [BP + 0xfe62] 
1ecd:0280: PUSH word ptr [BP + 0xfe60] 
1ecd:0284: CALLF 0x2000:396f 
1ecd:0289: ADD SP,0x8 
1ecd:028c: PUSH word ptr [BP + 0xfe4e] 
1ecd:0290: PUSH word ptr [BP + 0xfe4c] 
1ecd:0294: CALLF 0x2000:337d 
1ecd:0299: ADD SP,0x4 
1ecd:029c: MOV AX,word ptr [BP + 0xfe64] 
1ecd:02a0: OR AX,word ptr [BP + 0xfe66] 
1ecd:02a4: JNZ 0x1000:ef79 
1ecd:02a6: JMP 0x1000:f03f 
1ecd:02a9: MOV DX,word ptr [BP + 0xfe66] 
1ecd:02ad: MOV AX,word ptr [BP + 0xfe64] 
1ecd:02b1: MOV CL,0x2 
1ecd:02b3: CALLF 0x1000:0531 
1ecd:02b8: MOV word ptr [BP + 0xfe46],AX 
1ecd:02bc: MOV word ptr [BP + 0xfe40],0x0 
1ecd:02c2: JMP 0x1000:f032 
1ecd:02c5: MOV BX,word ptr [BP + 0xfe40] 
1ecd:02c9: SHL BX,0x1 
1ecd:02cb: SHL BX,0x1 
1ecd:02cd: LEA AX,[BP + 0xfe64] 
1ecd:02d1: ADD BX,AX 
1ecd:02d3: MOV CX,word ptr SS:[BX + 0x2] 
1ecd:02d7: MOV BX,word ptr SS:[BX] 
1ecd:02da: MOV DX,word ptr [BP + 0xfe62] 
1ecd:02de: MOV AX,word ptr [BP + 0xfe60] 
1ecd:02e2: CALLF 0x1000:0395 
1ecd:02e7: MOV CX,word ptr [BP + 0xfe66] 
1ecd:02eb: MOV BX,word ptr [BP + 0xfe64] 
1ecd:02ef: CALLF 0x1000:03c2 
1ecd:02f4: MOV word ptr [BP + -0xa],DX 
1ecd:02f7: MOV word ptr [BP + -0xc],AX 
1ecd:02fa: LES BX,[BP + -0xc] 
1ecd:02fd: MOV DX,word ptr ES:[BX + 0x2] 
1ecd:0301: MOV AX,word ptr ES:[BX] 
1ecd:0304: MOV CL,0x2 
1ecd:0306: CALLF 0x1000:0531 
1ecd:030b: MOV word ptr [BP + 0xfe44],AX 
1ecd:030f: MOV word ptr [BP + 0xfe42],0x0 
1ecd:0315: JMP 0x1000:f024 
1ecd:0317: MOV AX,word ptr [BP + 0xfe42] 
1ecd:031b: SHL AX,0x1 
1ecd:031d: SHL AX,0x1 
1ecd:031f: LES BX,[BP + -0xc] 
1ecd:0322: ADD BX,AX 
1ecd:0324: MOV CX,word ptr ES:[BX + 0x2] 
1ecd:0328: MOV BX,word ptr ES:[BX] 
1ecd:032b: MOV DX,word ptr [BP + -0xa] 
1ecd:032e: MOV AX,word ptr [BP + -0xc] 
1ecd:0331: CALLF 0x1000:0395 
1ecd:0336: MOV BX,word ptr [BP + 0xfe42] 
1ecd:033a: SHL BX,0x1 
1ecd:033c: SHL BX,0x1 
1ecd:033e: PUSH DX 
1ecd:033f: PUSH AX 
1ecd:0340: PUSH BX 
1ecd:0341: LES BX,[BP + -0xc] 
1ecd:0344: POP AX 
1ecd:0345: ADD BX,AX 
1ecd:0347: POP AX 
1ecd:0348: POP DX 
1ecd:0349: MOV word ptr ES:[BX + 0x2],DX 
1ecd:034d: MOV word ptr ES:[BX],AX 
1ecd:0350: INC word ptr [BP + 0xfe42] 
1ecd:0354: MOV AX,word ptr [BP + 0xfe42] 
1ecd:0358: CMP AX,word ptr [BP + 0xfe44] 
1ecd:035c: JL 0x1000:efe7 
1ecd:035e: INC word ptr [BP + 0xfe40] 
1ecd:0362: MOV AX,word ptr [BP + 0xfe40] 
1ecd:0366: CMP AX,word ptr [BP + 0xfe46] 
1ecd:036a: JGE 0x1000:f03f 
1ecd:036c: JMP 0x1000:ef95 
1ecd:036f: MOV DX,word ptr [BP + 0xfe62] 
1ecd:0373: MOV AX,word ptr [BP + 0xfe60] 
1ecd:0377: MOV SP,BP 
1ecd:0379: POP BP 
1ecd:037a: RETF 
