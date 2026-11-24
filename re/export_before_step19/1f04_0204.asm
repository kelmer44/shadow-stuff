1f04:0204: PUSH BP 
1f04:0205: MOV BP,SP 
1f04:0207: SUB SP,0x36 
1f04:020a: MOV word ptr [BP + -0x28],0x0 
1f04:020f: MOV word ptr [BP + -0x2a],0x0 
1f04:0214: MOV word ptr [BP + -0x26],0x1 
1f04:0219: MOV word ptr [BP + -0x24],0x0 
1f04:021e: MOV word ptr [0x420c],0xffff 
1f04:0224: CMP byte ptr [0x3d2a],0x0 
1f04:0229: JZ 0x1000:f26e 
1f04:022b: JMP 0x1000:f42c 
1f04:022e: MOV byte ptr [0x608a],0x0 
1f04:0233: MOV word ptr [0x4628],0x0 
1f04:0239: MOV AX,0x3 
1f04:023c: PUSH AX 
1f04:023d: MOV AX,0x2 
1f04:0240: PUSH AX 
1f04:0241: MOV AX,0x1 
1f04:0244: PUSH AX 
1f04:0245: XOR AX,AX 
1f04:0247: PUSH AX 
1f04:0248: PUSH CS 
1f04:0249: CALL 0x1000:f04b 
1f04:024c: ADD SP,0x8 
1f04:024f: XOR DX,DX 
1f04:0251: MOV AX,0x20 
1f04:0254: PUSH DX 
1f04:0255: PUSH AX 
1f04:0256: PUSH SS 
1f04:0257: LEA AX,[BP + -0x22] 
1f04:025a: PUSH AX 
1f04:025b: PUSH word ptr [0x427c] 
1f04:025f: PUSH word ptr [0x427a] 
1f04:0263: CALLF 0x2000:32e1 
1f04:0268: ADD SP,0xc 
1f04:026b: MOV word ptr [BP + -0x34],DX 
1f04:026e: MOV word ptr [BP + -0x36],AX 
1f04:0271: MOV BX,SS 
1f04:0273: MOV ES,BX 
1f04:0275: LEA BX,[BP + -0x7] 
1f04:0278: MOV word ptr [BP + -0x30],ES 
1f04:027b: MOV word ptr [BP + -0x32],BX 
1f04:027e: MOV DX,word ptr ES:[BX + 0x2] 
1f04:0282: MOV AX,word ptr ES:[BX] 
1f04:0285: AND AX,0xffff 
1f04:0288: AND DX,0xff 
1f04:028c: MOV word ptr [BP + -0x2c],DX 
1f04:028f: MOV word ptr [BP + -0x2e],AX 
1f04:0292: ADD AX,0x1f 
1f04:0295: ADC DX,0x0 
1f04:0298: MOV word ptr [BP + -0x2c],DX 
1f04:029b: MOV word ptr [BP + -0x2e],AX 
1f04:029e: CMP byte ptr [BP + -0x22],0x0 
1f04:02a2: JZ 0x1000:f2ec 
1f04:02a4: MOV word ptr [0x427e],0x1 
1f04:02aa: JMP 0x1000:f2f2 
1f04:02ac: MOV word ptr [0x427e],0x0 
1f04:02b2: CMP word ptr [BP + -0x2c],0x1 
1f04:02b6: JC 0x1000:f32c 
1f04:02b8: JA 0x1000:f300 
1f04:02ba: CMP word ptr [BP + -0x2e],0x0 
1f04:02be: JBE 0x1000:f32c 
1f04:02c0: CMP word ptr [BP + -0x2c],0x1 
1f04:02c4: JA 0x1000:f314 
1f04:02c6: JNZ 0x1000:f30e 
1f04:02c8: CMP word ptr [BP + -0x2e],-0x21 
1f04:02cc: JA 0x1000:f314 
1f04:02ce: MOV byte ptr [BP + -0x22],0x2 
1f04:02d2: JMP 0x1000:f32c 
1f04:02d4: CMP word ptr [BP + -0x2c],0x2 
1f04:02d8: JA 0x1000:f328 
1f04:02da: JNZ 0x1000:f322 
1f04:02dc: CMP word ptr [BP + -0x2e],-0x42 
1f04:02e0: JA 0x1000:f328 
1f04:02e2: MOV byte ptr [BP + -0x22],0x3 
1f04:02e6: JMP 0x1000:f32c 
1f04:02e8: MOV byte ptr [BP + -0x22],0x4 
1f04:02ec: MOV AL,byte ptr [BP + -0x22] 
1f04:02ef: MOV byte ptr [BP + -0x1],AL 
1f04:02f2: MOV AL,byte ptr [BP + -0x1] 
1f04:02f5: MOV AH,0x0 
1f04:02f7: MOV [0x629c],AX 
1f04:02fa: MOV word ptr [BP + -0x24],0x0 
1f04:02ff: JMP 0x1000:f410 
1f04:0302: MOV DX,word ptr [BP + -0x28] 
1f04:0305: MOV AX,word ptr [BP + -0x2a] 
1f04:0308: ADD AX,0xffdf 
1f04:030b: ADC DX,0x0 
1f04:030e: MOV CX,word ptr [BP + -0x2c] 
1f04:0311: MOV BX,word ptr [BP + -0x2e] 
1f04:0314: ADD BX,-0x20 
1f04:0317: ADC CX,-0x1 
1f04:031a: CMP DX,CX 
1f04:031c: JA 0x1000:f397 
1f04:031e: JC 0x1000:f364 
1f04:0320: CMP AX,BX 
1f04:0322: JNC 0x1000:f397 
1f04:0324: XOR DX,DX 
1f04:0326: MOV AX,0xffdf 
1f04:0329: PUSH DX 
1f04:032a: PUSH AX 
1f04:032b: MOV DX,word ptr [0x5e94] 
1f04:032f: MOV AX,[0x5e92] 
1f04:0332: ADD AX,0x20 
1f04:0335: PUSH DX 
1f04:0336: PUSH AX 
1f04:0337: PUSH word ptr [0x427c] 
1f04:033b: PUSH word ptr [0x427a] 
1f04:033f: CALLF 0x2000:32e1 
1f04:0344: ADD SP,0xc 
1f04:0347: MOV word ptr [BP + -0x34],DX 
1f04:034a: MOV word ptr [BP + -0x36],AX 
1f04:034d: ADD word ptr [BP + -0x2a],-0x21 
1f04:0351: ADC word ptr [BP + -0x28],0x0 
1f04:0355: JMP 0x1000:f3d5 
1f04:0357: MOV DX,word ptr [BP + -0x2c] 
1f04:035a: MOV AX,word ptr [BP + -0x2e] 
1f04:035d: ADD AX,0xffe0 
1f04:0360: ADC DX,-0x1 
1f04:0363: SUB AX,word ptr [BP + -0x2a] 
1f04:0366: SBB DX,word ptr [BP + -0x28] 
1f04:0369: PUSH DX 
1f04:036a: PUSH AX 
1f04:036b: MOV DX,word ptr [0x5e94] 
1f04:036f: MOV AX,[0x5e92] 
1f04:0372: ADD AX,0x20 
1f04:0375: PUSH DX 
1f04:0376: PUSH AX 
1f04:0377: PUSH word ptr [0x427c] 
1f04:037b: PUSH word ptr [0x427a] 
1f04:037f: CALLF 0x2000:32e1 
1f04:0384: ADD SP,0xc 
1f04:0387: MOV word ptr [BP + -0x34],DX 
1f04:038a: MOV word ptr [BP + -0x36],AX 
1f04:038d: SUB word ptr [BP + -0x36],0x1 
1f04:0391: SBB word ptr [BP + -0x34],0x0 
1f04:0395: PUSH word ptr [BP + -0x34] 
1f04:0398: PUSH word ptr [BP + -0x36] 
1f04:039b: PUSH SS 
1f04:039c: LEA AX,[BP + -0x22] 
1f04:039f: PUSH AX 
1f04:03a0: PUSH CS 
1f04:03a1: CALL 0x1000:f087 
1f04:03a4: ADD SP,0x8 
1f04:03a7: INC byte ptr [0x3d2a] 
1f04:03ab: ADD word ptr [0x4628],0x4 
1f04:03b0: MOV AX,[0x4628] 
1f04:03b3: ADD AX,0x3 
1f04:03b6: PUSH AX 
1f04:03b7: MOV AX,[0x4628] 
1f04:03ba: INC AX 
1f04:03bb: INC AX 
1f04:03bc: PUSH AX 
1f04:03bd: MOV AX,[0x4628] 
1f04:03c0: INC AX 
1f04:03c1: PUSH AX 
1f04:03c2: PUSH word ptr [0x4628] 
1f04:03c6: PUSH CS 
1f04:03c7: CALL 0x1000:f04b 
1f04:03ca: ADD SP,0x8 
1f04:03cd: INC word ptr [BP + -0x24] 
1f04:03d0: MOV AL,byte ptr [BP + -0x1] 
1f04:03d3: MOV AH,0x0 
1f04:03d5: CMP AX,word ptr [BP + -0x24] 
1f04:03d8: JLE 0x1000:f41d 
1f04:03da: JMP 0x1000:f342 
1f04:03dd: CMP word ptr [BP + -0x24],0x0 
1f04:03e1: JNZ 0x1000:f426 
1f04:03e3: JMP 0x1000:f342 
1f04:03e6: MOV AL,[0x3d2a] 
1f04:03e9: MOV [0x608a],AL 
1f04:03ec: MOV AL,[0x3d2a] 
1f04:03ef: CMP AL,byte ptr [0x608a] 
1f04:03f3: JNZ 0x1000:f44b 
1f04:03f5: MOV AX,0x3 
1f04:03f8: PUSH AX 
1f04:03f9: MOV AX,0x2 
1f04:03fc: PUSH AX 
1f04:03fd: MOV AX,0x1 
1f04:0400: PUSH AX 
1f04:0401: XOR AX,AX 
1f04:0403: PUSH AX 
1f04:0404: PUSH CS 
1f04:0405: CALL 0x1000:f04b 
1f04:0408: ADD SP,0x8 
1f04:040b: CALLF 0x1000:f938 
1f04:0410: PUSH word ptr [0x5e94] 
1f04:0414: PUSH word ptr [0x5e92] 
1f04:0418: CALLF 0x1000:fb46 
1f04:041d: ADD SP,0x4 
1f04:0420: DEC byte ptr [0x3d2a] 
1f04:0424: MOV SP,BP 
1f04:0426: POP BP 
1f04:0427: RETF 
