1d54:02f1: PUSH BP 
1d54:02f2: MOV BP,SP 
1d54:02f4: SUB SP,0xe 
1d54:02f7: MOV word ptr [BP + -0xc],DS 
1d54:02fa: MOV word ptr [BP + -0xe],0x5ef2 
1d54:02ff: MOV AX,0x37 
1d54:0302: PUSH AX 
1d54:0303: CALLF 0x2000:5162 
1d54:0308: INC SP 
1d54:0309: INC SP 
1d54:030a: MOV word ptr [BP + -0xa],0x0 
1d54:030f: JMP 0x1000:d91e 
1d54:0312: LES BX,[BP + -0xe] 
1d54:0315: MOV AX,word ptr ES:[BX] 
1d54:0318: MOV word ptr [BP + -0x8],AX 
1d54:031b: MOV AX,word ptr ES:[BX + 0x2] 
1d54:031f: MOV word ptr [BP + -0x6],AX 
1d54:0322: MOV AX,word ptr ES:[BX + 0x6] 
1d54:0326: ADD word ptr ES:[BX],AX 
1d54:0329: MOV AX,word ptr ES:[BX + 0x4] 
1d54:032d: ADD word ptr ES:[BX + 0x2],AX 
1d54:0331: INC word ptr ES:[BX + 0x4] 
1d54:0335: MOV AX,0xa 
1d54:0338: PUSH AX 
1d54:0339: CALLF 0x1000:7052 
1d54:033e: INC SP 
1d54:033f: INC SP 
1d54:0340: ADD AX,0x8c 
1d54:0343: LES BX,[BP + -0xe] 
1d54:0346: CMP AX,word ptr ES:[BX + 0x2] 
1d54:034a: JGE 0x1000:d8d8 
1d54:034c: LES BX,[0x59f0] 
1d54:0350: MOV word ptr [BP + -0x2],ES 
1d54:0353: MOV word ptr [BP + -0x4],BX 
1d54:0356: LES BX,[0x5e82] 
1d54:035a: MOV word ptr [0x59f2],ES 
1d54:035e: MOV word ptr [0x59f0],BX 
1d54:0362: LES BX,[BP + -0xe] 
1d54:0365: PUSH word ptr ES:[BX + 0x2] 
1d54:0369: PUSH word ptr ES:[BX] 
1d54:036c: CALLF 0x2000:50ad 
1d54:0371: ADD SP,0x4 
1d54:0374: LES BX,[BP + -0x4] 
1d54:0377: MOV word ptr [0x59f2],ES 
1d54:037b: MOV word ptr [0x59f0],BX 
1d54:037f: PUSH word ptr [BP + -0xc] 
1d54:0382: PUSH word ptr [BP + -0xe] 
1d54:0385: PUSH CS 
1d54:0386: CALL 0x1000:d783 
1d54:0389: ADD SP,0x4 
1d54:038c: MOV AX,[0x5e62] 
1d54:038f: MOV word ptr [BP + -0x8],AX 
1d54:0392: MOV AX,[0x5e64] 
1d54:0395: MOV word ptr [BP + -0x6],AX 
1d54:0398: MOV AX,0x2 
1d54:039b: PUSH AX 
1d54:039c: CALLF 0x1000:7052 
1d54:03a1: INC SP 
1d54:03a2: INC SP 
1d54:03a3: OR AX,AX 
1d54:03a5: JNZ 0x1000:d905 
1d54:03a7: MOV AX,0x37 
1d54:03aa: PUSH AX 
1d54:03ab: PUSH word ptr [BP + -0x6] 
1d54:03ae: PUSH word ptr [BP + -0x8] 
1d54:03b1: LES BX,[BP + -0xe] 
1d54:03b4: PUSH word ptr ES:[BX + 0x2] 
1d54:03b8: PUSH word ptr ES:[BX] 
1d54:03bb: CALLF 0x2000:4d5a 
1d54:03c0: ADD SP,0xa 
1d54:03c3: JMP 0x1000:d917 
1d54:03c5: LES BX,[BP + -0xe] 
1d54:03c8: PUSH word ptr ES:[BX + 0x2] 
1d54:03cc: PUSH word ptr ES:[BX] 
1d54:03cf: CALLF 0x2000:50ad 
1d54:03d4: ADD SP,0x4 
1d54:03d7: ADD word ptr [BP + -0xe],0x8 
1d54:03db: INC word ptr [BP + -0xa] 
1d54:03de: MOV AX,word ptr [BP + -0xa] 
1d54:03e1: CMP AX,word ptr [0x5e68] 
1d54:03e5: JGE 0x1000:d92a 
1d54:03e7: JMP 0x1000:d852 
1d54:03ea: MOV SP,BP 
1d54:03ec: POP BP 
1d54:03ed: RETF 
