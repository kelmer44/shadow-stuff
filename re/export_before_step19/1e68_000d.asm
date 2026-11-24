1e68:000d: PUSH BP 
1e68:000e: MOV BP,SP 
1e68:0010: LES BX,[BP + 0x1a] 
1e68:0013: MOV word ptr ES:[BX + 0x2],0x0 
1e68:0019: MOV word ptr ES:[BX],0x4 
1e68:001e: ADD word ptr [BP + 0x1a],0x4 
1e68:0022: MOV BX,word ptr [BP + 0x1a] 
1e68:0025: MOV word ptr ES:[BX + 0x2],0x0 
1e68:002b: MOV word ptr ES:[BX],0x4 
1e68:0030: ADD word ptr [BP + 0x1a],0x4 
1e68:0034: MOV BX,word ptr [BP + 0x1a] 
1e68:0037: MOV word ptr [0x6296],ES 
1e68:003b: MOV word ptr [0x6294],BX 
1e68:003f: MOV BX,word ptr [BP + 0x1a] 
1e68:0042: MOV word ptr ES:[BX],0x0 
1e68:0047: ADD word ptr [BP + 0x1a],0x2 
1e68:004b: LES BX,[BP + 0xc] 
1e68:004e: MOV AX,word ptr ES:[BX] 
1e68:0051: ADD BX,AX 
1e68:0053: MOV word ptr [BP + 0xc],BX 
1e68:0056: LES BX,[BP + 0x16] 
1e68:0059: MOV AX,word ptr ES:[BX] 
1e68:005c: ADD BX,AX 
1e68:005e: MOV word ptr [BP + 0x16],BX 
1e68:0061: MOV AX,word ptr [BP + 0x6] 
1e68:0064: SHL AX,0x1 
1e68:0066: SHL AX,0x1 
1e68:0068: LES BX,[BP + 0xc] 
1e68:006b: ADD BX,AX 
1e68:006d: MOV AX,word ptr ES:[BX] 
1e68:0070: MOV BX,word ptr [BP + 0xc] 
1e68:0073: ADD BX,AX 
1e68:0075: MOV word ptr [BP + 0xc],BX 
1e68:0078: MOV AX,word ptr [BP + 0x10] 
1e68:007b: SHL AX,0x1 
1e68:007d: SHL AX,0x1 
1e68:007f: LES BX,[BP + 0x16] 
1e68:0082: ADD BX,AX 
1e68:0084: MOV AX,word ptr ES:[BX] 
1e68:0087: MOV BX,word ptr [BP + 0x16] 
1e68:008a: ADD BX,AX 
1e68:008c: MOV word ptr [BP + 0x16],BX 
1e68:008f: LES BX,[BP + 0xc] 
1e68:0092: MOV AL,byte ptr ES:[BX] 
1e68:0095: AND AL,0x1 
1e68:0097: MOV [0x6288],AL 
1e68:009a: INC word ptr [BP + 0xc] 
1e68:009d: LES BX,[BP + 0x16] 
1e68:00a0: MOV AL,byte ptr ES:[BX] 
1e68:00a3: AND AL,0x1 
1e68:00a5: MOV [0x6289],AL 
1e68:00a8: INC word ptr [BP + 0x16] 
1e68:00ab: LES BX,[BP + 0xc] 
1e68:00ae: MOV AL,byte ptr ES:[BX] 
1e68:00b1: MOV [0x627c],AL 
1e68:00b4: INC word ptr [BP + 0xc] 
1e68:00b7: LES BX,[BP + 0x16] 
1e68:00ba: MOV AL,byte ptr ES:[BX] 
1e68:00bd: MOV [0x6282],AL 
1e68:00c0: INC word ptr [BP + 0x16] 
1e68:00c3: MOV AL,[0x627c] 
1e68:00c6: CMP AL,byte ptr [0x6282] 
1e68:00ca: JNC 0x1000:e75a 
1e68:00cc: MOV AL,[0x627c] 
1e68:00cf: MOV [0x6298],AL 
1e68:00d2: MOV AL,[0x6282] 
1e68:00d5: MOV [0x6299],AL 
1e68:00d8: JMP 0x1000:e766 
1e68:00da: MOV AL,[0x6282] 
1e68:00dd: MOV [0x6298],AL 
1e68:00e0: MOV AL,[0x627c] 
1e68:00e3: MOV [0x6299],AL 
1e68:00e6: MOV byte ptr [0x628d],0x0 
1e68:00eb: MOV byte ptr [0x628c],0x0 
1e68:00f0: JMP 0x1000:ecc1 
1e68:00f3: INC byte ptr [0x628d] 
1e68:00f7: MOV word ptr [0x6280],DS 
1e68:00fb: MOV word ptr [0x627e],0x60ec 
1e68:0101: MOV word ptr [0x6286],DS 
1e68:0105: MOV word ptr [0x6284],0x61b4 
1e68:010b: LES BX,[BP + 0xc] 
1e68:010e: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0112: MOV AX,word ptr ES:[BX] 
1e68:0115: LES BX,[0x627e] 
1e68:0119: MOV word ptr ES:[BX + 0x2],DX 
1e68:011d: MOV word ptr ES:[BX],AX 
1e68:0120: ADD word ptr [0x627e],0x4 
1e68:0125: LES BX,[BP + 0x16] 
1e68:0128: MOV DX,word ptr ES:[BX + 0x2] 
1e68:012c: MOV AX,word ptr ES:[BX] 
1e68:012f: LES BX,[0x6284] 
1e68:0133: MOV word ptr ES:[BX + 0x2],DX 
1e68:0137: MOV word ptr ES:[BX],AX 
1e68:013a: ADD word ptr [0x6284],0x4 
1e68:013f: LES BX,[BP + 0xc] 
1e68:0142: MOV AL,byte ptr ES:[BX] 
1e68:0145: MOV [0x60ea],AL 
1e68:0148: INC word ptr [BP + 0xc] 
1e68:014b: LES BX,[BP + 0x16] 
1e68:014e: MOV AL,byte ptr ES:[BX] 
1e68:0151: MOV [0x60eb],AL 
1e68:0154: INC word ptr [BP + 0x16] 
1e68:0157: LES BX,[BP + 0xc] 
1e68:015a: MOV AL,byte ptr ES:[BX] 
1e68:015d: MOV [0x628a],AL 
1e68:0160: INC word ptr [BP + 0xc] 
1e68:0163: ADD word ptr [BP + 0xc],0x2 
1e68:0167: LES BX,[BP + 0x16] 
1e68:016a: MOV AL,byte ptr ES:[BX] 
1e68:016d: MOV [0x628b],AL 
1e68:0170: INC word ptr [BP + 0x16] 
1e68:0173: ADD word ptr [BP + 0x16],0x2 
1e68:0177: MOV AL,[0x628c] 
1e68:017a: CMP AL,byte ptr [0x627c] 
1e68:017e: JC 0x1000:e803 
1e68:0180: JMP 0x1000:e898 
1e68:0183: CMP byte ptr [0x6288],0x0 
1e68:0188: JZ 0x1000:e852 
1e68:018a: MOV byte ptr [0x628e],0x0 
1e68:018f: JMP 0x1000:e847 
1e68:0191: LES BX,[BP + 0xc] 
1e68:0194: MOV AL,byte ptr ES:[BX] 
1e68:0197: CBW 
1e68:0198: ADD AX,word ptr [BP + 0x8] 
1e68:019b: LES BX,[0x627e] 
1e68:019f: MOV word ptr ES:[BX],AX 
1e68:01a2: INC word ptr [BP + 0xc] 
1e68:01a5: ADD word ptr [0x627e],0x2 
1e68:01aa: LES BX,[BP + 0xc] 
1e68:01ad: MOV AL,byte ptr ES:[BX] 
1e68:01b0: CBW 
1e68:01b1: ADD AX,word ptr [BP + 0xa] 
1e68:01b4: LES BX,[0x627e] 
1e68:01b8: MOV word ptr ES:[BX],AX 
1e68:01bb: INC word ptr [BP + 0xc] 
1e68:01be: ADD word ptr [0x627e],0x2 
1e68:01c3: INC byte ptr [0x628e] 
1e68:01c7: MOV AL,[0x628e] 
1e68:01ca: CMP AL,byte ptr [0x628a] 
1e68:01ce: JC 0x1000:e811 
1e68:01d0: JMP 0x1000:e898 
1e68:01d2: MOV byte ptr [0x628e],0x0 
1e68:01d7: JMP 0x1000:e88f 
1e68:01d9: LES BX,[BP + 0xc] 
1e68:01dc: MOV AX,word ptr ES:[BX] 
1e68:01df: ADD AX,word ptr [BP + 0x8] 
1e68:01e2: LES BX,[0x627e] 
1e68:01e6: MOV word ptr ES:[BX],AX 
1e68:01e9: ADD word ptr [BP + 0xc],0x2 
1e68:01ed: ADD word ptr [0x627e],0x2 
1e68:01f2: LES BX,[BP + 0xc] 
1e68:01f5: MOV AX,word ptr ES:[BX] 
1e68:01f8: ADD AX,word ptr [BP + 0xa] 
1e68:01fb: LES BX,[0x627e] 
1e68:01ff: MOV word ptr ES:[BX],AX 
1e68:0202: ADD word ptr [BP + 0xc],0x2 
1e68:0206: ADD word ptr [0x627e],0x2 
1e68:020b: INC byte ptr [0x628e] 
1e68:020f: MOV AL,[0x628e] 
1e68:0212: CMP AL,byte ptr [0x628a] 
1e68:0216: JC 0x1000:e859 
1e68:0218: MOV AL,[0x628c] 
1e68:021b: CMP AL,byte ptr [0x6282] 
1e68:021f: JC 0x1000:e8a4 
1e68:0221: JMP 0x1000:e939 
1e68:0224: TEST byte ptr [0x6289],0x1 
1e68:0229: JZ 0x1000:e8f3 
1e68:022b: MOV byte ptr [0x628e],0x0 
1e68:0230: JMP 0x1000:e8e8 
1e68:0232: LES BX,[BP + 0x16] 
1e68:0235: MOV AL,byte ptr ES:[BX] 
1e68:0238: CBW 
1e68:0239: ADD AX,word ptr [BP + 0x12] 
1e68:023c: LES BX,[0x6284] 
1e68:0240: MOV word ptr ES:[BX],AX 
1e68:0243: INC word ptr [BP + 0x16] 
1e68:0246: ADD word ptr [0x6284],0x2 
1e68:024b: LES BX,[BP + 0x16] 
1e68:024e: MOV AL,byte ptr ES:[BX] 
1e68:0251: CBW 
1e68:0252: ADD AX,word ptr [BP + 0x14] 
1e68:0255: LES BX,[0x6284] 
1e68:0259: MOV word ptr ES:[BX],AX 
1e68:025c: INC word ptr [BP + 0x16] 
1e68:025f: ADD word ptr [0x6284],0x2 
1e68:0264: INC byte ptr [0x628e] 
1e68:0268: MOV AL,[0x628e] 
1e68:026b: CMP AL,byte ptr [0x628b] 
1e68:026f: JC 0x1000:e8b2 
1e68:0271: JMP 0x1000:e939 
1e68:0273: MOV byte ptr [0x628e],0x0 
1e68:0278: JMP 0x1000:e930 
1e68:027a: LES BX,[BP + 0x16] 
1e68:027d: MOV AX,word ptr ES:[BX] 
1e68:0280: ADD AX,word ptr [BP + 0x12] 
1e68:0283: LES BX,[0x6284] 
1e68:0287: MOV word ptr ES:[BX],AX 
1e68:028a: ADD word ptr [BP + 0x16],0x2 
1e68:028e: ADD word ptr [0x6284],0x2 
1e68:0293: LES BX,[BP + 0x16] 
1e68:0296: MOV AX,word ptr ES:[BX] 
1e68:0299: ADD AX,word ptr [BP + 0x14] 
1e68:029c: LES BX,[0x6284] 
1e68:02a0: MOV word ptr ES:[BX],AX 
1e68:02a3: ADD word ptr [BP + 0x16],0x2 
1e68:02a7: ADD word ptr [0x6284],0x2 
1e68:02ac: INC byte ptr [0x628e] 
1e68:02b0: MOV AL,[0x628e] 
1e68:02b3: CMP AL,byte ptr [0x628b] 
1e68:02b7: JC 0x1000:e8fa 
1e68:02b9: MOV word ptr [0x6280],DS 
1e68:02bd: MOV word ptr [0x627e],0x60ec 
1e68:02c3: MOV word ptr [0x6286],DS 
1e68:02c7: MOV word ptr [0x6284],0x61b4 
1e68:02cd: MOV AL,[0x628a] 
1e68:02d0: CMP AL,byte ptr [0x628b] 
1e68:02d4: JNC 0x1000:e964 
1e68:02d6: MOV AL,[0x628a] 
1e68:02d9: MOV [0x629a],AL 
1e68:02dc: MOV AL,[0x628b] 
1e68:02df: MOV [0x629b],AL 
1e68:02e2: JMP 0x1000:e970 
1e68:02e4: MOV AL,[0x628b] 
1e68:02e7: MOV [0x629a],AL 
1e68:02ea: MOV AL,[0x628a] 
1e68:02ed: MOV [0x629b],AL 
1e68:02f0: MOV AL,[0x628c] 
1e68:02f3: CMP AL,byte ptr [0x6298] 
1e68:02f7: JC 0x1000:e97c 
1e68:02f9: JMP 0x1000:eb9c 
1e68:02fc: MOV AL,[0x60ea] 
1e68:02ff: CMP AL,byte ptr [0x60eb] 
1e68:0303: JZ 0x1000:e988 
1e68:0305: JMP 0x1000:ea8e 
1e68:0308: LES BX,[0x627e] 
1e68:030c: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0310: MOV AX,word ptr ES:[BX] 
1e68:0313: LES BX,[BP + 0x1a] 
1e68:0316: MOV word ptr ES:[BX + 0x2],DX 
1e68:031a: MOV word ptr ES:[BX],AX 
1e68:031d: ADD word ptr [0x627e],0x4 
1e68:0322: ADD word ptr [BP + 0x1a],0x4 
1e68:0326: ADD word ptr [0x6284],0x4 
1e68:032b: MOV AL,[0x629b] 
1e68:032e: MOV BX,word ptr [BP + 0x1a] 
1e68:0331: ADD BX,-0x3 
1e68:0334: MOV byte ptr ES:[BX],AL 
1e68:0337: LES BX,[0x6284] 
1e68:033b: ADD BX,-0x2 
1e68:033e: MOV AX,word ptr ES:[BX] 
1e68:0341: LES BX,[BP + 0x1a] 
1e68:0344: MOV word ptr ES:[BX],AX 
1e68:0347: ADD word ptr [BP + 0x1a],0x2 
1e68:034b: MOV byte ptr [0x628e],0x0 
1e68:0350: JMP 0x1000:ea7f 
1e68:0353: MOV AL,[0x628e] 
1e68:0356: CMP AL,byte ptr [0x629a] 
1e68:035a: JNC 0x1000:e9fc 
1e68:035c: LES BX,[0x627e] 
1e68:0360: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0364: MOV AX,word ptr ES:[BX] 
1e68:0367: LES BX,[BP + 0x1a] 
1e68:036a: MOV word ptr ES:[BX + 0x2],DX 
1e68:036e: MOV word ptr ES:[BX],AX 
1e68:0371: ADD word ptr [0x627e],0x4 
1e68:0376: ADD word ptr [BP + 0x1a],0x4 
1e68:037a: JMP 0x1000:ea21 
1e68:037c: MOV AL,[0x628a] 
1e68:037f: CMP AL,byte ptr [0x629a] 
1e68:0383: JNZ 0x1000:ea41 
1e68:0385: LES BX,[0x627e] 
1e68:0389: ADD BX,-0x4 
1e68:038c: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0390: MOV AX,word ptr ES:[BX] 
1e68:0393: LES BX,[BP + 0x1a] 
1e68:0396: MOV word ptr ES:[BX + 0x2],DX 
1e68:039a: MOV word ptr ES:[BX],AX 
1e68:039d: ADD word ptr [BP + 0x1a],0x4 
1e68:03a1: LES BX,[0x6284] 
1e68:03a5: MOV DX,word ptr ES:[BX + 0x2] 
1e68:03a9: MOV AX,word ptr ES:[BX] 
1e68:03ac: LES BX,[BP + 0x1a] 
1e68:03af: MOV word ptr ES:[BX + 0x2],DX 
1e68:03b3: MOV word ptr ES:[BX],AX 
1e68:03b6: ADD word ptr [0x6284],0x4 
1e68:03bb: ADD word ptr [BP + 0x1a],0x4 
1e68:03bf: JMP 0x1000:ea7b 
1e68:03c1: LES BX,[0x627e] 
1e68:03c5: MOV DX,word ptr ES:[BX + 0x2] 
1e68:03c9: MOV AX,word ptr ES:[BX] 
1e68:03cc: LES BX,[BP + 0x1a] 
1e68:03cf: MOV word ptr ES:[BX + 0x2],DX 
1e68:03d3: MOV word ptr ES:[BX],AX 
1e68:03d6: ADD word ptr [0x627e],0x4 
1e68:03db: ADD word ptr [BP + 0x1a],0x4 
1e68:03df: LES BX,[0x6284] 
1e68:03e3: ADD BX,-0x4 
1e68:03e6: MOV DX,word ptr ES:[BX + 0x2] 
1e68:03ea: MOV AX,word ptr ES:[BX] 
1e68:03ed: LES BX,[BP + 0x1a] 
1e68:03f0: MOV word ptr ES:[BX + 0x2],DX 
1e68:03f4: MOV word ptr ES:[BX],AX 
1e68:03f7: ADD word ptr [BP + 0x1a],0x4 
1e68:03fb: INC byte ptr [0x628e] 
1e68:03ff: MOV AL,[0x628e] 
1e68:0402: CMP AL,byte ptr [0x629b] 
1e68:0406: JNC 0x1000:ea8b 
1e68:0408: JMP 0x1000:e9d3 
1e68:040b: JMP 0x1000:ecbd 
1e68:040e: LES BX,[0x627e] 
1e68:0412: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0416: MOV AX,word ptr ES:[BX] 
1e68:0419: LES BX,[BP + 0x1a] 
1e68:041c: MOV word ptr ES:[BX + 0x2],DX 
1e68:0420: MOV word ptr ES:[BX],AX 
1e68:0423: ADD word ptr [0x627e],0x4 
1e68:0428: ADD word ptr [BP + 0x1a],0x4 
1e68:042c: LES BX,[0x627e] 
1e68:0430: ADD BX,-0x2 
1e68:0433: MOV AX,word ptr ES:[BX] 
1e68:0436: LES BX,[BP + 0x1a] 
1e68:0439: MOV word ptr ES:[BX],AX 
1e68:043c: ADD word ptr [BP + 0x1a],0x2 
1e68:0440: LES BX,[0x627e] 
1e68:0444: MOV word ptr [0x6292],ES 
1e68:0448: MOV word ptr [0x6290],BX 
1e68:044c: MOV byte ptr [0x628e],0x0 
1e68:0451: JMP 0x1000:eb0f 
1e68:0453: LES BX,[0x627e] 
1e68:0457: MOV DX,word ptr ES:[BX + 0x2] 
1e68:045b: MOV AX,word ptr ES:[BX] 
1e68:045e: LES BX,[BP + 0x1a] 
1e68:0461: MOV word ptr ES:[BX + 0x2],DX 
1e68:0465: MOV word ptr ES:[BX],AX 
1e68:0468: ADD word ptr [0x627e],0x4 
1e68:046d: ADD word ptr [BP + 0x1a],0x4 
1e68:0471: LES BX,[0x6284] 
1e68:0475: MOV DX,word ptr ES:[BX + 0x6] 
1e68:0479: MOV AX,word ptr ES:[BX + 0x4] 
1e68:047d: LES BX,[BP + 0x1a] 
1e68:0480: MOV word ptr ES:[BX + 0x2],DX 
1e68:0484: MOV word ptr ES:[BX],AX 
1e68:0487: ADD word ptr [BP + 0x1a],0x4 
1e68:048b: INC byte ptr [0x628e] 
1e68:048f: MOV AL,[0x628e] 
1e68:0492: CMP AL,byte ptr [0x628a] 
1e68:0496: JC 0x1000:ead3 
1e68:0498: LES BX,[0x6284] 
1e68:049c: MOV DX,word ptr ES:[BX + 0x2] 
1e68:04a0: MOV AX,word ptr ES:[BX] 
1e68:04a3: LES BX,[BP + 0x1a] 
1e68:04a6: MOV word ptr ES:[BX + 0x2],DX 
1e68:04aa: MOV word ptr ES:[BX],AX 
1e68:04ad: ADD word ptr [0x6284],0x4 
1e68:04b2: ADD word ptr [BP + 0x1a],0x4 
1e68:04b6: LES BX,[0x6284] 
1e68:04ba: ADD BX,-0x2 
1e68:04bd: MOV AX,word ptr ES:[BX] 
1e68:04c0: LES BX,[BP + 0x1a] 
1e68:04c3: MOV word ptr ES:[BX],AX 
1e68:04c6: ADD word ptr [BP + 0x1a],0x2 
1e68:04ca: MOV byte ptr [0x628e],0x0 
1e68:04cf: JMP 0x1000:eb8c 
1e68:04d1: LES BX,[0x6290] 
1e68:04d5: MOV DX,word ptr ES:[BX + 0x2] 
1e68:04d9: MOV AX,word ptr ES:[BX] 
1e68:04dc: LES BX,[BP + 0x1a] 
1e68:04df: MOV word ptr ES:[BX + 0x2],DX 
1e68:04e3: MOV word ptr ES:[BX],AX 
1e68:04e6: ADD word ptr [BP + 0x1a],0x4 
1e68:04ea: LES BX,[0x6284] 
1e68:04ee: MOV DX,word ptr ES:[BX + 0x2] 
1e68:04f2: MOV AX,word ptr ES:[BX] 
1e68:04f5: LES BX,[BP + 0x1a] 
1e68:04f8: MOV word ptr ES:[BX + 0x2],DX 
1e68:04fc: MOV word ptr ES:[BX],AX 
1e68:04ff: ADD word ptr [0x6284],0x4 
1e68:0504: ADD word ptr [BP + 0x1a],0x4 
1e68:0508: INC byte ptr [0x628e] 
1e68:050c: MOV AL,[0x628e] 
1e68:050f: CMP AL,byte ptr [0x628b] 
1e68:0513: JC 0x1000:eb51 
1e68:0515: INC byte ptr [0x628d] 
1e68:0519: JMP 0x1000:ecbd 
1e68:051c: MOV AL,[0x627c] 
1e68:051f: CMP AL,byte ptr [0x6298] 
1e68:0523: JZ 0x1000:eba8 
1e68:0525: JMP 0x1000:ec34 
1e68:0528: LES BX,[0x6284] 
1e68:052c: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0530: MOV AX,word ptr ES:[BX] 
1e68:0533: LES BX,[BP + 0x1a] 
1e68:0536: MOV word ptr ES:[BX + 0x2],DX 
1e68:053a: MOV word ptr ES:[BX],AX 
1e68:053d: ADD word ptr [0x6284],0x4 
1e68:0542: ADD word ptr [BP + 0x1a],0x4 
1e68:0546: LES BX,[0x6284] 
1e68:054a: ADD BX,-0x2 
1e68:054d: MOV AX,word ptr ES:[BX] 
1e68:0550: LES BX,[BP + 0x1a] 
1e68:0553: MOV word ptr ES:[BX],AX 
1e68:0556: ADD word ptr [BP + 0x1a],0x2 
1e68:055a: LES BX,[0x6284] 
1e68:055e: MOV word ptr [0x6292],ES 
1e68:0562: MOV word ptr [0x6290],BX 
1e68:0566: MOV byte ptr [0x628e],0x0 
1e68:056b: JMP 0x1000:ec28 
1e68:056d: LES BX,[0x6290] 
1e68:0571: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0575: MOV AX,word ptr ES:[BX] 
1e68:0578: LES BX,[BP + 0x1a] 
1e68:057b: MOV word ptr ES:[BX + 0x2],DX 
1e68:057f: MOV word ptr ES:[BX],AX 
1e68:0582: ADD word ptr [BP + 0x1a],0x4 
1e68:0586: LES BX,[0x6284] 
1e68:058a: MOV DX,word ptr ES:[BX + 0x2] 
1e68:058e: MOV AX,word ptr ES:[BX] 
1e68:0591: LES BX,[BP + 0x1a] 
1e68:0594: MOV word ptr ES:[BX + 0x2],DX 
1e68:0598: MOV word ptr ES:[BX],AX 
1e68:059b: ADD word ptr [0x6284],0x4 
1e68:05a0: ADD word ptr [BP + 0x1a],0x4 
1e68:05a4: INC byte ptr [0x628e] 
1e68:05a8: MOV AL,[0x628e] 
1e68:05ab: CMP AL,byte ptr [0x628b] 
1e68:05af: JC 0x1000:ebed 
1e68:05b1: JMP 0x1000:ecbd 
1e68:05b4: LES BX,[0x627e] 
1e68:05b8: MOV DX,word ptr ES:[BX + 0x2] 
1e68:05bc: MOV AX,word ptr ES:[BX] 
1e68:05bf: LES BX,[BP + 0x1a] 
1e68:05c2: MOV word ptr ES:[BX + 0x2],DX 
1e68:05c6: MOV word ptr ES:[BX],AX 
1e68:05c9: ADD word ptr [0x627e],0x4 
1e68:05ce: ADD word ptr [BP + 0x1a],0x4 
1e68:05d2: LES BX,[0x627e] 
1e68:05d6: ADD BX,-0x2 
1e68:05d9: MOV AX,word ptr ES:[BX] 
1e68:05dc: LES BX,[BP + 0x1a] 
1e68:05df: MOV word ptr ES:[BX],AX 
1e68:05e2: ADD word ptr [BP + 0x1a],0x2 
1e68:05e6: LES BX,[0x627e] 
1e68:05ea: MOV word ptr [0x6292],ES 
1e68:05ee: MOV word ptr [0x6290],BX 
1e68:05f2: MOV byte ptr [0x628e],0x0 
1e68:05f7: JMP 0x1000:ecb4 
1e68:05f9: LES BX,[0x627e] 
1e68:05fd: MOV DX,word ptr ES:[BX + 0x2] 
1e68:0601: MOV AX,word ptr ES:[BX] 
1e68:0604: LES BX,[BP + 0x1a] 
1e68:0607: MOV word ptr ES:[BX + 0x2],DX 
1e68:060b: MOV word ptr ES:[BX],AX 
1e68:060e: ADD word ptr [0x627e],0x4 
1e68:0613: ADD word ptr [BP + 0x1a],0x4 
1e68:0617: LES BX,[0x6290] 
1e68:061b: MOV DX,word ptr ES:[BX + 0x2] 
1e68:061f: MOV AX,word ptr ES:[BX] 
1e68:0622: LES BX,[BP + 0x1a] 
1e68:0625: MOV word ptr ES:[BX + 0x2],DX 
1e68:0629: MOV word ptr ES:[BX],AX 
1e68:062c: ADD word ptr [BP + 0x1a],0x4 
1e68:0630: INC byte ptr [0x628e] 
1e68:0634: MOV AL,[0x628e] 
1e68:0637: CMP AL,byte ptr [0x628a] 
1e68:063b: JC 0x1000:ec79 
1e68:063d: INC byte ptr [0x628c] 
1e68:0641: MOV AL,[0x628c] 
1e68:0644: CMP AL,byte ptr [0x6299] 
1e68:0648: JNC 0x1000:eccd 
1e68:064a: JMP 0x1000:e773 
1e68:064d: MOV AL,[0x628d] 
1e68:0650: LES BX,[0x6294] 
1e68:0654: MOV byte ptr ES:[BX + 0x1],AL 
1e68:0658: POP BP 
1e68:0659: RETF 
