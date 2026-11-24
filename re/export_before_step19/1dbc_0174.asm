1dbc:0174: PUSH BP 
1dbc:0175: MOV BP,SP 
1dbc:0177: SUB SP,0x1c 
1dbc:017a: MOV byte ptr [BP + -0x17],0x0 
1dbc:017e: MOV word ptr [BP + -0x16],0x57 
1dbc:0183: MOV word ptr [BP + -0x14],0x52 
1dbc:0188: MOV word ptr [BP + -0x12],0xe5 
1dbc:018d: MOV word ptr [BP + -0x10],0x7e 
1dbc:0192: MOV word ptr [BP + -0xa],0xffff 
1dbc:0197: INC word ptr [0x5dae] 
1dbc:019b: CALLF 0x1000:12a6 
1dbc:01a0: XOR AX,AX 
1dbc:01a2: PUSH AX 
1dbc:01a3: PUSH AX 
1dbc:01a4: MOV AX,0x1 
1dbc:01a7: PUSH AX 
1dbc:01a8: CALLF 0x2000:2c3b 
1dbc:01ad: ADD SP,0x6 
1dbc:01b0: XOR AX,AX 
1dbc:01b2: PUSH AX 
1dbc:01b3: PUSH AX 
1dbc:01b4: CALLF 0x1000:07c1 
1dbc:01b9: ADD SP,0x4 
1dbc:01bc: PUSH word ptr [0x60d2] 
1dbc:01c0: PUSH word ptr [0x60d0] 
1dbc:01c4: XOR AX,AX 
1dbc:01c6: PUSH AX 
1dbc:01c7: CALLF 0x1000:aad3 
1dbc:01cc: ADD SP,0x6 
1dbc:01cf: MOV word ptr [BP + -0x1a],DX 
1dbc:01d2: MOV word ptr [BP + -0x1c],AX 
1dbc:01d5: PUSH DX 
1dbc:01d6: PUSH AX 
1dbc:01d7: CALLF 0x2000:541e 
1dbc:01dc: ADD SP,0x4 
1dbc:01df: MOV DX,word ptr [BP + -0x12] 
1dbc:01e2: SUB DX,word ptr [BP + -0x16] 
1dbc:01e5: SUB DX,AX 
1dbc:01e7: SHR DX,0x1 
1dbc:01e9: MOV word ptr [BP + -0xe],DX 
1dbc:01ec: MOV AX,word ptr [BP + -0x10] 
1dbc:01ef: SUB AX,word ptr [BP + -0x14] 
1dbc:01f2: ADD AX,0xfff8 
1dbc:01f5: SHR AX,0x1 
1dbc:01f7: MOV word ptr [BP + -0xc],AX 
1dbc:01fa: MOV word ptr [BP + -0x8],0x1 
1dbc:01ff: PUSH word ptr [0x5db6] 
1dbc:0203: PUSH word ptr [0x5db4] 
1dbc:0207: XOR AX,AX 
1dbc:0209: PUSH AX 
1dbc:020a: PUSH AX 
1dbc:020b: MOV AX,[0x564] 
1dbc:020e: ADD AX,0x5e 
1dbc:0211: PUSH AX 
1dbc:0212: CALLF 0x2000:0c43 
1dbc:0217: ADD SP,0xa 
1dbc:021a: MOV AX,0x78 
1dbc:021d: PUSH AX 
1dbc:021e: CALLF 0x1000:b664 
1dbc:0223: INC SP 
1dbc:0224: INC SP 
1dbc:0225: PUSH word ptr [BP + -0x1a] 
1dbc:0228: PUSH word ptr [BP + -0x1c] 
1dbc:022b: PUSH word ptr [0x59f2] 
1dbc:022f: PUSH word ptr [0x59f0] 
1dbc:0233: MOV AX,word ptr [BP + -0x14] 
1dbc:0236: ADD AX,word ptr [BP + -0xc] 
1dbc:0239: INC AX 
1dbc:023a: PUSH AX 
1dbc:023b: MOV AX,word ptr [BP + -0x16] 
1dbc:023e: ADD AX,word ptr [BP + -0xe] 
1dbc:0241: INC AX 
1dbc:0242: PUSH AX 
1dbc:0243: CALLF 0x2000:52a4 
1dbc:0248: ADD SP,0xc 
1dbc:024b: MOV AX,0x77 
1dbc:024e: PUSH AX 
1dbc:024f: CALLF 0x1000:b664 
1dbc:0254: INC SP 
1dbc:0255: INC SP 
1dbc:0256: PUSH word ptr [BP + -0x1a] 
1dbc:0259: PUSH word ptr [BP + -0x1c] 
1dbc:025c: PUSH word ptr [0x59f2] 
1dbc:0260: PUSH word ptr [0x59f0] 
1dbc:0264: MOV AX,word ptr [BP + -0x14] 
1dbc:0267: ADD AX,word ptr [BP + -0xc] 
1dbc:026a: PUSH AX 
1dbc:026b: MOV AX,word ptr [BP + -0x16] 
1dbc:026e: ADD AX,word ptr [BP + -0xe] 
1dbc:0271: PUSH AX 
1dbc:0272: CALLF 0x2000:52a4 
1dbc:0277: ADD SP,0xc 
1dbc:027a: CMP byte ptr [0x5da8],0x1 
1dbc:027f: JNZ 0x1000:de61 
1dbc:0281: MOV AX,0xffff 
1dbc:0284: PUSH AX 
1dbc:0285: MOV AX,0x2 
1dbc:0288: PUSH AX 
1dbc:0289: PUSH DS 
1dbc:028a: MOV AX,0x460a 
1dbc:028d: PUSH AX 
1dbc:028e: PUSH word ptr [0x5a16] 
1dbc:0292: PUSH word ptr [0x5a14] 
1dbc:0296: CALLF 0x1000:f95f 
1dbc:029b: ADD SP,0xc 
1dbc:029e: MOV word ptr [BP + -0xa],AX 
1dbc:02a1: CMP word ptr [BP + -0xa],-0x1 
1dbc:02a5: JZ 0x1000:de6d 
1dbc:02a7: MOV AX,word ptr [BP + -0xa] 
1dbc:02aa: MOV word ptr [BP + -0x8],AX 
1dbc:02ad: MOV AX,word ptr [BP + -0x8] 
1dbc:02b0: MOV DX,0xa 
1dbc:02b3: MUL DX 
1dbc:02b5: MOV BX,AX 
1dbc:02b7: ADD BX,0x460a 
1dbc:02bb: MOV AX,DS 
1dbc:02bd: MOV ES,AX 
1dbc:02bf: MOV word ptr [BP + -0x2],ES 
1dbc:02c2: MOV word ptr [BP + -0x4],BX 
1dbc:02c5: MOV AX,0x77 
1dbc:02c8: PUSH AX 
1dbc:02c9: PUSH word ptr ES:[BX + 0x6] 
1dbc:02cd: PUSH word ptr ES:[BX + 0x4] 
1dbc:02d1: PUSH word ptr ES:[BX + 0x2] 
1dbc:02d5: PUSH word ptr ES:[BX] 
1dbc:02d8: CALLF 0x2000:524e 
1dbc:02dd: ADD SP,0xa 
1dbc:02e0: CALLF 0x2000:5569 
1dbc:02e5: CMP byte ptr [BP + -0x17],0x1 
1dbc:02e9: JNZ 0x1000:deb4 
1dbc:02eb: CALLF 0x1000:12a6 
1dbc:02f0: MOV byte ptr [BP + -0x17],0x0 
1dbc:02f4: CMP word ptr [0x5a0c],0x0 
1dbc:02f9: JNZ 0x1000:decc 
1dbc:02fb: CMP byte ptr [0x5a06],0x0 
1dbc:0300: JNZ 0x1000:decc 
1dbc:0302: CMP byte ptr [0x5a04],0x0 
1dbc:0307: JNZ 0x1000:decc 
1dbc:0309: JMP 0x1000:ddbf 
1dbc:030c: MOV word ptr [BP + -0x6],0x0 
1dbc:0311: TEST word ptr [0x5a0c],0x1 
1dbc:0317: JZ 0x1000:dee0 
1dbc:0319: MOV word ptr [BP + -0x6],0x1 
1dbc:031e: JMP 0x1000:df32 
1dbc:0320: TEST word ptr [0x5a0c],0x2 
1dbc:0326: JZ 0x1000:df32 
1dbc:0328: MOV AX,word ptr [BP + -0x8] 
1dbc:032b: OR AX,AX 
1dbc:032d: JZ 0x1000:def6 
1dbc:032f: CMP AX,0x1 
1dbc:0332: JZ 0x1000:df2d 
1dbc:0334: JMP 0x1000:df32 
1dbc:0336: MOV AX,[0x564] 
1dbc:0339: CMP AX,0x4 
1dbc:033c: JA 0x1000:df32 
1dbc:033e: MOV BX,AX 
1dbc:0340: SHL BX,0x1 
1dbc:0342: JMP word ptr CS:[BX + 0x347] 
1dbc:0351: MOV word ptr [BP + -0x6],0x18 
1dbc:0356: JMP 0x1000:df32 
1dbc:0358: MOV word ptr [BP + -0x6],0x15 
1dbc:035d: JMP 0x1000:df32 
1dbc:035f: MOV word ptr [BP + -0x6],0x24 
1dbc:0364: JMP 0x1000:df32 
1dbc:0366: MOV word ptr [BP + -0x6],0x1f 
1dbc:036b: JMP 0x1000:df32 
1dbc:036d: MOV word ptr [BP + -0x6],0x31 
1dbc:0372: CMP word ptr [BP + -0x6],0x0 
1dbc:0376: JNZ 0x1000:df40 
1dbc:0378: MOV AL,[0x5a06] 
1dbc:037b: MOV AH,0x0 
1dbc:037d: MOV word ptr [BP + -0x6],AX 
1dbc:0380: CMP word ptr [BP + -0x6],0x18 
1dbc:0384: JNZ 0x1000:df4d 
1dbc:0386: CMP word ptr [0x564],0x0 
1dbc:038b: JZ 0x1000:df8d 
1dbc:038d: CMP word ptr [BP + -0x6],0x15 
1dbc:0391: JNZ 0x1000:df5a 
1dbc:0393: CMP word ptr [0x564],0x1 
1dbc:0398: JZ 0x1000:df8d 
1dbc:039a: CMP word ptr [BP + -0x6],0x1f 
1dbc:039e: JNZ 0x1000:df67 
1dbc:03a0: CMP word ptr [0x564],0x2 
1dbc:03a5: JZ 0x1000:df8d 
1dbc:03a7: CMP word ptr [BP + -0x6],0x24 
1dbc:03ab: JNZ 0x1000:df74 
1dbc:03ad: CMP word ptr [0x564],0x3 
1dbc:03b2: JZ 0x1000:df8d 
1dbc:03b4: CMP word ptr [BP + -0x6],0x1f 
1dbc:03b8: JNZ 0x1000:df81 
1dbc:03ba: CMP word ptr [0x564],0x4 
1dbc:03bf: JZ 0x1000:df8d 
1dbc:03c1: CMP word ptr [BP + -0x6],0x1c 
1dbc:03c5: JNZ 0x1000:df98 
1dbc:03c7: CMP word ptr [BP + -0x8],0x0 
1dbc:03cb: JNZ 0x1000:df98 
1dbc:03cd: MOV AX,0x1 
1dbc:03d0: PUSH AX 
1dbc:03d1: CALLF 0x1000:6b53 
1dbc:03d6: INC SP 
1dbc:03d7: INC SP 
1dbc:03d8: CMP word ptr [BP + -0x6],0x31 
1dbc:03dc: JNZ 0x1000:dfa1 
1dbc:03de: JMP 0x1000:e03b 
1dbc:03e1: CMP word ptr [BP + -0x6],0x1 
1dbc:03e5: JNZ 0x1000:dfaa 
1dbc:03e7: JMP 0x1000:e03b 
1dbc:03ea: CMP word ptr [BP + -0x6],0x1c 
1dbc:03ee: JNZ 0x1000:dfb9 
1dbc:03f0: CMP word ptr [BP + -0x8],0x1 
1dbc:03f4: JNZ 0x1000:dfb9 
1dbc:03f6: JMP 0x1000:e03b 
1dbc:03f9: TEST byte ptr [0x5a04],0x8 
1dbc:03fe: JNZ 0x1000:dfde 
1dbc:0400: TEST byte ptr [0x5a04],0x4 
1dbc:0405: JNZ 0x1000:dfde 
1dbc:0407: TEST byte ptr [0x5a04],0x1 
1dbc:040c: JNZ 0x1000:dfde 
1dbc:040e: TEST byte ptr [0x5a04],0x2 
1dbc:0413: JNZ 0x1000:dfde 
1dbc:0415: CMP word ptr [BP + -0x6],0xf 
1dbc:0419: JZ 0x1000:dfde 
1dbc:041b: JMP 0x1000:ddbf 
1dbc:041e: MOV byte ptr [BP + -0x17],0x1 
1dbc:0422: CMP word ptr [BP + -0x8],0x0 
1dbc:0426: JNZ 0x1000:dfef 
1dbc:0428: MOV word ptr [BP + -0x8],0x1 
1dbc:042d: JMP 0x1000:dff4 
1dbc:042f: MOV word ptr [BP + -0x8],0x0 
1dbc:0434: CMP byte ptr [0x5da8],0x1 
1dbc:0439: JZ 0x1000:dffe 
1dbc:043b: JMP 0x1000:ddbf 
1dbc:043e: CMP word ptr [BP + -0xa],-0x1 
1dbc:0442: JNZ 0x1000:e007 
1dbc:0444: JMP 0x1000:ddbf 
1dbc:0447: MOV AX,word ptr [BP + -0x8] 
1dbc:044a: MOV DX,0xa 
1dbc:044d: MUL DX 
1dbc:044f: MOV BX,AX 
1dbc:0451: ADD BX,0x460a 
1dbc:0455: MOV AX,DS 
1dbc:0457: MOV ES,AX 
1dbc:0459: MOV word ptr [BP + -0x2],ES 
1dbc:045c: MOV word ptr [BP + -0x4],BX 
1dbc:045f: MOV AX,word ptr ES:[BX + 0x4] 
1dbc:0463: ADD AX,word ptr ES:[BX] 
1dbc:0466: SAR AX,0x1 
1dbc:0468: MOV [0x5a14],AX 
1dbc:046b: MOV AX,word ptr ES:[BX + 0x2] 
1dbc:046f: ADD AX,word ptr ES:[BX + 0x6] 
1dbc:0473: SAR AX,0x1 
1dbc:0475: MOV [0x5a16],AX 
1dbc:0478: JMP 0x1000:ddbf 
1dbc:047b: MOV AX,0xa 
1dbc:047e: PUSH AX 
1dbc:047f: CALLF 0x1000:1809 
1dbc:0484: INC SP 
1dbc:0485: INC SP 
1dbc:0486: DEC word ptr [0x5dae] 
1dbc:048a: XOR AX,AX 
1dbc:048c: MOV SP,BP 
1dbc:048e: POP BP 
1dbc:048f: RETF 
