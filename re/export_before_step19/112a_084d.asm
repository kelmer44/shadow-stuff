112a:084d: PUSH BP 
112a:084e: MOV BP,SP 
112a:0850: SUB SP,0xa 
112a:0853: MOV word ptr [BP + -0xa],0x5f 
112a:0858: MOV word ptr [BP + -0x8],0x40 
112a:085d: MOV word ptr [BP + -0x6],0xc 
112a:0862: CMP word ptr [BP + 0x8],0x0 
112a:0866: JNZ 0x1000:1b22 
112a:0868: PUSH word ptr [0x5db6] 
112a:086c: PUSH word ptr [0x5db4] 
112a:0870: XOR AX,AX 
112a:0872: PUSH AX 
112a:0873: PUSH AX 
112a:0874: MOV AX,0xe 
112a:0877: PUSH AX 
112a:0878: CALLF 0x2000:0c43 
112a:087d: ADD SP,0xa 
112a:0880: JMP 0x1000:1b3a 
112a:0882: PUSH word ptr [0x5db6] 
112a:0886: PUSH word ptr [0x5db4] 
112a:088a: XOR AX,AX 
112a:088c: PUSH AX 
112a:088d: PUSH AX 
112a:088e: MOV AX,0xf 
112a:0891: PUSH AX 
112a:0892: CALLF 0x2000:0c43 
112a:0897: ADD SP,0xa 
112a:089a: MOV word ptr [BP + -0x4],0x0 
112a:089f: JMP 0x1000:1bd8 
112a:08a2: MOV AX,0x78 
112a:08a5: PUSH AX 
112a:08a6: CALLF 0x1000:b664 
112a:08ab: INC SP 
112a:08ac: INC SP 
112a:08ad: PUSH DS 
112a:08ae: MOV AX,word ptr [BP + -0x4] 
112a:08b1: MOV DX,0x1e 
112a:08b4: MUL DX 
112a:08b6: ADD AX,0x5c6 
112a:08b9: PUSH AX 
112a:08ba: CALLF 0x2000:541e 
112a:08bf: ADD SP,0x4 
112a:08c2: MOV DX,0x87 
112a:08c5: SUB DX,AX 
112a:08c7: SHR DX,0x1 
112a:08c9: MOV word ptr [BP + -0x2],DX 
112a:08cc: PUSH DS 
112a:08cd: MOV AX,word ptr [BP + -0x4] 
112a:08d0: MOV DX,0x1e 
112a:08d3: MUL DX 
112a:08d5: ADD AX,0x5c6 
112a:08d8: PUSH AX 
112a:08d9: PUSH word ptr [0x59f2] 
112a:08dd: PUSH word ptr [0x59f0] 
112a:08e1: MOV AX,word ptr [BP + -0x6] 
112a:08e4: MUL word ptr [BP + -0x4] 
112a:08e7: ADD AX,word ptr [BP + -0x8] 
112a:08ea: INC AX 
112a:08eb: PUSH AX 
112a:08ec: MOV AX,word ptr [BP + -0x2] 
112a:08ef: ADD AX,word ptr [BP + -0xa] 
112a:08f2: INC AX 
112a:08f3: PUSH AX 
112a:08f4: CALLF 0x2000:52a4 
112a:08f9: ADD SP,0xc 
112a:08fc: MOV AX,0x77 
112a:08ff: PUSH AX 
112a:0900: CALLF 0x1000:b664 
112a:0905: INC SP 
112a:0906: INC SP 
112a:0907: PUSH DS 
112a:0908: MOV AX,word ptr [BP + -0x4] 
112a:090b: MOV DX,0x1e 
112a:090e: MUL DX 
112a:0910: ADD AX,0x5c6 
112a:0913: PUSH AX 
112a:0914: PUSH word ptr [0x59f2] 
112a:0918: PUSH word ptr [0x59f0] 
112a:091c: MOV AX,word ptr [BP + -0x6] 
112a:091f: MUL word ptr [BP + -0x4] 
112a:0922: ADD AX,word ptr [BP + -0x8] 
112a:0925: PUSH AX 
112a:0926: MOV AX,word ptr [BP + -0x2] 
112a:0929: ADD AX,word ptr [BP + -0xa] 
112a:092c: PUSH AX 
112a:092d: CALLF 0x2000:52a4 
112a:0932: ADD SP,0xc 
112a:0935: INC word ptr [BP + -0x4] 
112a:0938: CMP word ptr [BP + -0x4],0xa 
112a:093c: JGE 0x1000:1be1 
112a:093e: JMP 0x1000:1b42 
112a:0941: MOV AX,0x77 
112a:0944: PUSH AX 
112a:0945: MOV AX,word ptr [BP + -0x6] 
112a:0948: MUL word ptr [BP + 0x6] 
112a:094b: ADD AX,word ptr [BP + -0x8] 
112a:094e: ADD AX,0x9 
112a:0951: PUSH AX 
112a:0952: MOV AX,word ptr [BP + -0xa] 
112a:0955: ADD AX,0x8a 
112a:0958: PUSH AX 
112a:0959: MOV AX,word ptr [BP + -0x6] 
112a:095c: MUL word ptr [BP + 0x6] 
112a:095f: ADD AX,word ptr [BP + -0x8] 
112a:0962: ADD AX,0xfffe 
112a:0965: PUSH AX 
112a:0966: MOV AX,word ptr [BP + -0xa] 
112a:0969: ADD AX,0xfffe 
112a:096c: PUSH AX 
112a:096d: CALLF 0x2000:524e 
112a:0972: ADD SP,0xa 
112a:0975: MOV SP,BP 
112a:0977: POP BP 
112a:0978: RETF 
