168f:1480: PUSH BP 
168f:1481: MOV BP,SP 
168f:1483: SUB SP,0xe 
168f:1486: CMP word ptr [BP + 0x8],-0x1 
168f:148a: JNZ 0x1000:7d87 
168f:148c: MOV word ptr [0x2df4],0xffff 
168f:1492: XOR AX,AX 
168f:1494: JMP 0x1000:7e45 
168f:1497: MOV AX,word ptr [BP + 0x8] 
168f:149a: MOV [0x2dfa],AX 
168f:149d: MOV AX,word ptr [BP + 0x6] 
168f:14a0: MOV [0x2df4],AX 
168f:14a3: MOV word ptr [BP + -0xc],DS 
168f:14a6: MOV word ptr [BP + -0xe],0x2e54 
168f:14ab: LES BX,[BP + -0xe] 
168f:14ae: MOV AX,word ptr ES:[BX + 0x8] 
168f:14b2: MOV word ptr [BP + -0xa],AX 
168f:14b5: CMP AX,0x1 
168f:14b8: JNZ 0x1000:7dad 
168f:14ba: JMP 0x1000:7e42 
168f:14bd: CMP AX,0x3 
168f:14c0: JNZ 0x1000:7db5 
168f:14c2: JMP 0x1000:7e42 
168f:14c5: MOV byte ptr ES:[BX + 0x19],0x4 
168f:14ca: PUSH SS 
168f:14cb: LEA AX,[BP + -0x2] 
168f:14ce: PUSH AX 
168f:14cf: PUSH SS 
168f:14d0: LEA AX,[BP + -0x4] 
168f:14d3: PUSH AX 
168f:14d4: PUSH SS 
168f:14d5: LEA AX,[BP + -0x6] 
168f:14d8: PUSH AX 
168f:14d9: PUSH SS 
168f:14da: LEA AX,[BP + -0x8] 
168f:14dd: PUSH AX 
168f:14de: MOV AL,byte ptr ES:[BX + 0x18] 
168f:14e2: MOV AH,0x0 
168f:14e4: PUSH AX 
168f:14e5: CALLF 0x1000:7fdd 
168f:14ea: ADD SP,0x12 
168f:14ed: CMP word ptr [BP + -0x4],0x13e 
168f:14f2: JNZ 0x1000:7de9 
168f:14f4: MOV word ptr [BP + -0x4],0x13f 
168f:14f9: LES BX,[BP + -0xe] 
168f:14fc: MOV byte ptr ES:[BX + 0x17],0x8 
168f:1501: CMP word ptr [BP + -0xa],0x2 
168f:1505: JNZ 0x1000:7e19 
168f:1507: MOV word ptr ES:[BX + 0x2c],0x0 
168f:150d: MOV AX,word ptr [BP + -0x4] 
168f:1510: MOV word ptr ES:[BX + 0x2e],AX 
168f:1514: PUSH word ptr ES:[BX + 0x2] 
168f:1518: MOV AX,0x13f 
168f:151b: PUSH AX 
168f:151c: XOR AX,AX 
168f:151e: PUSH AX 
168f:151f: CALLF 0x1000:ceb0 
168f:1524: ADD SP,0x6 
168f:1527: JMP 0x1000:7e39 
168f:1529: MOV AX,word ptr [BP + -0x8] 
168f:152c: LES BX,[BP + -0xe] 
168f:152f: MOV word ptr ES:[BX + 0x2c],AX 
168f:1533: MOV word ptr ES:[BX + 0x2e],0x13f 
168f:1539: PUSH word ptr ES:[BX + 0x2] 
168f:153d: XOR AX,AX 
168f:153f: PUSH AX 
168f:1540: PUSH AX 
168f:1541: CALLF 0x1000:ceb0 
168f:1546: ADD SP,0x6 
168f:1549: LES BX,[BP + -0xe] 
168f:154c: AND word ptr ES:[BX + 0x22],0xfffb 
168f:1552: MOV AX,0x1 
168f:1555: MOV SP,BP 
168f:1557: POP BP 
168f:1558: RETF 
