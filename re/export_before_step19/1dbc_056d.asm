1dbc:056d: PUSH BP 
1dbc:056e: MOV BP,SP 
1dbc:0570: SUB SP,0xc 
1dbc:0573: MOV word ptr [BP + -0xa],DS 
1dbc:0576: MOV word ptr [BP + -0xc],0x3110 
1dbc:057b: MOV word ptr [BP + -0x4],0x0 
1dbc:0580: JMP 0x1000:e19b 
1dbc:0582: MOV AX,word ptr [BP + -0x4] 
1dbc:0585: SHL AX,0x1 
1dbc:0587: LES BX,[0x4216] 
1dbc:058b: ADD BX,AX 
1dbc:058d: MOV AX,word ptr ES:[BX] 
1dbc:0590: MOV word ptr [BP + -0x2],AX 
1dbc:0593: MOV BX,word ptr [0x4216] 
1dbc:0597: ADD BX,AX 
1dbc:0599: MOV word ptr [BP + -0x6],ES 
1dbc:059c: MOV word ptr [BP + -0x8],BX 
1dbc:059f: LES BX,[BP + -0xc] 
1dbc:05a2: MOV AX,word ptr ES:[BX + 0x4] 
1dbc:05a6: XOR DX,DX 
1dbc:05a8: SUB AX,word ptr ES:[BX] 
1dbc:05ab: SBB DX,0x0 
1dbc:05ae: MOV CX,word ptr [BP + -0x6] 
1dbc:05b1: MOV BX,word ptr [BP + -0x8] 
1dbc:05b4: ADD BX,AX 
1dbc:05b6: PUSH CX 
1dbc:05b7: PUSH BX 
1dbc:05b8: MOV BX,word ptr [BP + -0xc] 
1dbc:05bb: POP AX 
1dbc:05bc: POP DX 
1dbc:05bd: MOV word ptr ES:[BX + 0x6],DX 
1dbc:05c1: MOV word ptr ES:[BX + 0x4],AX 
1dbc:05c5: MOV DX,CX 
1dbc:05c7: MOV AX,word ptr [BP + -0x8] 
1dbc:05ca: MOV BX,word ptr [BP + -0xc] 
1dbc:05cd: MOV word ptr ES:[BX + 0x2],DX 
1dbc:05d1: MOV word ptr ES:[BX],AX 
1dbc:05d4: ADD word ptr [BP + -0xc],0x16 
1dbc:05d8: INC word ptr [BP + -0x4] 
1dbc:05db: MOV AX,word ptr [BP + -0x4] 
1dbc:05de: CMP AX,word ptr [0x2e02] 
1dbc:05e2: JC 0x1000:e142 
1dbc:05e4: MOV SP,BP 
1dbc:05e6: POP BP 
1dbc:05e7: RETF 
