1b34:0483: PUSH BP 
1b34:0484: MOV BP,SP 
1b34:0486: SUB SP,0x4 
1b34:0489: MOV word ptr [BP + -0x4],0x0 
1b34:048e: MOV word ptr [BP + -0x2],0x0 
1b34:0493: LES BX,[BP + 0x6] 
1b34:0496: MOV word ptr [0x6088],ES 
1b34:049a: MOV word ptr [0x6086],BX 
1b34:049e: XOR AX,AX 
1b34:04a0: MOV [0x5ef0],AX 
1b34:04a3: MOV [0x5eee],AX 
1b34:04a6: MOV [0x3d52],AX 
1b34:04a9: MOV [0x60c4],AX 
1b34:04ac: JMP 0x1000:b859 
1b34:04ae: PUSH word ptr [BP + 0x8] 
1b34:04b1: PUSH word ptr [BP + 0x6] 
1b34:04b4: CALLF 0x2000:541e 
1b34:04b9: ADD SP,0x4 
1b34:04bc: MOV word ptr [BP + -0x4],AX 
1b34:04bf: MOV BX,0x4 
1b34:04c2: CWD 
1b34:04c3: IDIV BX 
1b34:04c5: ADD word ptr [0x60c4],AX 
1b34:04c9: CMP word ptr [0x60c4],0x64 
1b34:04ce: JGE 0x1000:b816 
1b34:04d0: MOV word ptr [0x60c4],0x64 
1b34:04d6: MOV AX,word ptr [BP + -0x4] 
1b34:04d9: CMP AX,word ptr [0x5eee] 
1b34:04dd: JLE 0x1000:b822 
1b34:04df: MOV [0x5eee],AX 
1b34:04e2: PUSH word ptr [BP + 0x8] 
1b34:04e5: PUSH word ptr [BP + 0x6] 
1b34:04e8: PUSH CS 
1b34:04e9: CALL 0x1000:b6eb 
1b34:04ec: ADD SP,0x4 
1b34:04ef: MOV word ptr [BP + 0x8],DX 
1b34:04f2: MOV word ptr [BP + 0x6],AX 
1b34:04f5: CMP word ptr [BP + -0x4],0x0 
1b34:04f9: JZ 0x1000:b83f 
1b34:04fb: INC word ptr [0x5ef0] 
1b34:04ff: INC word ptr [BP + -0x2] 
1b34:0502: CMP word ptr [BP + -0x2],0x3 
1b34:0506: JNZ 0x1000:b859 
1b34:0508: LES BX,[BP + 0x6] 
1b34:050b: CMP byte ptr ES:[BX],0x2a 
1b34:050f: JZ 0x1000:b859 
1b34:0511: MOV word ptr [0x3d52],0x1 
1b34:0517: JMP 0x1000:b865 
1b34:0519: LES BX,[BP + 0x6] 
1b34:051c: CMP byte ptr ES:[BX],0x2a 
1b34:0520: JZ 0x1000:b865 
1b34:0522: JMP 0x1000:b7ee 
1b34:0525: LES BX,[BP + 0x6] 
1b34:0528: MOV word ptr [0x5e56],ES 
1b34:052c: MOV word ptr [0x5e54],BX 
1b34:0530: SAR word ptr [0x5eee],0x1 
1b34:0534: MOV AX,[0x5ef0] 
1b34:0537: MUL word ptr [0x45fe] 
1b34:053b: MOV [0x5ef0],AX 
1b34:053e: CMP word ptr [0x2e18],0x0 
1b34:0543: JNZ 0x1000:b889 
1b34:0545: SAR word ptr [0x60c4],0x1 
1b34:0549: CMP word ptr [0x2e18],0x2 
1b34:054e: JNZ 0x1000:b899 
1b34:0550: MOV AX,[0x60c4] 
1b34:0553: SAR AX,0x1 
1b34:0555: ADD word ptr [0x60c4],AX 
1b34:0559: MOV AX,[0x60c4] 
1b34:055c: MOV [0x60e8],AX 
1b34:055f: MOV SP,BP 
1b34:0561: POP BP 
1b34:0562: RETF 
