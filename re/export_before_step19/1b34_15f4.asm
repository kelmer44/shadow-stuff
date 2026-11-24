1b34:15f4: PUSH BP 
1b34:15f5: MOV BP,SP 
1b34:15f7: SUB SP,0xe 
1b34:15fa: MOV word ptr [BP + -0x2],DS 
1b34:15fd: MOV word ptr [BP + -0x4],0x3090 
1b34:1602: MOV word ptr [BP + -0xe],0x0 
1b34:1607: JMP 0x1000:c9a6 
1b34:1609: LES BX,[BP + -0x4] 
1b34:160c: MOV AX,word ptr ES:[BX + 0x4] 
1b34:1610: MOV word ptr [BP + -0xc],AX 
1b34:1613: MOV AX,word ptr ES:[BX + 0x6] 
1b34:1617: MOV word ptr [BP + -0x8],AX 
1b34:161a: CMP byte ptr ES:[BX],0x3 
1b34:161e: JNZ 0x1000:c99f 
1b34:1620: MOV AX,0xc7 
1b34:1623: MOV word ptr [BP + -0x6],AX 
1b34:1626: MOV word ptr [BP + -0xa],AX 
1b34:1629: MOV AX,0x78 
1b34:162c: PUSH AX 
1b34:162d: PUSH word ptr [BP + -0x6] 
1b34:1630: PUSH word ptr [BP + -0x8] 
1b34:1633: MOV AX,word ptr [BP + -0xa] 
1b34:1636: DEC AX 
1b34:1637: PUSH AX 
1b34:1638: PUSH word ptr [BP + -0xc] 
1b34:163b: CALLF 0x2000:524e 
1b34:1640: ADD SP,0xa 
1b34:1643: MOV AX,0x7f 
1b34:1646: PUSH AX 
1b34:1647: PUSH word ptr [BP + -0xa] 
1b34:164a: MOV AX,word ptr [BP + -0x8] 
1b34:164d: DEC AX 
1b34:164e: PUSH AX 
1b34:164f: PUSH word ptr [BP + -0xa] 
1b34:1652: MOV AX,word ptr [BP + -0xc] 
1b34:1655: INC AX 
1b34:1656: PUSH AX 
1b34:1657: CALLF 0x2000:4d5a 
1b34:165c: ADD SP,0xa 
1b34:165f: ADD word ptr [BP + -0x4],0x8 
1b34:1663: INC word ptr [BP + -0xe] 
1b34:1666: MOV AX,word ptr [BP + -0xe] 
1b34:1669: CMP AX,word ptr [0x2dfc] 
1b34:166d: JL 0x1000:c949 
1b34:166f: MOV SP,BP 
1b34:1671: POP BP 
1b34:1672: RETF 
