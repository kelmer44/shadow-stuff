2735:001f: PUSH BP 
2735:0020: MOV BP,SP 
2735:0022: SUB SP,0x4 
2735:0025: XOR CX,CX 
2735:0027: XOR BX,BX 
2735:0029: MOV DX,word ptr [0x5afa] 
2735:002d: MOV AX,[0x5af8] 
2735:0030: CALLF 0x1000:03f0 
2735:0035: JZ 0x2000:73dd 
2735:0037: LES BX,[0x5af8] 
2735:003b: LES BX,ES:[BX + 0xc] 
2735:003f: MOV word ptr [BP + -0x2],ES 
2735:0042: MOV word ptr [BP + -0x4],BX 
2735:0045: MOV DX,word ptr [BP + 0x8] 
2735:0048: MOV AX,word ptr [BP + 0x6] 
2735:004b: LES BX,[0x5af8] 
2735:004f: MOV word ptr ES:[BX + 0xe],DX 
2735:0053: MOV word ptr ES:[BX + 0xc],AX 
2735:0057: MOV DX,word ptr [BP + 0x8] 
2735:005a: MOV AX,word ptr [BP + 0x6] 
2735:005d: LES BX,[BP + -0x4] 
2735:0060: MOV word ptr ES:[BX + 0xa],DX 
2735:0064: MOV word ptr ES:[BX + 0x8],AX 
2735:0068: MOV DX,word ptr [BP + -0x2] 
2735:006b: MOV AX,word ptr [BP + -0x4] 
2735:006e: LES BX,[BP + 0x6] 
2735:0071: MOV word ptr ES:[BX + 0xe],DX 
2735:0075: MOV word ptr ES:[BX + 0xc],AX 
2735:0079: MOV DX,word ptr [0x5afa] 
2735:007d: MOV AX,[0x5af8] 
2735:0080: LES BX,[BP + 0x6] 
2735:0083: MOV word ptr ES:[BX + 0xa],DX 
2735:0087: MOV word ptr ES:[BX + 0x8],AX 
2735:008b: JMP 0x2000:740a 
2735:008d: LES BX,[BP + 0x6] 
2735:0090: MOV word ptr [0x5afa],ES 
2735:0094: MOV word ptr [0x5af8],BX 
2735:0098: MOV DX,word ptr [BP + 0x8] 
2735:009b: MOV AX,word ptr [BP + 0x6] 
2735:009e: LES BX,[BP + 0x6] 
2735:00a1: MOV word ptr ES:[BX + 0xa],DX 
2735:00a5: MOV word ptr ES:[BX + 0x8],AX 
2735:00a9: MOV DX,word ptr [BP + 0x8] 
2735:00ac: MOV AX,word ptr [BP + 0x6] 
2735:00af: LES BX,[BP + 0x6] 
2735:00b2: MOV word ptr ES:[BX + 0xe],DX 
2735:00b6: MOV word ptr ES:[BX + 0xc],AX 
2735:00ba: MOV SP,BP 
2735:00bc: POP BP 
2735:00bd: RETF 
