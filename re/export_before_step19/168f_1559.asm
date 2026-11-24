168f:1559: PUSH BP 
168f:155a: MOV BP,SP 
168f:155c: SUB SP,0xc 
168f:155f: MOV word ptr [BP + -0xa],0x1 
168f:1564: MOV word ptr [BP + -0x8],0xa0 
168f:1569: MOV word ptr [BP + -0x6],0xa0 
168f:156e: MOV word ptr [BP + -0x4],0xbe 
168f:1573: MOV word ptr [BP + -0x2],0xbe 
168f:1578: MOV word ptr [BP + -0xc],0x0 
168f:157d: JMP 0x1000:7ef0 
168f:1580: MOV BX,word ptr [BP + -0xc] 
168f:1583: SHL BX,0x1 
168f:1585: SHL BX,0x1 
168f:1587: SHL BX,0x1 
168f:1589: ADD BX,0x3090 
168f:158d: MOV AX,DS 
168f:158f: MOV ES,AX 
168f:1591: MOV AL,byte ptr ES:[BX + 0x2] 
168f:1595: CBW 
168f:1596: CMP AX,word ptr [BP + 0x6] 
168f:1599: JNZ 0x1000:7eed 
168f:159b: MOV BX,word ptr [BP + -0xc] 
168f:159e: SHL BX,0x1 
168f:15a0: SHL BX,0x1 
168f:15a2: SHL BX,0x1 
168f:15a4: ADD BX,0x3090 
168f:15a8: MOV AX,DS 
168f:15aa: MOV ES,AX 
168f:15ac: MOV AL,byte ptr ES:[BX + 0x1] 
168f:15b0: CBW 
168f:15b1: CMP AX,word ptr [BP + 0x8] 
168f:15b4: JNZ 0x1000:7eed 
168f:15b6: MOV BX,word ptr [BP + -0xc] 
168f:15b9: SHL BX,0x1 
168f:15bb: SHL BX,0x1 
168f:15bd: SHL BX,0x1 
168f:15bf: ADD BX,0x3090 
168f:15c3: MOV AX,DS 
168f:15c5: MOV ES,AX 
168f:15c7: MOV AL,byte ptr ES:[BX] 
168f:15ca: CBW 
168f:15cb: MOV BX,AX 
168f:15cd: SHL BX,0x1 
168f:15cf: MOV AX,word ptr [BX + 0x4164] 
168f:15d3: MOV word ptr [BP + -0xa],AX 
168f:15d6: CMP AX,word ptr [0x2e5c] 
168f:15da: JNZ 0x1000:7eed 
168f:15dc: PUSH SS 
168f:15dd: LEA AX,[BP + -0x2] 
168f:15e0: PUSH AX 
168f:15e1: PUSH SS 
168f:15e2: LEA AX,[BP + -0x6] 
168f:15e5: PUSH AX 
168f:15e6: PUSH SS 
168f:15e7: LEA AX,[BP + -0x4] 
168f:15ea: PUSH AX 
168f:15eb: PUSH SS 
168f:15ec: LEA AX,[BP + -0x8] 
168f:15ef: PUSH AX 
168f:15f0: PUSH word ptr [BP + -0xc] 
168f:15f3: CALLF 0x1000:7fdd 
168f:15f8: ADD SP,0x12 
168f:15fb: JMP 0x1000:7efc 
168f:15fd: INC word ptr [BP + -0xc] 
168f:1600: MOV AX,word ptr [BP + -0xc] 
168f:1603: CMP AX,word ptr [0x2dfc] 
168f:1607: JGE 0x1000:7efc 
168f:1609: JMP 0x1000:7e70 
168f:160c: MOV AX,word ptr [BP + -0x6] 
168f:160f: SUB AX,word ptr [BP + -0x8] 
168f:1612: SAR AX,0x1 
168f:1614: ADD AX,word ptr [BP + -0x8] 
168f:1617: MOV [0x2e54],AX 
168f:161a: MOV AX,word ptr [BP + -0x2] 
168f:161d: SUB AX,word ptr [BP + -0x4] 
168f:1620: SAR AX,0x1 
168f:1622: ADD AX,word ptr [BP + -0x4] 
168f:1625: MOV [0x2e56],AX 
168f:1628: MOV AX,word ptr [BP + -0xa] 
168f:162b: MOV [0x2e5c],AX 
168f:162e: DEC AX 
168f:162f: PUSH AX 
168f:1630: PUSH DS 
168f:1631: MOV AX,0x2e54 
168f:1634: PUSH AX 
168f:1635: PUSH CS 
168f:1636: CALL 0x1000:7858 
168f:1639: ADD SP,0x6 
168f:163c: CMP word ptr [0x3d46],0x0 
168f:1641: JNZ 0x1000:7fa0 
168f:1643: CMP word ptr [BP + -0xa],0x1 
168f:1647: JZ 0x1000:7f3f 
168f:1649: CMP word ptr [BP + -0xa],0x3 
168f:164d: JNZ 0x1000:7f47 
168f:164f: MOV word ptr [0x3d5c],0x1 
168f:1655: JMP 0x1000:7fa0 
168f:1657: PUSH word ptr [0x59f2] 
168f:165b: PUSH word ptr [0x59f0] 
168f:165f: PUSH word ptr [0x5e84] 
168f:1663: PUSH word ptr [0x5e82] 
168f:1667: CALLF 0x2000:4cbe 
168f:166c: ADD SP,0x8 
168f:166f: PUSH CS 
168f:1670: CALL 0x1000:7229 
168f:1673: CALLF 0x1000:881e 
168f:1678: CALLF 0x1000:c725 
168f:167d: PUSH word ptr [0x5e84] 
168f:1681: PUSH word ptr [0x5e82] 
168f:1685: PUSH word ptr [0x59f2] 
168f:1689: PUSH word ptr [0x59f0] 
168f:168d: CALLF 0x2000:4cbe 
168f:1692: ADD SP,0x8 
168f:1695: CMP word ptr [BP + -0xa],0x2 
168f:1699: JNZ 0x1000:7f90 
168f:169b: CALLF 0x1000:c087 
168f:16a0: CMP word ptr [BP + -0xa],0x4 
168f:16a4: JNZ 0x1000:7f9b 
168f:16a6: CALLF 0x1000:c092 
168f:16ab: CALLF 0x1000:c887 
168f:16b0: CMP word ptr [0x6084],0x0 
168f:16b5: JNZ 0x1000:7fd9 
168f:16b7: MOV AX,0x100 
168f:16ba: PUSH AX 
168f:16bb: MOV AL,[0x2e06] 
168f:16be: MOV AH,0x0 
168f:16c0: PUSH AX 
168f:16c1: PUSH word ptr [0x5e60] 
168f:16c5: PUSH word ptr [0x5e5e] 
168f:16c9: PUSH word ptr [0x5e78] 
168f:16cd: PUSH word ptr [0x5e76] 
168f:16d1: CALLF 0x2000:073e 
168f:16d6: ADD SP,0xc 
168f:16d9: PUSH word ptr [0x5e60] 
168f:16dd: PUSH word ptr [0x5e5e] 
168f:16e1: CALLF 0x1000:dbb4 
168f:16e6: ADD SP,0x4 
168f:16e9: MOV SP,BP 
168f:16eb: POP BP 
168f:16ec: RETF 
