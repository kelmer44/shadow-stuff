168f:10dc: PUSH BP 
168f:10dd: MOV BP,SP 
168f:10df: SUB SP,0x6 
168f:10e2: MOV AX,word ptr [BP + 0xa] 
168f:10e5: SUB AX,word ptr [BP + 0x6] 
168f:10e8: MOV word ptr [BP + -0x6],AX 
168f:10eb: MOV AX,word ptr [BP + 0xc] 
168f:10ee: SUB AX,word ptr [BP + 0x8] 
168f:10f1: MOV word ptr [BP + -0x4],AX 
168f:10f4: PUSH word ptr [BP + -0x6] 
168f:10f7: PUSH CS 
168f:10f8: CALL 0x1000:7843 
168f:10fb: INC SP 
168f:10fc: INC SP 
168f:10fd: SAR AX,0x1 
168f:10ff: PUSH AX 
168f:1100: PUSH word ptr [BP + -0x4] 
168f:1103: PUSH CS 
168f:1104: CALL 0x1000:7843 
168f:1107: INC SP 
168f:1108: INC SP 
168f:1109: POP DX 
168f:110a: CMP DX,AX 
168f:110c: JLE 0x1000:7a12 
168f:110e: CMP word ptr [BP + -0x6],0x0 
168f:1112: JLE 0x1000:7a0b 
168f:1114: MOV word ptr [BP + -0x2],0x2 
168f:1119: JMP 0x1000:7a24 
168f:111b: MOV word ptr [BP + -0x2],0x4 
168f:1120: JMP 0x1000:7a24 
168f:1122: CMP word ptr [BP + -0x4],0x0 
168f:1126: JLE 0x1000:7a1f 
168f:1128: MOV word ptr [BP + -0x2],0x3 
168f:112d: JMP 0x1000:7a24 
168f:112f: MOV word ptr [BP + -0x2],0x1 
168f:1134: MOV AX,word ptr [BP + -0x2] 
168f:1137: MOV SP,BP 
168f:1139: POP BP 
168f:113a: RETF 
