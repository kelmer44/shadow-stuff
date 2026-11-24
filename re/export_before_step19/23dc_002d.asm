23dc:002d: MOV ES,word ptr CS:[0x27] 
23dc:0032: PUSH AX 
23dc:0033: MOV CS:[0x24],AX 
23dc:0037: XOR BX,BX 
23dc:0039: LODSB SI 
23dc:003a: MOV BL,AL 
23dc:003c: XOR DI,DI 
23dc:003e: XOR DX,DX 
23dc:0040: LODSB SI 
23dc:0041: MOV CL,AL 
23dc:0043: AND CL,0xf 
23dc:0046: INC CL 
23dc:0048: SHR AL,0x1 
23dc:004a: SHR AL,0x1 
23dc:004c: SHR AL,0x1 
23dc:004e: SHR AL,0x1 
23dc:0050: INC AL 
23dc:0052: MOV byte ptr ES:[DI + 0x3],CL 
23dc:0056: MOV byte ptr ES:[DI + 0x2],DL 
23dc:005a: INC DX 
23dc:005b: ADD DI,0x4 
23dc:005e: DEC AL 
23dc:0060: JNZ 0x2000:3e12 
23dc:0062: DEC BX 
23dc:0063: JNS 0x2000:3e00 
23dc:0065: POP CX 
23dc:0066: PUSH SI 
23dc:0067: PUSH DS 
23dc:0068: PUSH CX 
23dc:0069: MOV AX,ES 
23dc:006b: MOV DS,AX 
23dc:006d: DEC CX 
23dc:006e: MOV SI,CX 
23dc:0070: SHR SI,0x1 
23dc:0072: MOV DL,0x1 
23dc:0074: XOR DH,DH 
23dc:0076: XOR AX,AX 
23dc:0078: MOV AL,CL 
23dc:007a: SUB AX,SI 
23dc:007c: MOV CS:[0x1a],AL 
23dc:0080: CMP DH,byte ptr CS:[0x1a] 
23dc:0085: JA 0x2000:3e86 
23dc:0087: MOV AL,DH 
23dc:0089: XOR AH,AH 
23dc:008b: SHL AX,0x1 
23dc:008d: SHL AX,0x1 
23dc:008f: MOV DI,AX 
23dc:0091: PUSH SI 
23dc:0092: XOR AX,AX 
23dc:0094: MOV AL,DH 
23dc:0096: ADD SI,AX 
23dc:0098: SHL SI,0x1 
23dc:009a: SHL SI,0x1 
23dc:009c: MOV BL,byte ptr [DI + 0x3] 
23dc:009f: MOV BH,byte ptr [SI + 0x3] 
23dc:00a2: CMP BL,BH 
23dc:00a4: JA 0x2000:3e70 
23dc:00a6: JNZ 0x2000:3e81 
23dc:00a8: MOV BL,byte ptr [DI + 0x2] 
23dc:00ab: CMP BL,byte ptr [SI + 0x2] 
23dc:00ae: JC 0x2000:3e81 
23dc:00b0: MOV AX,word ptr [DI] 
23dc:00b2: MOV BX,word ptr [DI + 0x2] 
23dc:00b5: XCHG word ptr [SI],AX 
23dc:00b7: XCHG word ptr [SI + 0x2],BX 
23dc:00ba: MOV word ptr [DI],AX 
23dc:00bc: MOV word ptr [DI + 0x2],BX 
23dc:00bf: XOR DL,DL 
23dc:00c1: POP SI 
23dc:00c2: INC DH 
23dc:00c4: JMP 0x2000:3e40 
23dc:00c6: OR DL,DL 
23dc:00c8: JZ 0x2000:3e32 
23dc:00ca: SHR SI,0x1 
23dc:00cc: OR SI,SI 
23dc:00ce: JNZ 0x2000:3e32 
23dc:00d0: POP DI 
23dc:00d1: XOR CX,CX 
23dc:00d3: XOR DX,DX 
23dc:00d5: XOR BX,BX 
23dc:00d7: DEC DI 
23dc:00d8: SHL DI,0x1 
23dc:00da: SHL DI,0x1 
23dc:00dc: ADD CX,DX 
23dc:00de: CMP BL,byte ptr [DI + 0x3] 
23dc:00e1: JZ 0x2000:3eb4 
23dc:00e3: MOV BL,byte ptr [DI + 0x3] 
23dc:00e6: MOV AX,0x10 
23dc:00e9: SUB AX,BX 
23dc:00eb: PUSH CX 
23dc:00ec: MOV CX,AX 
23dc:00ee: MOV DX,0x1 
23dc:00f1: SHL DX,CL 
23dc:00f3: POP CX 
23dc:00f4: MOV SI,CX 
23dc:00f6: XOR AX,AX 
23dc:00f8: SHR SI,0x1 
23dc:00fa: RCL AX,0x1 
23dc:00fc: SHR SI,0x1 
23dc:00fe: RCL AX,0x1 
23dc:0100: SHR SI,0x1 
23dc:0102: RCL AX,0x1 
23dc:0104: SHR SI,0x1 
23dc:0106: RCL AX,0x1 
23dc:0108: SHR SI,0x1 
23dc:010a: RCL AX,0x1 
23dc:010c: SHR SI,0x1 
23dc:010e: RCL AX,0x1 
23dc:0110: SHR SI,0x1 
23dc:0112: RCL AX,0x1 
23dc:0114: SHR SI,0x1 
23dc:0116: RCL AX,0x1 
23dc:0118: SHR SI,0x1 
23dc:011a: RCL AX,0x1 
23dc:011c: SHR SI,0x1 
23dc:011e: RCL AX,0x1 
23dc:0120: SHR SI,0x1 
23dc:0122: RCL AX,0x1 
23dc:0124: SHR SI,0x1 
23dc:0126: RCL AX,0x1 
23dc:0128: SHR SI,0x1 
23dc:012a: RCL AX,0x1 
23dc:012c: SHR SI,0x1 
23dc:012e: RCL AX,0x1 
23dc:0130: SHR SI,0x1 
23dc:0132: RCL AX,0x1 
23dc:0134: SHR SI,0x1 
23dc:0136: RCL AX,0x1 
23dc:0138: MOV word ptr [DI],AX 
23dc:013a: SUB DI,0x4 
23dc:013d: JNS 0x2000:3e9c 
23dc:013f: MOV ES,word ptr CS:[0x29] 
23dc:0144: XOR AL,AL 
23dc:0146: MOV ES:[0x2],AL 
23dc:014a: MOV ES:[0x0],AL 
23dc:014e: MOV ES:[0x1],AL 
23dc:0152: MOV word ptr CS:[0x2b],0x1 
23dc:0159: XOR DI,DI 
23dc:015b: MOV DX,word ptr CS:[0x24] 
23dc:0160: MOV CL,byte ptr [DI + 0x3] 
23dc:0163: XOR CH,CH 
23dc:0165: MOV word ptr CS:[0x1a],0x0 
23dc:016c: MOV word ptr CS:[0x1c],0x0 
23dc:0173: MOV AX,word ptr [DI] 
23dc:0175: MOV SI,word ptr CS:[0x1a] 
23dc:017a: SHL SI,0x1 
23dc:017c: ADD SI,word ptr CS:[0x1a] 
23dc:0181: MOV CS:[0x26],AL 
23dc:0185: SHR AX,0x1 
23dc:0187: JNC 0x2000:3fad 
23dc:0189: CMP byte ptr ES:[SI],0x0 
23dc:018d: JNZ 0x2000:3f91 
23dc:018f: MOV BX,word ptr CS:[0x2b] 
23dc:0194: SUB BX,word ptr CS:[0x1a] 
23dc:0199: MOV byte ptr ES:[SI],BL 
23dc:019c: MOV BX,word ptr CS:[0x1a] 
23dc:01a1: MOV word ptr CS:[0x1c],BX 
23dc:01a6: MOV BX,word ptr CS:[0x2b] 
23dc:01ab: MOV word ptr CS:[0x1a],BX 
23dc:01b0: INC word ptr CS:[0x2b] 
23dc:01b5: XOR BL,BL 
23dc:01b7: MOV SI,word ptr CS:[0x1a] 
23dc:01bc: SHL SI,0x1 
23dc:01be: ADD SI,word ptr CS:[0x1a] 
23dc:01c3: MOV byte ptr ES:[SI + 0x2],BL 
23dc:01c7: MOV byte ptr ES:[SI],BL 
23dc:01ca: MOV byte ptr ES:[SI + 0x1],BL 
23dc:01ce: JMP 0x2000:4011 
23dc:01d1: MOV BX,word ptr CS:[0x1a] 
23dc:01d6: MOV word ptr CS:[0x1c],BX 
23dc:01db: MOV BL,byte ptr ES:[SI] 
23dc:01de: XOR BH,BH 
23dc:01e0: ADD BX,word ptr CS:[0x1a] 
23dc:01e5: MOV word ptr CS:[0x1a],BX 
23dc:01ea: JMP 0x2000:4011 
23dc:01ed: CMP byte ptr ES:[SI + 0x1],0x0 
23dc:01f2: JNZ 0x2000:3ff7 
23dc:01f4: MOV BX,word ptr CS:[0x2b] 
23dc:01f9: SUB BX,word ptr CS:[0x1a] 
23dc:01fe: MOV byte ptr ES:[SI + 0x1],BL 
23dc:0202: MOV BX,word ptr CS:[0x1a] 
23dc:0207: MOV word ptr CS:[0x1c],BX 
23dc:020c: MOV BX,word ptr CS:[0x2b] 
23dc:0211: MOV word ptr CS:[0x1a],BX 
23dc:0216: INC word ptr CS:[0x2b] 
23dc:021b: XOR BL,BL 
23dc:021d: MOV SI,word ptr CS:[0x1a] 
23dc:0222: SHL SI,0x1 
23dc:0224: ADD SI,word ptr CS:[0x1a] 
23dc:0229: MOV byte ptr ES:[SI + 0x2],BL 
23dc:022d: MOV byte ptr ES:[SI],BL 
23dc:0230: MOV byte ptr ES:[SI + 0x1],BL 
23dc:0234: JMP 0x2000:4011 
23dc:0237: MOV BX,word ptr CS:[0x1a] 
23dc:023c: MOV word ptr CS:[0x1c],BX 
23dc:0241: MOV BL,byte ptr ES:[SI + 0x1] 
23dc:0245: XOR BH,BH 
23dc:0247: ADD BX,word ptr CS:[0x1a] 
23dc:024c: MOV word ptr CS:[0x1a],BX 
23dc:0251: DEC CL 
23dc:0253: JZ 0x2000:4018 
23dc:0255: JMP 0x2000:3f35 
23dc:0258: MOV SI,word ptr CS:[0x1c] 
23dc:025d: SHL SI,0x1 
23dc:025f: ADD SI,word ptr CS:[0x1c] 
23dc:0264: TEST byte ptr CS:[0x26],0x1 
23dc:026a: JZ 0x2000:403a 
23dc:026c: OR byte ptr ES:[SI + 0x2],0x1 
23dc:0271: MOV BL,byte ptr [DI + 0x2] 
23dc:0274: MOV byte ptr ES:[SI],BL 
23dc:0277: JMP 0x2000:4046 
23dc:027a: OR byte ptr ES:[SI + 0x2],0x2 
23dc:027f: MOV BL,byte ptr [DI + 0x2] 
23dc:0282: MOV byte ptr ES:[SI + 0x1],BL 
23dc:0286: ADD DI,0x4 
23dc:0289: DEC DX 
23dc:028a: JZ 0x2000:404f 
23dc:028c: JMP 0x2000:3f20 
23dc:028f: MOV BX,word ptr CS:[0x2b] 
23dc:0294: MOV CX,BX 
23dc:0296: SHL CX,0x1 
23dc:0298: ADD CX,BX 
23dc:029a: SHR CX,0x1 
23dc:029c: SHR CX,0x1 
23dc:029e: SHR CX,0x1 
23dc:02a0: SHR CX,0x1 
23dc:02a2: INC CX 
23dc:02a3: ADD CX,word ptr CS:[0x29] 
23dc:02a8: MOV AX,CS:[0x29] 
23dc:02ac: POP DS 
23dc:02ad: POP SI 
23dc:02ae: RET 
