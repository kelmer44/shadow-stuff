18dd:1722: PUSH BP 
18dd:1723: MOV BP,SP 
18dd:1725: SUB SP,0x20 
18dd:1728: MOV AX,word ptr [BP + 0x6] 
18dd:172b: MOV DX,0x34 
18dd:172e: MUL DX 
18dd:1730: MOV BX,AX 
18dd:1732: ADD BX,0x2e54 
18dd:1736: MOV AX,DS 
18dd:1738: MOV ES,AX 
18dd:173a: MOV word ptr [BP + -0x1e],ES 
18dd:173d: MOV word ptr [BP + -0x20],BX 
18dd:1740: MOV AX,word ptr [BP + 0x8] 
18dd:1743: MOV DX,0x34 
18dd:1746: MUL DX 
18dd:1748: MOV BX,AX 
18dd:174a: ADD BX,0x2e54 
18dd:174e: MOV AX,DS 
18dd:1750: MOV ES,AX 
18dd:1752: MOV word ptr [BP + -0x1a],ES 
18dd:1755: MOV word ptr [BP + -0x1c],BX 
18dd:1758: MOV BX,SS 
18dd:175a: MOV ES,BX 
18dd:175c: LEA BX,[BP + -0x18] 
18dd:175f: MOV word ptr [BP + -0xe],ES 
18dd:1762: MOV word ptr [BP + -0x10],BX 
18dd:1765: MOV BX,SS 
18dd:1767: MOV ES,BX 
18dd:1769: LEA BX,[BP + -0xc] 
18dd:176c: MOV word ptr [BP + -0x2],ES 
18dd:176f: MOV word ptr [BP + -0x4],BX 
18dd:1772: LES BX,[BP + -0x20] 
18dd:1775: MOV AL,byte ptr ES:[BX + 0x15] 
18dd:1779: MOV AH,0x0 
18dd:177b: MOV DX,word ptr ES:[BX] 
18dd:177e: SUB DX,AX 
18dd:1780: LES BX,[BP + -0x10] 
18dd:1783: MOV word ptr ES:[BX],DX 
18dd:1786: ADD word ptr [BP + -0x10],0x2 
18dd:178a: LES BX,[BP + -0x20] 
18dd:178d: MOV AX,word ptr ES:[BX + 0x2] 
18dd:1791: MOV DL,byte ptr ES:[BX + 0x16] 
18dd:1795: MOV DH,0x0 
18dd:1797: SUB AX,DX 
18dd:1799: LES BX,[BP + -0x10] 
18dd:179c: MOV word ptr ES:[BX],AX 
18dd:179f: ADD word ptr [BP + -0x10],0x2 
18dd:17a3: LES BX,[BP + -0x20] 
18dd:17a6: MOV AL,byte ptr ES:[BX + 0x15] 
18dd:17aa: MOV AH,0x0 
18dd:17ac: ADD AX,word ptr ES:[BX] 
18dd:17af: LES BX,[BP + -0x10] 
18dd:17b2: MOV word ptr ES:[BX],AX 
18dd:17b5: ADD word ptr [BP + -0x10],0x2 
18dd:17b9: LES BX,[BP + -0x20] 
18dd:17bc: MOV AX,word ptr ES:[BX + 0x2] 
18dd:17c0: LES BX,[BP + -0x10] 
18dd:17c3: MOV word ptr ES:[BX],AX 
18dd:17c6: ADD word ptr [BP + -0x10],0x2 
18dd:17ca: MOV AX,word ptr [BP + 0xa] 
18dd:17cd: SAR AX,0x1 
18dd:17cf: LES BX,[BP + -0x1c] 
18dd:17d2: MOV DX,word ptr ES:[BX] 
18dd:17d5: SUB DX,AX 
18dd:17d7: LES BX,[BP + -0x4] 
18dd:17da: MOV word ptr ES:[BX],DX 
18dd:17dd: ADD word ptr [BP + -0x4],0x2 
18dd:17e1: LES BX,[BP + -0x1c] 
18dd:17e4: MOV AX,word ptr ES:[BX + 0x2] 
18dd:17e8: MOV DX,word ptr [BP + 0xc] 
18dd:17eb: SAR DX,0x1 
18dd:17ed: SUB AX,DX 
18dd:17ef: LES BX,[BP + -0x4] 
18dd:17f2: MOV word ptr ES:[BX],AX 
18dd:17f5: ADD word ptr [BP + -0x4],0x2 
18dd:17f9: MOV AX,word ptr [BP + 0xa] 
18dd:17fc: SAR AX,0x1 
18dd:17fe: LES BX,[BP + -0x1c] 
18dd:1801: ADD AX,word ptr ES:[BX] 
18dd:1804: LES BX,[BP + -0x4] 
18dd:1807: MOV word ptr ES:[BX],AX 
18dd:180a: ADD word ptr [BP + -0x4],0x2 
18dd:180e: LES BX,[BP + -0x1c] 
18dd:1811: MOV AX,word ptr ES:[BX + 0x2] 
18dd:1815: MOV DX,word ptr [BP + 0xc] 
18dd:1818: SAR DX,0x1 
18dd:181a: ADD AX,DX 
18dd:181c: LES BX,[BP + -0x4] 
18dd:181f: MOV word ptr ES:[BX],AX 
18dd:1822: ADD word ptr [BP + -0x4],0x2 
18dd:1826: PUSH SS 
18dd:1827: LEA AX,[BP + -0xc] 
18dd:182a: PUSH AX 
18dd:182b: PUSH SS 
18dd:182c: LEA AX,[BP + -0x18] 
18dd:182f: PUSH AX 
18dd:1830: CALLF 0x2000:34ae 
18dd:1835: ADD SP,0x8 
18dd:1838: MOV AH,0x0 
18dd:183a: MOV SP,BP 
18dd:183c: POP BP 
18dd:183d: RETF 
