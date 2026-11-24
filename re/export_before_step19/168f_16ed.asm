168f:16ed: PUSH BP 
168f:16ee: MOV BP,SP 
168f:16f0: SUB SP,0x4 
168f:16f3: MOV BX,word ptr [BP + 0x6] 
168f:16f6: SHL BX,0x1 
168f:16f8: SHL BX,0x1 
168f:16fa: SHL BX,0x1 
168f:16fc: ADD BX,0x3090 
168f:1700: MOV AX,DS 
168f:1702: MOV ES,AX 
168f:1704: MOV word ptr [BP + -0x2],ES 
168f:1707: MOV word ptr [BP + -0x4],BX 
168f:170a: MOV AX,word ptr ES:[BX + 0x4] 
168f:170e: LES BX,[BP + 0x8] 
168f:1711: MOV word ptr ES:[BX],AX 
168f:1714: LES BX,[BP + -0x4] 
168f:1717: MOV AX,word ptr ES:[BX + 0x6] 
168f:171b: LES BX,[BP + 0x10] 
168f:171e: MOV word ptr ES:[BX],AX 
168f:1721: LES BX,[BP + 0x8] 
168f:1724: MOV BX,word ptr ES:[BX] 
168f:1727: MOV AL,byte ptr [BX + 0x339e] 
168f:172b: MOV AH,0x0 
168f:172d: LES BX,[BP + 0xc] 
168f:1730: MOV word ptr ES:[BX],AX 
168f:1733: LES BX,[BP + 0x8] 
168f:1736: MOV AX,word ptr ES:[BX] 
168f:1739: LES BX,[BP + 0x10] 
168f:173c: CMP AX,word ptr ES:[BX] 
168f:173f: JNZ 0x1000:803b 
168f:1741: LES BX,[BP + 0x14] 
168f:1744: MOV word ptr ES:[BX],0xc7 
168f:1749: JMP 0x1000:8067 
168f:174b: LES BX,[BP + -0x4] 
168f:174e: CMP byte ptr ES:[BX],0x3 
168f:1752: JNZ 0x1000:8055 
168f:1754: MOV AX,0xc7 
168f:1757: LES BX,[BP + 0x14] 
168f:175a: MOV word ptr ES:[BX],AX 
168f:175d: LES BX,[BP + 0xc] 
168f:1760: MOV word ptr ES:[BX],AX 
168f:1763: JMP 0x1000:8067 
168f:1765: LES BX,[BP + 0x10] 
168f:1768: MOV BX,word ptr ES:[BX] 
168f:176b: MOV AL,byte ptr [BX + 0x339e] 
168f:176f: MOV AH,0x0 
168f:1771: LES BX,[BP + 0x14] 
168f:1774: MOV word ptr ES:[BX],AX 
168f:1777: LES BX,[BP + 0xc] 
168f:177a: MOV AX,word ptr ES:[BX] 
168f:177d: LES BX,[BP + 0x14] 
168f:1780: CMP AX,word ptr ES:[BX] 
168f:1783: JLE 0x1000:8086 
168f:1785: PUSH word ptr [BP + 0x16] 
168f:1788: PUSH BX 
168f:1789: PUSH word ptr [BP + 0xe] 
168f:178c: PUSH word ptr [BP + 0xc] 
168f:178f: PUSH CS 
168f:1790: CALL 0x1000:690d 
168f:1793: ADD SP,0x8 
168f:1796: MOV SP,BP 
168f:1798: POP BP 
168f:1799: RETF 
