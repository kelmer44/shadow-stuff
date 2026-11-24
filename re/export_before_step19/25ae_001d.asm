25ae:001d: PUSH BP 
25ae:001e: MOV BP,SP 
25ae:0020: SUB SP,0x4 
25ae:0023: LES BX,[BP + 0x6] 
25ae:0026: MOV DX,word ptr ES:[BX + 0xe] 
25ae:002a: MOV AX,word ptr ES:[BX + 0xc] 
25ae:002e: MOV word ptr [0x5afa],DX 
25ae:0032: MOV [0x5af8],AX 
25ae:0035: MOV CX,word ptr [BP + 0x8] 
25ae:0038: MOV BX,word ptr [BP + 0x6] 
25ae:003b: CALLF 0x1000:03f0 
25ae:0040: JNZ 0x2000:5b30 
25ae:0042: MOV word ptr [0x5afa],0x0 
25ae:0048: MOV word ptr [0x5af8],0x0 
25ae:004e: JMP 0x2000:5b61 
25ae:0050: LES BX,[BP + 0x6] 
25ae:0053: LES BX,ES:[BX + 0x8] 
25ae:0057: MOV word ptr [BP + -0x2],ES 
25ae:005a: MOV word ptr [BP + -0x4],BX 
25ae:005d: MOV DX,word ptr [BP + -0x2] 
25ae:0060: MOV AX,word ptr [BP + -0x4] 
25ae:0063: LES BX,[0x5af8] 
25ae:0067: MOV word ptr ES:[BX + 0xa],DX 
25ae:006b: MOV word ptr ES:[BX + 0x8],AX 
25ae:006f: MOV DX,word ptr [0x5afa] 
25ae:0073: MOV AX,[0x5af8] 
25ae:0076: LES BX,[BP + -0x4] 
25ae:0079: MOV word ptr ES:[BX + 0xe],DX 
25ae:007d: MOV word ptr ES:[BX + 0xc],AX 
25ae:0081: MOV SP,BP 
25ae:0083: POP BP 
25ae:0084: RETF 
