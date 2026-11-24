1dbc:06e0: PUSH BP 
1dbc:06e1: MOV BP,SP 
1dbc:06e3: SUB SP,0x26 
1dbc:06e6: LES BX,[0x59f0] 
1dbc:06ea: MOV word ptr [BP + -0x24],ES 
1dbc:06ed: MOV word ptr [BP + -0x26],BX 
1dbc:06f0: LES BX,[0x59f4] 
1dbc:06f4: MOV word ptr [0x59f2],ES 
1dbc:06f8: MOV word ptr [0x59f0],BX 
1dbc:06fc: MOV AX,0xb4 
1dbc:06ff: PUSH AX 
1dbc:0700: CALLF 0x1000:7052 
1dbc:0705: INC SP 
1dbc:0706: INC SP 
1dbc:0707: ADD AX,0x46 
1dbc:070a: CWD 
1dbc:070b: MOV word ptr [BP + -0x1a],DX 
1dbc:070e: MOV word ptr [BP + -0x1c],AX 
1dbc:0711: MOV AX,0xb4 
1dbc:0714: PUSH AX 
1dbc:0715: CALLF 0x1000:7052 
1dbc:071a: INC SP 
1dbc:071b: INC SP 
1dbc:071c: ADD AX,0x46 
1dbc:071f: CWD 
1dbc:0720: MOV word ptr [BP + -0x16],DX 
1dbc:0723: MOV word ptr [BP + -0x18],AX 
1dbc:0726: MOV word ptr [BP + -0x22],0x0 
1dbc:072b: JMP 0x1000:e49e 
1dbc:072e: MOV word ptr [BP + -0x20],0x0 
1dbc:0733: JMP 0x1000:e491 
1dbc:0736: MOV AX,word ptr [BP + -0x20] 
1dbc:0739: CWD 
1dbc:073a: MOV word ptr [BP + -0x12],DX 
1dbc:073d: MOV word ptr [BP + -0x14],AX 
1dbc:0740: XOR DX,DX 
1dbc:0742: MOV AX,0xc8 
1dbc:0745: PUSH DX 
1dbc:0746: PUSH AX 
1dbc:0747: MOV DX,word ptr [BP + -0x1a] 
1dbc:074a: MOV AX,word ptr [BP + -0x1c] 
1dbc:074d: XOR CX,CX 
1dbc:074f: MOV BX,0xc8 
1dbc:0752: CALLF 0x1000:0411 
1dbc:0757: MOV CX,word ptr [BP + -0x16] 
1dbc:075a: MOV BX,word ptr [BP + -0x18] 
1dbc:075d: SUB BX,word ptr [BP + -0x1c] 
1dbc:0760: SBB CX,word ptr [BP + -0x1a] 
1dbc:0763: PUSH DX 
1dbc:0764: PUSH AX 
1dbc:0765: MOV DX,word ptr [BP + -0x12] 
1dbc:0768: MOV AX,word ptr [BP + -0x14] 
1dbc:076b: CALLF 0x1000:0411 
1dbc:0770: POP BX 
1dbc:0771: POP CX 
1dbc:0772: ADD BX,AX 
1dbc:0774: ADC CX,DX 
1dbc:0776: PUSH CX 
1dbc:0777: PUSH BX 
1dbc:0778: CALLF 0x1000:0451 
1dbc:077d: MOV word ptr [BP + -0xe],DX 
1dbc:0780: MOV word ptr [BP + -0x10],AX 
1dbc:0783: MOV AX,word ptr [BP + -0x20] 
1dbc:0786: ADD AX,0xff9c 
1dbc:0789: PUSH AX 
1dbc:078a: CALLF 0x2000:7681 
1dbc:078f: INC SP 
1dbc:0790: INC SP 
1dbc:0791: MOV BX,0xa 
1dbc:0794: CWD 
1dbc:0795: IDIV BX 
1dbc:0797: MOV word ptr [BP + -0x1e],AX 
1dbc:079a: MUL word ptr [BP + -0x1e] 
1dbc:079d: PUSH AX 
1dbc:079e: MOV AX,word ptr [BP + -0x22] 
1dbc:07a1: MUL word ptr [BP + -0x22] 
1dbc:07a4: MOV DX,AX 
1dbc:07a6: POP AX 
1dbc:07a7: ADD AX,DX 
1dbc:07a9: PUSH AX 
1dbc:07aa: MOV AX,0x14 
1dbc:07ad: PUSH AX 
1dbc:07ae: CALLF 0x1000:7052 
1dbc:07b3: INC SP 
1dbc:07b4: INC SP 
1dbc:07b5: MOV DX,AX 
1dbc:07b7: POP AX 
1dbc:07b8: ADD AX,DX 
1dbc:07ba: CWD 
1dbc:07bb: MOV word ptr [BP + -0xa],DX 
1dbc:07be: MOV word ptr [BP + -0xc],AX 
1dbc:07c1: MOV DX,word ptr [BP + -0xe] 
1dbc:07c4: MOV AX,word ptr [BP + -0x10] 
1dbc:07c7: PUSH DX 
1dbc:07c8: PUSH AX 
1dbc:07c9: XOR DX,DX 
1dbc:07cb: MOV AX,0x2 
1dbc:07ce: PUSH DX 
1dbc:07cf: PUSH AX 
1dbc:07d0: PUSH word ptr [BP + -0xa] 
1dbc:07d3: PUSH word ptr [BP + -0xc] 
1dbc:07d6: CALLF 0x1000:0451 
1dbc:07db: POP BX 
1dbc:07dc: POP CX 
1dbc:07dd: SUB BX,AX 
1dbc:07df: SBB CX,DX 
1dbc:07e1: MOV word ptr [BP + -0x6],CX 
1dbc:07e4: MOV word ptr [BP + -0x8],BX 
1dbc:07e7: OR CX,CX 
1dbc:07e9: JG 0x1000:e3bb 
1dbc:07eb: JL 0x1000:e3b1 
1dbc:07ed: OR BX,BX 
1dbc:07ef: JNC 0x1000:e3bb 
1dbc:07f1: MOV word ptr [BP + -0x6],0x0 
1dbc:07f6: MOV word ptr [BP + -0x8],0x0 
1dbc:07fb: XOR DX,DX 
1dbc:07fd: MOV AX,0x2 
1dbc:0800: PUSH DX 
1dbc:0801: PUSH AX 
1dbc:0802: PUSH word ptr [BP + -0xa] 
1dbc:0805: PUSH word ptr [BP + -0xc] 
1dbc:0808: CALLF 0x1000:0451 
1dbc:080d: ADD AX,word ptr [BP + -0x10] 
1dbc:0810: ADC DX,word ptr [BP + -0xe] 
1dbc:0813: MOV word ptr [BP + -0x2],DX 
1dbc:0816: MOV word ptr [BP + -0x4],AX 
1dbc:0819: OR DX,DX 
1dbc:081b: JL 0x1000:e3ee 
1dbc:081d: JG 0x1000:e3e4 
1dbc:081f: CMP AX,0x140 
1dbc:0822: JBE 0x1000:e3ee 
1dbc:0824: MOV word ptr [BP + -0x2],0x0 
1dbc:0829: MOV word ptr [BP + -0x4],0x140 
1dbc:082e: MOV DX,word ptr [BP + -0x2] 
1dbc:0831: MOV AX,word ptr [BP + -0x4] 
1dbc:0834: SUB AX,word ptr [BP + -0x8] 
1dbc:0837: SBB DX,word ptr [BP + -0x6] 
1dbc:083a: MOV word ptr [BP + -0xa],DX 
1dbc:083d: MOV word ptr [BP + -0xc],AX 
1dbc:0840: OR DX,DX 
1dbc:0842: JGE 0x1000:e407 
1dbc:0844: JMP 0x1000:e48e 
1dbc:0847: JG 0x1000:e410 
1dbc:0849: OR AX,AX 
1dbc:084b: JA 0x1000:e410 
1dbc:084d: JMP 0x1000:e48e 
1dbc:0850: CMP word ptr [BP + 0x8],0x0 
1dbc:0854: JZ 0x1000:e43f 
1dbc:0856: MOV AX,word ptr [BP + -0x20] 
1dbc:0859: CWD 
1dbc:085a: IDIV word ptr [BP + 0x8] 
1dbc:085d: MUL word ptr [BP + 0x8] 
1dbc:0860: MOV DX,word ptr [BP + 0x6] 
1dbc:0863: ADD DX,word ptr [BP + -0x20] 
1dbc:0866: SUB DX,AX 
1dbc:0868: PUSH DX 
1dbc:0869: PUSH word ptr [BP + -0x14] 
1dbc:086c: PUSH word ptr [BP + -0x4] 
1dbc:086f: PUSH word ptr [BP + -0x14] 
1dbc:0872: PUSH word ptr [BP + -0x8] 
1dbc:0875: CALLF 0x2000:4d5a 
1dbc:087a: ADD SP,0xa 
1dbc:087d: JMP 0x1000:e456 
1dbc:087f: PUSH word ptr [BP + 0x6] 
1dbc:0882: PUSH word ptr [BP + -0x14] 
1dbc:0885: PUSH word ptr [BP + -0x4] 
1dbc:0888: PUSH word ptr [BP + -0x14] 
1dbc:088b: PUSH word ptr [BP + -0x8] 
1dbc:088e: CALLF 0x2000:4d5a 
1dbc:0893: ADD SP,0xa 
1dbc:0896: MOV AX,0x87 
1dbc:0899: PUSH AX 
1dbc:089a: PUSH word ptr [BP + -0x14] 
1dbc:089d: MOV AX,word ptr [BP + -0x8] 
1dbc:08a0: DEC AX 
1dbc:08a1: PUSH AX 
1dbc:08a2: PUSH word ptr [BP + -0x14] 
1dbc:08a5: MOV AX,word ptr [BP + -0x8] 
1dbc:08a8: ADD AX,0xfffe 
1dbc:08ab: PUSH AX 
1dbc:08ac: CALLF 0x2000:4d5a 
1dbc:08b1: ADD SP,0xa 
1dbc:08b4: MOV AX,0x87 
1dbc:08b7: PUSH AX 
1dbc:08b8: PUSH word ptr [BP + -0x14] 
1dbc:08bb: PUSH word ptr [BP + -0x4] 
1dbc:08be: PUSH word ptr [BP + -0x14] 
1dbc:08c1: MOV AX,word ptr [BP + -0x4] 
1dbc:08c4: INC AX 
1dbc:08c5: PUSH AX 
1dbc:08c6: CALLF 0x2000:4d5a 
1dbc:08cb: ADD SP,0xa 
1dbc:08ce: INC word ptr [BP + -0x20] 
1dbc:08d1: CMP word ptr [BP + -0x20],0xc8 
1dbc:08d6: JGE 0x1000:e49b 
1dbc:08d8: JMP 0x1000:e2f6 
1dbc:08db: INC word ptr [BP + -0x22] 
1dbc:08de: CMP word ptr [BP + -0x22],0x1e 
1dbc:08e2: JGE 0x1000:e4a7 
1dbc:08e4: JMP 0x1000:e2ee 
1dbc:08e7: LES BX,[BP + -0x26] 
1dbc:08ea: MOV word ptr [0x59f2],ES 
1dbc:08ee: MOV word ptr [0x59f0],BX 
1dbc:08f2: MOV SP,BP 
1dbc:08f4: POP BP 
1dbc:08f5: RETF 
