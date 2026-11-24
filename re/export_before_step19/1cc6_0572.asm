1cc6:0572: PUSH BP 
1cc6:0573: MOV BP,SP 
1cc6:0575: SUB SP,0xe 
1cc6:0578: MOV word ptr [BP + -0xc],DS 
1cc6:057b: MOV word ptr [BP + -0xe],0x32fe 
1cc6:0580: MOV word ptr [BP + -0xa],0x0 
1cc6:0585: JMP 0x1000:d23f 
1cc6:0587: LES BX,[BP + -0xe] 
1cc6:058a: CMP byte ptr ES:[BX + 0x2],0x1 
1cc6:058f: JNZ 0x1000:d238 
1cc6:0591: MOV AX,word ptr ES:[BX + 0x4] 
1cc6:0595: ADD AX,0xfff8 
1cc6:0598: MOV word ptr [BP + -0x8],AX 
1cc6:059b: MOV AX,word ptr ES:[BX + 0x6] 
1cc6:059f: ADD AX,0xfff8 
1cc6:05a2: MOV word ptr [BP + -0x6],AX 
1cc6:05a5: MOV AX,word ptr ES:[BX + 0x4] 
1cc6:05a9: ADD AX,0x8 
1cc6:05ac: MOV word ptr [BP + -0x4],AX 
1cc6:05af: MOV AX,word ptr ES:[BX + 0x6] 
1cc6:05b3: ADD AX,0x8 
1cc6:05b6: MOV word ptr [BP + -0x2],AX 
1cc6:05b9: PUSH SS 
1cc6:05ba: LEA AX,[BP + -0x8] 
1cc6:05bd: PUSH AX 
1cc6:05be: PUSH word ptr [BP + 0x8] 
1cc6:05c1: PUSH word ptr [BP + 0x6] 
1cc6:05c4: CALLF 0x2000:34ae 
1cc6:05c9: ADD SP,0x8 
1cc6:05cc: OR AL,AL 
1cc6:05ce: JZ 0x1000:d238 
1cc6:05d0: MOV AX,0x500 
1cc6:05d3: OR AX,word ptr [BP + -0xa] 
1cc6:05d6: JMP 0x1000:d247 
1cc6:05d8: ADD word ptr [BP + -0xe],0x8 
1cc6:05dc: INC word ptr [BP + -0xa] 
1cc6:05df: CMP word ptr [BP + -0xa],0x14 
1cc6:05e3: JC 0x1000:d1e7 
1cc6:05e5: XOR AX,AX 
1cc6:05e7: MOV SP,BP 
1cc6:05e9: POP BP 
1cc6:05ea: RETF 
