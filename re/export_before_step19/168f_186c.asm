168f:186c: PUSH BP 
168f:186d: MOV BP,SP 
168f:186f: LES BX,[BP + 0x6] 
168f:1872: MOV AX,word ptr ES:[BX + 0x8] 
168f:1876: DEC AX 
168f:1877: CMP AX,0x3 
168f:187a: JA 0x1000:81d9 
168f:187c: MOV BX,AX 
168f:187e: SHL BX,0x1 
168f:1880: JMP word ptr CS:[BX + 0x1885] 
168f:188d: LES BX,[BP + 0x6] 
168f:1890: MOV AX,word ptr ES:[BX + 0x26] 
168f:1894: LES BX,[BP + 0xe] 
168f:1897: CMP AX,word ptr ES:[BX] 
168f:189a: JLE 0x1000:81d9 
168f:189c: LES BX,[BP + 0x6] 
168f:189f: MOV AX,word ptr ES:[BX + 0x26] 
168f:18a3: LES BX,[BP + 0xe] 
168f:18a6: MOV word ptr ES:[BX],AX 
168f:18a9: JMP 0x1000:81d9 
168f:18ab: LES BX,[BP + 0x6] 
168f:18ae: MOV AX,word ptr ES:[BX + 0x24] 
168f:18b2: LES BX,[BP + 0xa] 
168f:18b5: CMP AX,word ptr ES:[BX] 
168f:18b8: JGE 0x1000:81d9 
168f:18ba: LES BX,[BP + 0x6] 
168f:18bd: MOV AX,word ptr ES:[BX + 0x24] 
168f:18c1: LES BX,[BP + 0xa] 
168f:18c4: MOV word ptr ES:[BX],AX 
168f:18c7: JMP 0x1000:81d9 
168f:18c9: LES BX,[BP + 0x6] 
168f:18cc: MOV AX,word ptr ES:[BX + 0x26] 
168f:18d0: LES BX,[BP + 0xe] 
168f:18d3: CMP AX,word ptr ES:[BX] 
168f:18d6: JGE 0x1000:81d9 
168f:18d8: JMP 0x1000:818c 
168f:18da: LES BX,[BP + 0x6] 
168f:18dd: MOV AX,word ptr ES:[BX + 0x24] 
168f:18e1: LES BX,[BP + 0xa] 
168f:18e4: CMP AX,word ptr ES:[BX] 
168f:18e7: JG 0x1000:81aa 
168f:18e9: POP BP 
168f:18ea: RETF 
