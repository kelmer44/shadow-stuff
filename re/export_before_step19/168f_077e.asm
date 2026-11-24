168f:077e: PUSH BP 
168f:077f: MOV BP,SP 
168f:0781: SUB SP,0x1a 
168f:0784: PUSH word ptr [0x4214] 
168f:0788: PUSH word ptr [0x4212] 
168f:078c: XOR AX,AX 
168f:078e: PUSH AX 
168f:078f: PUSH AX 
168f:0790: PUSH CS 
168f:0791: CALL 0x1000:6e4d 
168f:0794: ADD SP,0x8 
168f:0797: MOV word ptr [BP + -0x18],DX 
168f:079a: MOV word ptr [BP + -0x1a],AX 
168f:079d: LES BX,[BP + -0x1a] 
168f:07a0: MOV AL,byte ptr ES:[BX + 0x1] 
168f:07a4: MOV AH,0x0 
168f:07a6: MOV word ptr [BP + -0x2],AX 
168f:07a9: MOV byte ptr [BP + -0x12],AL 
168f:07ac: MOV word ptr [BP + -0x14],DS 
168f:07af: MOV word ptr [BP + -0x16],0x3544 
168f:07b4: ADD word ptr [BP + -0x1a],0x2 
168f:07b8: MOV byte ptr [BP + -0x11],0x0 
168f:07bc: JMP 0x1000:71a1 
168f:07bf: LES BX,[BP + -0x1a] 
168f:07c2: MOV AL,byte ptr ES:[BX] 
168f:07c5: MOV byte ptr [BP + -0xb],AL 
168f:07c8: ADD word ptr [BP + -0x1a],0x2 
168f:07cc: MOV BX,word ptr [BP + -0x1a] 
168f:07cf: MOV AX,word ptr ES:[BX] 
168f:07d2: MOV word ptr [BP + -0x6],AX 
168f:07d5: ADD word ptr [BP + -0x1a],0x2 
168f:07d9: MOV BX,word ptr [BP + -0x1a] 
168f:07dc: MOV AX,word ptr ES:[BX] 
168f:07df: MOV BX,0x2 
168f:07e2: CWD 
168f:07e3: IDIV BX 
168f:07e5: MOV word ptr [BP + -0xa],AX 
168f:07e8: ADD word ptr [BP + -0x1a],BX 
168f:07eb: MOV BX,word ptr [BP + -0x1a] 
168f:07ee: MOV AX,word ptr ES:[BX] 
168f:07f1: MOV word ptr [BP + -0x8],AX 
168f:07f4: PUSH word ptr [0x4214] 
168f:07f8: PUSH word ptr [0x4212] 
168f:07fc: MOV AX,word ptr [BP + -0x6] 
168f:07ff: AND AX,0x7fff 
168f:0802: PUSH AX 
168f:0803: MOV AL,byte ptr [BP + -0xb] 
168f:0806: MOV AH,0x0 
168f:0808: PUSH AX 
168f:0809: PUSH CS 
168f:080a: CALL 0x1000:6e4d 
168f:080d: ADD SP,0x8 
168f:0810: MOV CX,0xffff 
168f:0813: MOV BX,0xfffe 
168f:0816: CALLF 0x1000:0395 
168f:081b: MOV word ptr [BP + -0xe],DX 
168f:081e: MOV word ptr [BP + -0x10],AX 
168f:0821: LES BX,[BP + -0x10] 
168f:0824: MOV AL,byte ptr ES:[BX] 
168f:0827: MOV AH,0x0 
168f:0829: MOV BX,0x2 
168f:082c: CWD 
168f:082d: IDIV BX 
168f:082f: MOV word ptr [BP + -0x4],AX 
168f:0832: XOR CX,CX 
168f:0834: MOV BX,0x1 
168f:0837: MOV DX,SS 
168f:0839: LEA AX,[BP + -0x10] 
168f:083c: CALLF 0x1000:0312 
168f:0841: CMP word ptr [BP + -0x4],0x0 
168f:0845: JZ 0x1000:7197 
168f:0847: CMP byte ptr [BP + -0xb],0x0 
168f:084b: JNZ 0x1000:714e 
168f:084d: MOV AL,byte ptr [BP + -0xa] 
168f:0850: SUB AL,byte ptr [BP + -0x4] 
168f:0853: LES BX,[BP + -0x16] 
168f:0856: MOV byte ptr ES:[BX],AL 
168f:0859: INC word ptr [BP + -0x16] 
168f:085c: JMP 0x1000:715a 
168f:085e: MOV AL,byte ptr [BP + -0xa] 
168f:0861: LES BX,[BP + -0x16] 
168f:0864: MOV byte ptr ES:[BX],AL 
168f:0867: INC word ptr [BP + -0x16] 
168f:086a: LES BX,[BP + -0x10] 
168f:086d: MOV AL,byte ptr ES:[BX] 
168f:0870: MOV CL,0x4 
168f:0872: SHR AL,CL 
168f:0874: AND AL,0x3 
168f:0876: INC AL 
168f:0878: SHL AL,0x1 
168f:087a: SHL AL,0x1 
168f:087c: MOV DL,byte ptr [BP + -0x8] 
168f:087f: SUB DL,AL 
168f:0881: LES BX,[BP + -0x16] 
168f:0884: MOV byte ptr ES:[BX],DL 
168f:0887: INC word ptr [BP + -0x16] 
168f:088a: MOV AL,byte ptr [BP + -0xa] 
168f:088d: ADD AL,byte ptr [BP + -0x4] 
168f:0890: MOV BX,word ptr [BP + -0x16] 
168f:0893: MOV byte ptr ES:[BX],AL 
168f:0896: INC word ptr [BP + -0x16] 
168f:0899: MOV AL,byte ptr [BP + -0x8] 
168f:089c: MOV BX,word ptr [BP + -0x16] 
168f:089f: MOV byte ptr ES:[BX],AL 
168f:08a2: INC word ptr [BP + -0x16] 
168f:08a5: JMP 0x1000:719a 
168f:08a7: DEC word ptr [BP + -0x2] 
168f:08aa: ADD word ptr [BP + -0x1a],0x2 
168f:08ae: INC byte ptr [BP + -0x11] 
168f:08b1: MOV AL,byte ptr [BP + -0x11] 
168f:08b4: CMP AL,byte ptr [BP + -0x12] 
168f:08b7: JNC 0x1000:71ac 
168f:08b9: JMP 0x1000:70af 
168f:08bc: MOV AL,byte ptr [BP + -0x2] 
168f:08bf: MOV [0x3542],AL 
168f:08c2: MOV SP,BP 
168f:08c4: POP BP 
168f:08c5: RETF 
