14ce:0295: PUSH BP 
14ce:0296: MOV BP,SP 
14ce:0298: SUB SP,0x4 
14ce:029b: CMP word ptr [BP + 0x8],-0x1 
14ce:029f: JZ 0x1000:4f84 
14ce:02a1: JMP 0x1000:5052 
14ce:02a4: MOV BX,word ptr [BP + 0x6] 
14ce:02a7: SHL BX,0x1 
14ce:02a9: MOV AX,word ptr [BX + 0xa40] 
14ce:02ad: MOV BX,word ptr [BP + 0x6] 
14ce:02b0: SHL BX,0x1 
14ce:02b2: MOV word ptr [BX + 0xa70],AX 
14ce:02b6: MOV word ptr [BP + -0x2],0x0 
14ce:02bb: JMP 0x1000:4fef 
14ce:02bd: MOV word ptr [BP + -0x4],0x1 
14ce:02c2: JMP 0x1000:4fcd 
14ce:02c4: MOV AX,0xd7 
14ce:02c7: PUSH AX 
14ce:02c8: MOV AX,0x78 
14ce:02cb: PUSH AX 
14ce:02cc: CALLF 0x2000:4960 
14ce:02d1: ADD SP,0x4 
14ce:02d4: XOR AX,AX 
14ce:02d6: PUSH AX 
14ce:02d7: MOV AX,word ptr [BP + -0x2] 
14ce:02da: NEG AX 
14ce:02dc: PUSH AX 
14ce:02dd: PUSH word ptr [BP + 0x6] 
14ce:02e0: PUSH word ptr [BP + -0x4] 
14ce:02e3: PUSH CS 
14ce:02e4: CALL 0x1000:4ce5 
14ce:02e7: ADD SP,0x8 
14ce:02ea: INC word ptr [BP + -0x4] 
14ce:02ed: CMP word ptr [BP + -0x4],0x5 
14ce:02f1: JLE 0x1000:4fa4 
14ce:02f3: MOV AX,0x13f 
14ce:02f6: PUSH AX 
14ce:02f7: XOR AX,AX 
14ce:02f9: PUSH AX 
14ce:02fa: CALLF 0x2000:4960 
14ce:02ff: ADD SP,0x4 
14ce:0302: PUSH CS 
14ce:0303: CALL 0x1000:4d35 
14ce:0306: CALLF 0x2000:5569 
14ce:030b: ADD word ptr [BP + -0x2],0x2 
14ce:030f: CMP word ptr [BP + -0x2],0x18 
14ce:0313: JL 0x1000:4f9d 
14ce:0315: MOV word ptr [BP + -0x4],0x0 
14ce:031a: JMP 0x1000:503a 
14ce:031c: MOV AX,word ptr [BP + -0x4] 
14ce:031f: INC AX 
14ce:0320: MOV DX,0xc 
14ce:0323: MUL DX 
14ce:0325: MOV BX,AX 
14ce:0327: ADD BX,0xa34 
14ce:032b: MOV AX,DS 
14ce:032d: MOV ES,AX 
14ce:032f: MOV AX,word ptr [BP + 0x6] 
14ce:0332: SHL AX,0x1 
14ce:0334: ADD BX,AX 
14ce:0336: MOV AX,word ptr ES:[BX] 
14ce:0339: PUSH AX 
14ce:033a: MOV AX,word ptr [BP + -0x4] 
14ce:033d: MOV DX,0xc 
14ce:0340: MUL DX 
14ce:0342: MOV BX,AX 
14ce:0344: ADD BX,0xa34 
14ce:0348: MOV AX,DS 
14ce:034a: MOV ES,AX 
14ce:034c: MOV AX,word ptr [BP + 0x6] 
14ce:034f: SHL AX,0x1 
14ce:0351: ADD BX,AX 
14ce:0353: POP AX 
14ce:0354: MOV word ptr ES:[BX],AX 
14ce:0357: INC word ptr [BP + -0x4] 
14ce:035a: CMP word ptr [BP + -0x4],0x4 
14ce:035e: JLE 0x1000:4ffc 
14ce:0360: MOV BX,word ptr [BP + 0x6] 
14ce:0363: SHL BX,0x1 
14ce:0365: MOV AX,word ptr [BX + 0xa40] 
14ce:0369: MOV BX,word ptr [BP + 0x6] 
14ce:036c: SHL BX,0x1 
14ce:036e: MOV word ptr [BX + 0xa70],AX 
14ce:0372: CMP word ptr [BP + 0x8],0x1 
14ce:0376: JZ 0x1000:505b 
14ce:0378: JMP 0x1000:5126 
14ce:037b: MOV BX,word ptr [BP + 0x6] 
14ce:037e: SHL BX,0x1 
14ce:0380: MOV AX,word ptr [BX + 0xa64] 
14ce:0384: MOV BX,word ptr [BP + 0x6] 
14ce:0387: SHL BX,0x1 
14ce:0389: MOV word ptr [BX + 0xa34],AX 
14ce:038d: MOV word ptr [BP + -0x2],0x0 
14ce:0392: JMP 0x1000:50c3 
14ce:0394: MOV word ptr [BP + -0x4],0x0 
14ce:0399: JMP 0x1000:50a1 
14ce:039b: MOV AX,0xd7 
14ce:039e: PUSH AX 
14ce:039f: MOV AX,0x78 
14ce:03a2: PUSH AX 
14ce:03a3: CALLF 0x2000:4960 
14ce:03a8: ADD SP,0x4 
14ce:03ab: XOR AX,AX 
14ce:03ad: PUSH AX 
14ce:03ae: PUSH word ptr [BP + -0x2] 
14ce:03b1: PUSH word ptr [BP + 0x6] 
14ce:03b4: PUSH word ptr [BP + -0x4] 
14ce:03b7: PUSH CS 
14ce:03b8: CALL 0x1000:4ce5 
14ce:03bb: ADD SP,0x8 
14ce:03be: INC word ptr [BP + -0x4] 
14ce:03c1: CMP word ptr [BP + -0x4],0x4 
14ce:03c5: JLE 0x1000:507b 
14ce:03c7: MOV AX,0x13f 
14ce:03ca: PUSH AX 
14ce:03cb: XOR AX,AX 
14ce:03cd: PUSH AX 
14ce:03ce: CALLF 0x2000:4960 
14ce:03d3: ADD SP,0x4 
14ce:03d6: PUSH CS 
14ce:03d7: CALL 0x1000:4d35 
14ce:03da: CALLF 0x2000:5569 
14ce:03df: ADD word ptr [BP + -0x2],0x2 
14ce:03e3: CMP word ptr [BP + -0x2],0x18 
14ce:03e7: JL 0x1000:5074 
14ce:03e9: MOV word ptr [BP + -0x4],0x5 
14ce:03ee: JMP 0x1000:510e 
14ce:03f0: MOV AX,word ptr [BP + -0x4] 
14ce:03f3: DEC AX 
14ce:03f4: MOV DX,0xc 
14ce:03f7: MUL DX 
14ce:03f9: MOV BX,AX 
14ce:03fb: ADD BX,0xa34 
14ce:03ff: MOV AX,DS 
14ce:0401: MOV ES,AX 
14ce:0403: MOV AX,word ptr [BP + 0x6] 
14ce:0406: SHL AX,0x1 
14ce:0408: ADD BX,AX 
14ce:040a: MOV AX,word ptr ES:[BX] 
14ce:040d: PUSH AX 
14ce:040e: MOV AX,word ptr [BP + -0x4] 
14ce:0411: MOV DX,0xc 
14ce:0414: MUL DX 
14ce:0416: MOV BX,AX 
14ce:0418: ADD BX,0xa34 
14ce:041c: MOV AX,DS 
14ce:041e: MOV ES,AX 
14ce:0420: MOV AX,word ptr [BP + 0x6] 
14ce:0423: SHL AX,0x1 
14ce:0425: ADD BX,AX 
14ce:0427: POP AX 
14ce:0428: MOV word ptr ES:[BX],AX 
14ce:042b: DEC word ptr [BP + -0x4] 
14ce:042e: CMP word ptr [BP + -0x4],0x1 
14ce:0432: JGE 0x1000:50d0 
14ce:0434: MOV BX,word ptr [BP + 0x6] 
14ce:0437: SHL BX,0x1 
14ce:0439: MOV AX,word ptr [BX + 0xa64] 
14ce:043d: MOV BX,word ptr [BP + 0x6] 
14ce:0440: SHL BX,0x1 
14ce:0442: MOV word ptr [BX + 0xa34],AX 
14ce:0446: MOV SP,BP 
14ce:0448: POP BP 
14ce:0449: RETF 
