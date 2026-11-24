1cc6:0250: PUSH BP 
1cc6:0251: MOV BP,SP 
1cc6:0253: SUB SP,0x6 
1cc6:0256: MOV AX,word ptr [BP + 0x6] 
1cc6:0259: MOV DX,0x34 
1cc6:025c: MUL DX 
1cc6:025e: MOV BX,AX 
1cc6:0260: ADD BX,0x2e54 
1cc6:0264: MOV AX,DS 
1cc6:0266: MOV ES,AX 
1cc6:0268: MOV word ptr [BP + -0x4],ES 
1cc6:026b: MOV word ptr [BP + -0x6],BX 
1cc6:026e: CMP byte ptr ES:[BX + 0x17],0x8 
1cc6:0273: JZ 0x1000:cef4 
1cc6:0275: MOV AL,byte ptr ES:[BX + 0x16] 
1cc6:0279: MOV AH,0x0 
1cc6:027b: PUSH AX 
1cc6:027c: MOV AL,byte ptr ES:[BX + 0x15] 
1cc6:0280: MOV AH,0x0 
1cc6:0282: PUSH AX 
1cc6:0283: PUSH SS 
1cc6:0284: LEA AX,[BP + 0xa] 
1cc6:0287: PUSH AX 
1cc6:0288: PUSH SS 
1cc6:0289: LEA AX,[BP + 0x8] 
1cc6:028c: PUSH AX 
1cc6:028d: PUSH CS 
1cc6:028e: CALL 0x1000:cc94 
1cc6:0291: ADD SP,0xc 
1cc6:0294: PUSH word ptr [BP + 0xa] 
1cc6:0297: PUSH word ptr [BP + 0x8] 
1cc6:029a: LES BX,[BP + -0x6] 
1cc6:029d: PUSH word ptr ES:[BX + 0x2] 
1cc6:02a1: PUSH word ptr ES:[BX] 
1cc6:02a4: PUSH CS 
1cc6:02a5: CALL 0x1000:cc68 
1cc6:02a8: ADD SP,0x8 
1cc6:02ab: MOV word ptr [BP + -0x2],AX 
1cc6:02ae: CMP AX,0x3 
1cc6:02b1: JNZ 0x1000:cf18 
1cc6:02b3: XOR AX,AX 
1cc6:02b5: JMP 0x1000:cf9a 
1cc6:02b8: PUSH word ptr [BP + -0x4] 
1cc6:02bb: PUSH word ptr [BP + -0x6] 
1cc6:02be: PUSH CS 
1cc6:02bf: CALL 0x1000:ce82 
1cc6:02c2: ADD SP,0x4 
1cc6:02c5: MOV AX,word ptr [BP + 0x8] 
1cc6:02c8: LES BX,[BP + -0x6] 
1cc6:02cb: MOV word ptr ES:[BX + 0x24],AX 
1cc6:02cf: MOV AX,word ptr [BP + 0xa] 
1cc6:02d2: MOV word ptr ES:[BX + 0x26],AX 
1cc6:02d6: CMP word ptr [BP + -0x2],0x0 
1cc6:02da: JNZ 0x1000:cf64 
1cc6:02dc: TEST word ptr ES:[BX + 0x22],0x3 
1cc6:02e2: JNZ 0x1000:cf59 
1cc6:02e4: MOV AX,0x2 
1cc6:02e7: PUSH AX 
1cc6:02e8: CALLF 0x1000:7052 
1cc6:02ed: INC SP 
1cc6:02ee: INC SP 
1cc6:02ef: INC AX 
1cc6:02f0: LES BX,[BP + -0x6] 
1cc6:02f3: OR word ptr ES:[BX + 0x22],AX 
1cc6:02f7: JMP 0x1000:cf77 
1cc6:02f9: LES BX,[BP + -0x6] 
1cc6:02fc: XOR word ptr ES:[BX + 0x22],0x3 
1cc6:0302: JMP 0x1000:cf77 
1cc6:0304: LES BX,[BP + -0x6] 
1cc6:0307: AND word ptr ES:[BX + 0x22],0xfffc 
1cc6:030d: MOV AX,word ptr [BP + -0x2] 
1cc6:0310: XOR AX,0x3 
1cc6:0313: OR word ptr ES:[BX + 0x22],AX 
1cc6:0317: MOV AX,0x4 
1cc6:031a: PUSH AX 
1cc6:031b: PUSH word ptr [BP + -0x4] 
1cc6:031e: PUSH word ptr [BP + -0x6] 
1cc6:0321: CALLF 0x1000:79a7 
1cc6:0326: ADD SP,0x6 
1cc6:0329: PUSH word ptr [BP + -0x4] 
1cc6:032c: PUSH word ptr [BP + -0x6] 
1cc6:032f: CALLF 0x1000:7a2b 
1cc6:0334: ADD SP,0x4 
1cc6:0337: MOV AX,0x1 
1cc6:033a: MOV SP,BP 
1cc6:033c: POP BP 
1cc6:033d: RETF 
