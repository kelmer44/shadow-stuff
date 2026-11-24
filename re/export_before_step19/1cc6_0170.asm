1cc6:0170: PUSH BP 
1cc6:0171: MOV BP,SP 
1cc6:0173: SUB SP,0x4 
1cc6:0176: LES BX,[BP + 0x6] 
1cc6:0179: MOV AX,word ptr ES:[BX] 
1cc6:017c: MOV word ptr [BP + -0x4],AX 
1cc6:017f: LES BX,[BP + 0xa] 
1cc6:0182: MOV AX,word ptr ES:[BX] 
1cc6:0185: MOV word ptr [BP + -0x2],AX 
1cc6:0188: MOV AX,word ptr [BP + -0x4] 
1cc6:018b: SUB AX,word ptr [BP + 0xe] 
1cc6:018e: JGE 0x1000:cdf7 
1cc6:0190: MOV AX,word ptr [BP + 0xe] 
1cc6:0193: INC AX 
1cc6:0194: MOV word ptr [BP + -0x4],AX 
1cc6:0197: MOV AX,word ptr [BP + -0x4] 
1cc6:019a: ADD AX,word ptr [BP + 0xe] 
1cc6:019d: CMP AX,0x13f 
1cc6:01a0: JLE 0x1000:ce0c 
1cc6:01a2: MOV AX,0x13f 
1cc6:01a5: SUB AX,word ptr [BP + 0xe] 
1cc6:01a8: DEC AX 
1cc6:01a9: MOV word ptr [BP + -0x4],AX 
1cc6:01ac: MOV AX,word ptr [BP + -0x2] 
1cc6:01af: SUB AX,word ptr [BP + 0x10] 
1cc6:01b2: MOV BX,word ptr [BP + -0x4] 
1cc6:01b5: SUB BX,word ptr [BP + 0xe] 
1cc6:01b8: MOV DL,byte ptr [BX + 0x339e] 
1cc6:01bc: MOV DH,0x0 
1cc6:01be: CMP AX,DX 
1cc6:01c0: JG 0x1000:ce36 
1cc6:01c2: MOV BX,word ptr [BP + -0x4] 
1cc6:01c5: SUB BX,word ptr [BP + 0xe] 
1cc6:01c8: MOV AL,byte ptr [BX + 0x339e] 
1cc6:01cc: MOV AH,0x0 
1cc6:01ce: ADD AX,word ptr [BP + 0x10] 
1cc6:01d1: INC AX 
1cc6:01d2: INC AX 
1cc6:01d3: MOV word ptr [BP + -0x2],AX 
1cc6:01d6: MOV AX,word ptr [BP + -0x2] 
1cc6:01d9: SUB AX,word ptr [BP + 0x10] 
1cc6:01dc: MOV BX,word ptr [BP + -0x4] 
1cc6:01df: ADD BX,word ptr [BP + 0xe] 
1cc6:01e2: MOV DL,byte ptr [BX + 0x339e] 
1cc6:01e6: MOV DH,0x0 
1cc6:01e8: CMP AX,DX 
1cc6:01ea: JG 0x1000:ce60 
1cc6:01ec: MOV BX,word ptr [BP + -0x4] 
1cc6:01ef: ADD BX,word ptr [BP + 0xe] 
1cc6:01f2: MOV AL,byte ptr [BX + 0x339e] 
1cc6:01f6: MOV AH,0x0 
1cc6:01f8: ADD AX,word ptr [BP + 0x10] 
1cc6:01fb: INC AX 
1cc6:01fc: INC AX 
1cc6:01fd: MOV word ptr [BP + -0x2],AX 
1cc6:0200: CMP word ptr [BP + -0x2],0xc7 
1cc6:0205: JLE 0x1000:ce6c 
1cc6:0207: MOV word ptr [BP + -0x2],0xc7 
1cc6:020c: MOV AX,word ptr [BP + -0x4] 
1cc6:020f: LES BX,[BP + 0x6] 
1cc6:0212: MOV word ptr ES:[BX],AX 
1cc6:0215: MOV AX,word ptr [BP + -0x2] 
1cc6:0218: LES BX,[BP + 0xa] 
1cc6:021b: MOV word ptr ES:[BX],AX 
1cc6:021e: MOV SP,BP 
1cc6:0220: POP BP 
1cc6:0221: RETF 
