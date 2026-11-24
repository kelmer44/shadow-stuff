14ce:0072: PUSH BP 
14ce:0073: MOV BP,SP 
14ce:0075: SUB SP,0x4 
14ce:0078: CMP word ptr [BP + 0x8],-0x1 
14ce:007c: JZ 0x1000:4d61 
14ce:007e: JMP 0x1000:4e67 
14ce:0081: MOV AX,word ptr [BP + 0x6] 
14ce:0084: MOV DX,0xc 
14ce:0087: MUL DX 
14ce:0089: MOV BX,AX 
14ce:008b: ADD BX,0xa34 
14ce:008f: MOV AX,DS 
14ce:0091: MOV ES,AX 
14ce:0093: MOV AX,word ptr ES:[BX + 0x2] 
14ce:0097: PUSH AX 
14ce:0098: MOV AX,word ptr [BP + 0x6] 
14ce:009b: MOV DX,0xc 
14ce:009e: MUL DX 
14ce:00a0: MOV BX,AX 
14ce:00a2: ADD BX,0xa34 
14ce:00a6: MOV AX,DS 
14ce:00a8: MOV ES,AX 
14ce:00aa: POP AX 
14ce:00ab: MOV word ptr ES:[BX + 0xa],AX 
14ce:00af: MOV word ptr [BP + -0x2],0x0 
14ce:00b4: JMP 0x1000:4de8 
14ce:00b6: MOV word ptr [BP + -0x4],0x1 
14ce:00bb: JMP 0x1000:4dc6 
14ce:00bd: MOV AX,0x9c 
14ce:00c0: PUSH AX 
14ce:00c1: MOV AX,0x3c 
14ce:00c4: PUSH AX 
14ce:00c5: CALLF 0x2000:4973 
14ce:00ca: ADD SP,0x4 
14ce:00cd: MOV AX,word ptr [BP + -0x2] 
14ce:00d0: NEG AX 
14ce:00d2: PUSH AX 
14ce:00d3: XOR AX,AX 
14ce:00d5: PUSH AX 
14ce:00d6: PUSH word ptr [BP + -0x4] 
14ce:00d9: PUSH word ptr [BP + 0x6] 
14ce:00dc: PUSH CS 
14ce:00dd: CALL 0x1000:4ce5 
14ce:00e0: ADD SP,0x8 
14ce:00e3: INC word ptr [BP + -0x4] 
14ce:00e6: CMP word ptr [BP + -0x4],0x5 
14ce:00ea: JLE 0x1000:4d9d 
14ce:00ec: MOV AX,0x140 
14ce:00ef: PUSH AX 
14ce:00f0: XOR AX,AX 
14ce:00f2: PUSH AX 
14ce:00f3: CALLF 0x2000:4973 
14ce:00f8: ADD SP,0x4 
14ce:00fb: PUSH CS 
14ce:00fc: CALL 0x1000:4d35 
14ce:00ff: CALLF 0x2000:5569 
14ce:0104: ADD word ptr [BP + -0x2],0x2 
14ce:0108: CMP word ptr [BP + -0x2],0x18 
14ce:010c: JL 0x1000:4d96 
14ce:010e: MOV word ptr [BP + -0x4],0x0 
14ce:0113: JMP 0x1000:4e33 
14ce:0115: MOV AX,word ptr [BP + 0x6] 
14ce:0118: MOV DX,0xc 
14ce:011b: MUL DX 
14ce:011d: MOV BX,AX 
14ce:011f: ADD BX,0xa34 
14ce:0123: MOV AX,DS 
14ce:0125: MOV ES,AX 
14ce:0127: MOV AX,word ptr [BP + -0x4] 
14ce:012a: INC AX 
14ce:012b: SHL AX,0x1 
14ce:012d: ADD BX,AX 
14ce:012f: MOV AX,word ptr ES:[BX] 
14ce:0132: PUSH AX 
14ce:0133: MOV AX,word ptr [BP + 0x6] 
14ce:0136: MOV DX,0xc 
14ce:0139: MUL DX 
14ce:013b: MOV BX,AX 
14ce:013d: ADD BX,0xa34 
14ce:0141: MOV AX,DS 
14ce:0143: MOV ES,AX 
14ce:0145: MOV AX,word ptr [BP + -0x4] 
14ce:0148: SHL AX,0x1 
14ce:014a: ADD BX,AX 
14ce:014c: POP AX 
14ce:014d: MOV word ptr ES:[BX],AX 
14ce:0150: INC word ptr [BP + -0x4] 
14ce:0153: CMP word ptr [BP + -0x4],0x4 
14ce:0157: JLE 0x1000:4df5 
14ce:0159: MOV AX,word ptr [BP + 0x6] 
14ce:015c: MOV DX,0xc 
14ce:015f: MUL DX 
14ce:0161: MOV BX,AX 
14ce:0163: ADD BX,0xa34 
14ce:0167: MOV AX,DS 
14ce:0169: MOV ES,AX 
14ce:016b: MOV AX,word ptr ES:[BX + 0x2] 
14ce:016f: PUSH AX 
14ce:0170: MOV AX,word ptr [BP + 0x6] 
14ce:0173: MOV DX,0xc 
14ce:0176: MUL DX 
14ce:0178: MOV BX,AX 
14ce:017a: ADD BX,0xa34 
14ce:017e: MOV AX,DS 
14ce:0180: MOV ES,AX 
14ce:0182: POP AX 
14ce:0183: MOV word ptr ES:[BX + 0xa],AX 
14ce:0187: CMP word ptr [BP + 0x8],0x1 
14ce:018b: JZ 0x1000:4e70 
14ce:018d: JMP 0x1000:4f71 
14ce:0190: MOV AX,word ptr [BP + 0x6] 
14ce:0193: MOV DX,0xc 
14ce:0196: MUL DX 
14ce:0198: MOV BX,AX 
14ce:019a: ADD BX,0xa34 
14ce:019e: MOV AX,DS 
14ce:01a0: MOV ES,AX 
14ce:01a2: MOV AX,word ptr ES:[BX + 0x8] 
14ce:01a6: PUSH AX 
14ce:01a7: MOV AX,word ptr [BP + 0x6] 
14ce:01aa: MOV DX,0xc 
14ce:01ad: MUL DX 
14ce:01af: MOV BX,AX 
14ce:01b1: ADD BX,0xa34 
14ce:01b5: MOV AX,DS 
14ce:01b7: MOV ES,AX 
14ce:01b9: POP AX 
14ce:01ba: MOV word ptr ES:[BX],AX 
14ce:01bd: MOV word ptr [BP + -0x2],0x0 
14ce:01c2: JMP 0x1000:4ef3 
14ce:01c4: MOV word ptr [BP + -0x4],0x0 
14ce:01c9: JMP 0x1000:4ed1 
14ce:01cb: MOV AX,0x9c 
14ce:01ce: PUSH AX 
14ce:01cf: MOV AX,0x3c 
14ce:01d2: PUSH AX 
14ce:01d3: CALLF 0x2000:4973 
14ce:01d8: ADD SP,0x4 
14ce:01db: PUSH word ptr [BP + -0x2] 
14ce:01de: XOR AX,AX 
14ce:01e0: PUSH AX 
14ce:01e1: PUSH word ptr [BP + -0x4] 
14ce:01e4: PUSH word ptr [BP + 0x6] 
14ce:01e7: PUSH CS 
14ce:01e8: CALL 0x1000:4ce5 
14ce:01eb: ADD SP,0x8 
14ce:01ee: INC word ptr [BP + -0x4] 
14ce:01f1: CMP word ptr [BP + -0x4],0x4 
14ce:01f5: JLE 0x1000:4eab 
14ce:01f7: MOV AX,0x140 
14ce:01fa: PUSH AX 
14ce:01fb: XOR AX,AX 
14ce:01fd: PUSH AX 
14ce:01fe: CALLF 0x2000:4973 
14ce:0203: ADD SP,0x4 
14ce:0206: PUSH CS 
14ce:0207: CALL 0x1000:4d35 
14ce:020a: CALLF 0x2000:5569 
14ce:020f: ADD word ptr [BP + -0x2],0x2 
14ce:0213: CMP word ptr [BP + -0x2],0x18 
14ce:0217: JL 0x1000:4ea4 
14ce:0219: MOV word ptr [BP + -0x4],0x5 
14ce:021e: JMP 0x1000:4f3e 
14ce:0220: MOV AX,word ptr [BP + 0x6] 
14ce:0223: MOV DX,0xc 
14ce:0226: MUL DX 
14ce:0228: MOV BX,AX 
14ce:022a: ADD BX,0xa34 
14ce:022e: MOV AX,DS 
14ce:0230: MOV ES,AX 
14ce:0232: MOV AX,word ptr [BP + -0x4] 
14ce:0235: DEC AX 
14ce:0236: SHL AX,0x1 
14ce:0238: ADD BX,AX 
14ce:023a: MOV AX,word ptr ES:[BX] 
14ce:023d: PUSH AX 
14ce:023e: MOV AX,word ptr [BP + 0x6] 
14ce:0241: MOV DX,0xc 
14ce:0244: MUL DX 
14ce:0246: MOV BX,AX 
14ce:0248: ADD BX,0xa34 
14ce:024c: MOV AX,DS 
14ce:024e: MOV ES,AX 
14ce:0250: MOV AX,word ptr [BP + -0x4] 
14ce:0253: SHL AX,0x1 
14ce:0255: ADD BX,AX 
14ce:0257: POP AX 
14ce:0258: MOV word ptr ES:[BX],AX 
14ce:025b: DEC word ptr [BP + -0x4] 
14ce:025e: CMP word ptr [BP + -0x4],0x1 
14ce:0262: JGE 0x1000:4f00 
14ce:0264: MOV AX,word ptr [BP + 0x6] 
14ce:0267: MOV DX,0xc 
14ce:026a: MUL DX 
14ce:026c: MOV BX,AX 
14ce:026e: ADD BX,0xa34 
14ce:0272: MOV AX,DS 
14ce:0274: MOV ES,AX 
14ce:0276: MOV AX,word ptr ES:[BX + 0x8] 
14ce:027a: PUSH AX 
14ce:027b: MOV AX,word ptr [BP + 0x6] 
14ce:027e: MOV DX,0xc 
14ce:0281: MUL DX 
14ce:0283: MOV BX,AX 
14ce:0285: ADD BX,0xa34 
14ce:0289: MOV AX,DS 
14ce:028b: MOV ES,AX 
14ce:028d: POP AX 
14ce:028e: MOV word ptr ES:[BX],AX 
14ce:0291: MOV SP,BP 
14ce:0293: POP BP 
14ce:0294: RETF 
