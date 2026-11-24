1b34:078e: PUSH BP 
1b34:078f: MOV BP,SP 
1b34:0791: SUB SP,0x10 
1b34:0794: CMP byte ptr [0x568],0x1 
1b34:0799: JZ 0x1000:bae5 
1b34:079b: CMP byte ptr [0x568],0x0 
1b34:07a0: JZ 0x1000:bae5 
1b34:07a2: JMP 0x1000:bc96 
1b34:07a5: MOV AX,[0x5e58] 
1b34:07a8: MOV word ptr [BP + -0xc],AX 
1b34:07ab: MOV AX,[0x5e5a] 
1b34:07ae: MOV word ptr [BP + -0xa],AX 
1b34:07b1: MOV AL,[0x2e70] 
1b34:07b4: MOV AH,0x0 
1b34:07b6: MOV word ptr [BP + -0x4],AX 
1b34:07b9: CMP AX,0x19 
1b34:07bc: JNZ 0x1000:bb05 
1b34:07be: MOV word ptr [BP + -0x2],0x16 
1b34:07c3: JMP 0x1000:bb0b 
1b34:07c5: MOV AX,word ptr [BP + -0x4] 
1b34:07c8: MOV word ptr [BP + -0x2],AX 
1b34:07cb: MOV word ptr [BP + -0xe],DS 
1b34:07ce: MOV word ptr [BP + -0x10],0x5e9a 
1b34:07d3: MOV word ptr [BP + -0x8],0x0 
1b34:07d8: JMP 0x1000:bc8a 
1b34:07db: MOV AX,word ptr [BP + -0x2] 
1b34:07de: MOV word ptr [BP + -0x6],AX 
1b34:07e1: MOV AX,word ptr [BP + -0x8] 
1b34:07e4: CMP AX,word ptr [0x3d56] 
1b34:07e8: JNZ 0x1000:bb7a 
1b34:07ea: CMP word ptr [BP + -0x4],0x19 
1b34:07ee: JNZ 0x1000:bb65 
1b34:07f0: MOV AX,[0x3d4c] 
1b34:07f3: MOV word ptr [BP + -0x6],AX 
1b34:07f6: MOV AX,[0x3d4e] 
1b34:07f9: ADD word ptr [0x3d4c],AX 
1b34:07fd: CMP word ptr [0x3d4c],0x19 
1b34:0802: JLE 0x1000:bb50 
1b34:0804: MOV word ptr [0x3d4c],0x19 
1b34:080a: MOV word ptr [0x3d4e],0xffff 
1b34:0810: CMP word ptr [0x3d4c],0x16 
1b34:0815: JGE 0x1000:bb7a 
1b34:0817: MOV word ptr [0x3d4c],0x16 
1b34:081d: MOV word ptr [0x3d4e],0x1 
1b34:0823: JMP 0x1000:bb7a 
1b34:0825: TEST word ptr [0x3d48],0x1 
1b34:082b: JZ 0x1000:bb75 
1b34:082d: MOV AX,word ptr [BP + -0x4] 
1b34:0830: MOV word ptr [BP + -0x6],AX 
1b34:0833: JMP 0x1000:bb7a 
1b34:0835: MOV word ptr [BP + -0x6],0x9f 
1b34:083a: LES BX,[BP + -0x10] 
1b34:083d: PUSH word ptr ES:[BX + 0x4] 
1b34:0841: PUSH word ptr ES:[BX + 0x2] 
1b34:0845: PUSH CS 
1b34:0846: CALL 0x1000:b7c3 
1b34:0849: ADD SP,0x4 
1b34:084c: MOV AX,word ptr [BP + -0xa] 
1b34:084f: ADD AX,word ptr [0x5ef0] 
1b34:0853: PUSH AX 
1b34:0854: MOV AX,word ptr [BP + -0xc] 
1b34:0857: ADD AX,word ptr [0x5eee] 
1b34:085b: ADD AX,word ptr [0x5eee] 
1b34:085f: ADD AX,word ptr [0x4600] 
1b34:0863: PUSH AX 
1b34:0864: MOV AX,word ptr [BP + -0xa] 
1b34:0867: SUB AX,word ptr [0x4600] 
1b34:086b: PUSH AX 
1b34:086c: MOV AX,word ptr [BP + -0xc] 
1b34:086f: SUB AX,word ptr [0x4600] 
1b34:0873: PUSH AX 
1b34:0874: PUSH CS 
1b34:0875: CALL 0x1000:b8a3 
1b34:0878: ADD SP,0x8 
1b34:087b: MOV AX,0x1 
1b34:087e: PUSH AX 
1b34:087f: PUSH word ptr [BP + -0x6] 
1b34:0882: PUSH word ptr [BP + -0xa] 
1b34:0885: PUSH word ptr [BP + -0xc] 
1b34:0888: LES BX,[BP + -0x10] 
1b34:088b: PUSH word ptr ES:[BX + 0x4] 
1b34:088f: PUSH word ptr ES:[BX + 0x2] 
1b34:0893: PUSH CS 
1b34:0894: CALL 0x1000:b702 
1b34:0897: ADD SP,0xc 
1b34:089a: MOV word ptr [BP + -0xa],AX 
1b34:089d: MOV AX,word ptr [BP + -0xc] 
1b34:08a0: SUB AX,word ptr [0x4600] 
1b34:08a4: PUSH AX 
1b34:08a5: MOV AX,word ptr [BP + -0x8] 
1b34:08a8: MOV DX,0xa 
1b34:08ab: MUL DX 
1b34:08ad: MOV BX,AX 
1b34:08af: ADD BX,0x4368 
1b34:08b3: MOV AX,DS 
1b34:08b5: MOV ES,AX 
1b34:08b7: POP AX 
1b34:08b8: MOV word ptr ES:[BX],AX 
1b34:08bb: MOV AX,word ptr [BP + -0xa] 
1b34:08be: SUB AX,word ptr [0x5ef0] 
1b34:08c2: SUB AX,word ptr [0x4600] 
1b34:08c6: PUSH AX 
1b34:08c7: MOV AX,word ptr [BP + -0x8] 
1b34:08ca: MOV DX,0xa 
1b34:08cd: MUL DX 
1b34:08cf: MOV BX,AX 
1b34:08d1: ADD BX,0x4368 
1b34:08d5: MOV AX,DS 
1b34:08d7: MOV ES,AX 
1b34:08d9: POP AX 
1b34:08da: MOV word ptr ES:[BX + 0x2],AX 
1b34:08de: MOV AX,word ptr [BP + -0xc] 
1b34:08e1: ADD AX,word ptr [0x5eee] 
1b34:08e5: ADD AX,word ptr [0x5eee] 
1b34:08e9: ADD AX,word ptr [0x4600] 
1b34:08ed: PUSH AX 
1b34:08ee: MOV AX,word ptr [BP + -0x8] 
1b34:08f1: MOV DX,0xa 
1b34:08f4: MUL DX 
1b34:08f6: MOV BX,AX 
1b34:08f8: ADD BX,0x4368 
1b34:08fc: MOV AX,DS 
1b34:08fe: MOV ES,AX 
1b34:0900: POP AX 
1b34:0901: MOV word ptr ES:[BX + 0x4],AX 
1b34:0905: MOV AX,word ptr [BP + -0xa] 
1b34:0908: ADD AX,word ptr [0x4600] 
1b34:090c: DEC AX 
1b34:090d: PUSH AX 
1b34:090e: MOV AX,word ptr [BP + -0x8] 
1b34:0911: MOV DX,0xa 
1b34:0914: MUL DX 
1b34:0916: MOV BX,AX 
1b34:0918: ADD BX,0x4368 
1b34:091c: MOV AX,DS 
1b34:091e: MOV ES,AX 
1b34:0920: POP AX 
1b34:0921: MOV word ptr ES:[BX + 0x6],AX 
1b34:0925: MOV AX,word ptr [BP + -0x8] 
1b34:0928: PUSH AX 
1b34:0929: MOV DX,0xa 
1b34:092c: MUL DX 
1b34:092e: MOV BX,AX 
1b34:0930: ADD BX,0x4368 
1b34:0934: MOV AX,DS 
1b34:0936: MOV ES,AX 
1b34:0938: POP AX 
1b34:0939: MOV word ptr ES:[BX + 0x8],AX 
1b34:093d: MOV AX,[0x45fe] 
1b34:0940: ADD word ptr [BP + -0xa],AX 
1b34:0943: ADD word ptr [BP + -0x10],0xa 
1b34:0947: INC word ptr [BP + -0x8] 
1b34:094a: MOV AX,word ptr [BP + -0x8] 
1b34:094d: CMP AX,word ptr [0x5e66] 
1b34:0951: JGE 0x1000:bc96 
1b34:0953: JMP 0x1000:bb1b 
1b34:0956: CMP byte ptr [0x568],0x2 
1b34:095b: JNZ 0x1000:bca2 
1b34:095d: CALLF 0x1000:f5b9 
1b34:0962: MOV SP,BP 
1b34:0964: POP BP 
1b34:0965: RETF 
