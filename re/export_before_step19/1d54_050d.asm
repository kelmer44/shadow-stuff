1d54:050d: PUSH BP 
1d54:050e: MOV BP,SP 
1d54:0510: SUB SP,0xc 
1d54:0513: MOV AX,word ptr [BP + 0x6] 
1d54:0516: CMP AX,word ptr [BP + 0xa] 
1d54:0519: JL 0x1000:da5e 
1d54:051b: JMP 0x1000:db22 
1d54:051e: MOV AX,word ptr [BP + 0x8] 
1d54:0521: CMP AX,word ptr [BP + 0xc] 
1d54:0524: JL 0x1000:da69 
1d54:0526: JMP 0x1000:db22 
1d54:0529: MOV AX,word ptr [BP + 0xa] 
1d54:052c: SUB AX,word ptr [BP + 0x6] 
1d54:052f: MOV word ptr [BP + -0x8],AX 
1d54:0532: MOV AX,word ptr [BP + 0xc] 
1d54:0535: SUB AX,word ptr [BP + 0x8] 
1d54:0538: MOV word ptr [BP + -0x6],AX 
1d54:053b: MOV AX,word ptr [BP + -0x8] 
1d54:053e: SAR AX,0x1 
1d54:0540: ADD AX,word ptr [BP + -0x6] 
1d54:0543: MOV word ptr [BP + -0x4],AX 
1d54:0546: MOV AX,0x1 
1d54:0549: PUSH AX 
1d54:054a: CALLF 0x2000:5162 
1d54:054f: INC SP 
1d54:0550: INC SP 
1d54:0551: MOV word ptr [BP + -0x2],0x0 
1d54:0556: JMP 0x1000:db17 
1d54:0559: PUSH word ptr [BP + -0x8] 
1d54:055c: CALLF 0x1000:7052 
1d54:0561: INC SP 
1d54:0562: INC SP 
1d54:0563: ADD AX,word ptr [BP + 0x6] 
1d54:0566: MOV word ptr [BP + -0xc],AX 
1d54:0569: PUSH word ptr [BP + -0x6] 
1d54:056c: CALLF 0x1000:7052 
1d54:0571: INC SP 
1d54:0572: INC SP 
1d54:0573: ADD AX,word ptr [BP + 0x8] 
1d54:0576: MOV word ptr [BP + -0xa],AX 
1d54:0579: PUSH AX 
1d54:057a: PUSH word ptr [BP + -0xc] 
1d54:057d: CALLF 0x2000:50ad 
1d54:0582: ADD SP,0x4 
1d54:0585: MOV AX,0x2 
1d54:0588: PUSH AX 
1d54:0589: CALLF 0x1000:7052 
1d54:058e: INC SP 
1d54:058f: INC SP 
1d54:0590: OR AX,AX 
1d54:0592: JZ 0x1000:db14 
1d54:0594: MOV AX,word ptr [BP + -0xa] 
1d54:0597: DEC AX 
1d54:0598: PUSH AX 
1d54:0599: PUSH word ptr [BP + -0xc] 
1d54:059c: CALLF 0x2000:50ad 
1d54:05a1: ADD SP,0x4 
1d54:05a4: MOV AX,word ptr [BP + -0xa] 
1d54:05a7: INC AX 
1d54:05a8: PUSH AX 
1d54:05a9: PUSH word ptr [BP + -0xc] 
1d54:05ac: CALLF 0x2000:50ad 
1d54:05b1: ADD SP,0x4 
1d54:05b4: PUSH word ptr [BP + -0xa] 
1d54:05b7: MOV AX,word ptr [BP + -0xc] 
1d54:05ba: DEC AX 
1d54:05bb: PUSH AX 
1d54:05bc: CALLF 0x2000:50ad 
1d54:05c1: ADD SP,0x4 
1d54:05c4: PUSH word ptr [BP + -0xa] 
1d54:05c7: MOV AX,word ptr [BP + -0xc] 
1d54:05ca: INC AX 
1d54:05cb: PUSH AX 
1d54:05cc: CALLF 0x2000:50ad 
1d54:05d1: ADD SP,0x4 
1d54:05d4: INC word ptr [BP + -0x2] 
1d54:05d7: MOV AX,word ptr [BP + -0x2] 
1d54:05da: CMP AX,word ptr [BP + -0x4] 
1d54:05dd: JGE 0x1000:db22 
1d54:05df: JMP 0x1000:da99 
1d54:05e2: MOV SP,BP 
1d54:05e4: POP BP 
1d54:05e5: RETF 
