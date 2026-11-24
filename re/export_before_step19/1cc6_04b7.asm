1cc6:04b7: PUSH BP 
1cc6:04b8: MOV BP,SP 
1cc6:04ba: SUB SP,0x10 
1cc6:04bd: MOV AL,[0x3542] 
1cc6:04c0: MOV AH,0x0 
1cc6:04c2: MOV word ptr [BP + -0x10],AX 
1cc6:04c5: MOV word ptr [BP + -0x2],DS 
1cc6:04c8: MOV word ptr [BP + -0x4],0x3544 
1cc6:04cd: MOV word ptr [BP + -0xe],0x0 
1cc6:04d2: JMP 0x1000:d1c1 
1cc6:04d5: MOV word ptr [BP + -0x6],DS 
1cc6:04d8: MOV word ptr [BP + -0x8],0x5e42 
1cc6:04dd: LES BX,[BP + -0x4] 
1cc6:04e0: MOV AL,byte ptr ES:[BX] 
1cc6:04e3: MOV AH,0x0 
1cc6:04e5: SHL AX,0x1 
1cc6:04e7: MOV word ptr [BP + -0xc],AX 
1cc6:04ea: LES BX,[BP + -0x8] 
1cc6:04ed: MOV word ptr ES:[BX],AX 
1cc6:04f0: INC word ptr [BP + -0x4] 
1cc6:04f3: ADD word ptr [BP + -0x8],0x2 
1cc6:04f7: LES BX,[BP + -0x4] 
1cc6:04fa: MOV AL,byte ptr ES:[BX] 
1cc6:04fd: MOV AH,0x0 
1cc6:04ff: LES BX,[BP + -0x8] 
1cc6:0502: MOV word ptr ES:[BX],AX 
1cc6:0505: INC word ptr [BP + -0x4] 
1cc6:0508: ADD word ptr [BP + -0x8],0x2 
1cc6:050c: LES BX,[BP + -0x4] 
1cc6:050f: MOV AL,byte ptr ES:[BX] 
1cc6:0512: MOV AH,0x0 
1cc6:0514: SHL AX,0x1 
1cc6:0516: MOV word ptr [BP + -0xa],AX 
1cc6:0519: LES BX,[BP + -0x8] 
1cc6:051c: MOV word ptr ES:[BX],AX 
1cc6:051f: INC word ptr [BP + -0x4] 
1cc6:0522: ADD word ptr [BP + -0x8],0x2 
1cc6:0526: LES BX,[BP + -0x4] 
1cc6:0529: MOV AL,byte ptr ES:[BX] 
1cc6:052c: MOV AH,0x0 
1cc6:052e: LES BX,[BP + -0x8] 
1cc6:0531: MOV word ptr ES:[BX],AX 
1cc6:0534: INC word ptr [BP + -0x4] 
1cc6:0537: MOV AX,word ptr [BP + -0xc] 
1cc6:053a: CMP AX,word ptr [BP + -0xa] 
1cc6:053d: JZ 0x1000:d1be 
1cc6:053f: PUSH DS 
1cc6:0540: MOV AX,0x5e42 
1cc6:0543: PUSH AX 
1cc6:0544: PUSH word ptr [BP + 0x8] 
1cc6:0547: PUSH word ptr [BP + 0x6] 
1cc6:054a: CALLF 0x2000:34ae 
1cc6:054f: ADD SP,0x8 
1cc6:0552: OR AL,AL 
1cc6:0554: JZ 0x1000:d1be 
1cc6:0556: MOV AX,0x300 
1cc6:0559: OR AX,word ptr [BP + -0xe] 
1cc6:055c: JMP 0x1000:d1ce 
1cc6:055e: INC word ptr [BP + -0xe] 
1cc6:0561: MOV AX,word ptr [BP + -0xe] 
1cc6:0564: CMP AX,word ptr [BP + -0x10] 
1cc6:0567: JGE 0x1000:d1cc 
1cc6:0569: JMP 0x1000:d135 
1cc6:056c: XOR AX,AX 
1cc6:056e: MOV SP,BP 
1cc6:0570: POP BP 
1cc6:0571: RETF 
