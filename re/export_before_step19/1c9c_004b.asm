1c9c:004b: PUSH BP 
1c9c:004c: MOV BP,SP 
1c9c:004e: SUB SP,0x8 
1c9c:0051: MOV AL,[0x2e69] 
1c9c:0054: MOV AH,0x0 
1c9c:0056: MOV DX,word ptr [0x2e54] 
1c9c:005a: SUB DX,AX 
1c9c:005c: ADD DX,-0x8 
1c9c:005f: MOV word ptr [BP + -0x8],DX 
1c9c:0062: MOV AL,[0x2e6a] 
1c9c:0065: MOV AH,0x0 
1c9c:0067: MOV DX,word ptr [0x2e56] 
1c9c:006b: SUB DX,AX 
1c9c:006d: ADD DX,-0x8 
1c9c:0070: MOV word ptr [BP + -0x6],DX 
1c9c:0073: MOV AL,[0x2e69] 
1c9c:0076: MOV AH,0x0 
1c9c:0078: ADD AX,word ptr [0x2e54] 
1c9c:007c: ADD AX,0x8 
1c9c:007f: MOV word ptr [BP + -0x4],AX 
1c9c:0082: MOV AX,[0x2e56] 
1c9c:0085: ADD AX,0x8 
1c9c:0088: MOV word ptr [BP + -0x2],AX 
1c9c:008b: CMP word ptr [0x2e5c],0x1 
1c9c:0090: JNZ 0x1000:ca65 
1c9c:0092: MOV AX,word ptr [BP + 0xc] 
1c9c:0095: SUB word ptr [BP + -0x6],AX 
1c9c:0098: SUB word ptr [BP + -0x2],0x14 
1c9c:009c: MOV AX,word ptr [BP + 0xa] 
1c9c:009f: SUB word ptr [BP + -0x8],AX 
1c9c:00a2: ADD word ptr [BP + -0x4],AX 
1c9c:00a5: CMP word ptr [0x2e5c],0x2 
1c9c:00aa: JNZ 0x1000:ca7a 
1c9c:00ac: MOV AX,word ptr [BP + 0xc] 
1c9c:00af: ADD word ptr [BP + -0x4],AX 
1c9c:00b2: ADD word ptr [BP + -0x8],0x19 
1c9c:00b6: SUB word ptr [BP + -0x6],0x20 
1c9c:00ba: CMP word ptr [0x2e5c],0x3 
1c9c:00bf: JNZ 0x1000:ca8b 
1c9c:00c1: MOV AX,word ptr [BP + 0xc] 
1c9c:00c4: ADD word ptr [BP + -0x2],AX 
1c9c:00c7: ADD word ptr [BP + -0x6],0x14 
1c9c:00cb: CMP word ptr [0x2e5c],0x4 
1c9c:00d0: JNZ 0x1000:caa0 
1c9c:00d2: MOV AX,word ptr [BP + 0xc] 
1c9c:00d5: SUB word ptr [BP + -0x8],AX 
1c9c:00d8: SUB word ptr [BP + -0x4],0x19 
1c9c:00dc: SUB word ptr [BP + -0x6],0x20 
1c9c:00e0: CMP word ptr [BP + -0x8],0x0 
1c9c:00e4: JGE 0x1000:caab 
1c9c:00e6: MOV word ptr [BP + -0x8],0x0 
1c9c:00eb: CMP word ptr [BP + -0x4],0x13f 
1c9c:00f0: JLE 0x1000:cab7 
1c9c:00f2: MOV word ptr [BP + -0x4],0x13f 
1c9c:00f7: CMP word ptr [BP + -0x6],0x0 
1c9c:00fb: JGE 0x1000:cac2 
1c9c:00fd: MOV word ptr [BP + -0x6],0x0 
1c9c:0102: CMP word ptr [BP + -0x2],0xc7 
1c9c:0107: JLE 0x1000:cace 
1c9c:0109: MOV word ptr [BP + -0x2],0xc7 
1c9c:010e: MOV AX,word ptr [BP + -0x8] 
1c9c:0111: LES BX,[BP + 0x6] 
1c9c:0114: MOV word ptr ES:[BX],AX 
1c9c:0117: MOV AX,word ptr [BP + -0x6] 
1c9c:011a: MOV word ptr ES:[BX + 0x2],AX 
1c9c:011e: MOV AX,word ptr [BP + -0x4] 
1c9c:0121: MOV word ptr ES:[BX + 0x4],AX 
1c9c:0125: MOV AX,word ptr [BP + -0x2] 
1c9c:0128: MOV word ptr ES:[BX + 0x6],AX 
1c9c:012c: MOV SP,BP 
1c9c:012e: POP BP 
1c9c:012f: RETF 
