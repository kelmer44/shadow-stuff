1b34:13e5: PUSH BP 
1b34:13e6: MOV BP,SP 
1b34:13e8: SUB SP,0x1c 
1b34:13eb: PUSH CS 
1b34:13ec: CALL 0x1000:b69a 
1b34:13ef: MOV AL,[0x34de] 
1b34:13f2: MOV AH,0x0 
1b34:13f4: MOV word ptr [BP + -0x10],AX 
1b34:13f7: PUSH word ptr [0x4214] 
1b34:13fb: PUSH word ptr [0x4212] 
1b34:13ff: XOR AX,AX 
1b34:1401: PUSH AX 
1b34:1402: PUSH AX 
1b34:1403: CALLF 0x1000:6e4d 
1b34:1408: ADD SP,0x8 
1b34:140b: MOV word ptr [BP + -0x1a],DX 
1b34:140e: MOV word ptr [BP + -0x1c],AX 
1b34:1411: PUSH word ptr [0x4214] 
1b34:1415: PUSH word ptr [0x4212] 
1b34:1419: MOV AX,0x1 
1b34:141c: PUSH AX 
1b34:141d: CALLF 0x1000:6e18 
1b34:1422: ADD SP,0x6 
1b34:1425: MOV word ptr [BP + -0x16],DX 
1b34:1428: MOV word ptr [BP + -0x18],AX 
1b34:142b: ADD word ptr [BP + -0x1c],0x2 
1b34:142f: MOV word ptr [BP + -0x2],DS 
1b34:1432: MOV word ptr [BP + -0x4],0x34e1 
1b34:1437: MOV word ptr [BP + -0x14],0x0 
1b34:143c: JMP 0x1000:c823 
1b34:143f: LES BX,[BP + -0x4] 
1b34:1442: MOV AL,byte ptr ES:[BX] 
1b34:1445: MOV AH,0x0 
1b34:1447: MOV word ptr [BP + -0x12],AX 
1b34:144a: ADD word ptr [BP + -0x4],0x2 
1b34:144e: AND AX,0xf 
1b34:1451: MOV word ptr [BP + -0xe],AX 
1b34:1454: AND word ptr [BP + -0x12],0xf0 
1b34:1459: CMP word ptr [BP + -0x12],0x0 
1b34:145d: JNZ 0x1000:c7a6 
1b34:145f: PUSH AX 
1b34:1460: PUSH CS 
1b34:1461: CALL 0x1000:c2dc 
1b34:1464: INC SP 
1b34:1465: INC SP 
1b34:1466: CMP word ptr [BP + -0x12],0x10 
1b34:146a: JNZ 0x1000:c820 
1b34:146c: LES BX,[BP + -0x1c] 
1b34:146f: MOV AL,byte ptr ES:[BX] 
1b34:1472: MOV AH,0x0 
1b34:1474: MOV word ptr [BP + -0xa],AX 
1b34:1477: ADD word ptr [BP + -0x1c],0x2 
1b34:147b: MOV BX,word ptr [BP + -0x1c] 
1b34:147e: MOV AX,word ptr ES:[BX] 
1b34:1481: MOV word ptr [BP + -0xc],AX 
1b34:1484: ADD word ptr [BP + -0x1c],0x2 
1b34:1488: MOV BX,word ptr [BP + -0x1c] 
1b34:148b: MOV AX,word ptr ES:[BX] 
1b34:148e: MOV word ptr [BP + -0x8],AX 
1b34:1491: ADD word ptr [BP + -0x1c],0x2 
1b34:1495: MOV BX,word ptr [BP + -0x1c] 
1b34:1498: MOV AX,word ptr ES:[BX] 
1b34:149b: MOV word ptr [BP + -0x6],AX 
1b34:149e: ADD word ptr [BP + -0x1c],0x2 
1b34:14a2: CMP word ptr [BP + -0xa],0x1 
1b34:14a6: JNZ 0x1000:c807 
1b34:14a8: PUSH word ptr [BP + -0x16] 
1b34:14ab: PUSH word ptr [BP + -0x18] 
1b34:14ae: PUSH word ptr [0x59f2] 
1b34:14b2: PUSH word ptr [0x59f0] 
1b34:14b6: PUSH AX 
1b34:14b7: PUSH word ptr [BP + -0x8] 
1b34:14ba: PUSH word ptr [BP + -0xc] 
1b34:14bd: CALLF 0x2000:4986 
1b34:14c2: ADD SP,0xe 
1b34:14c5: JMP 0x1000:c820 
1b34:14c7: PUSH word ptr [0x4214] 
1b34:14cb: PUSH word ptr [0x4212] 
1b34:14cf: PUSH word ptr [BP + -0x6] 
1b34:14d2: PUSH word ptr [BP + -0x8] 
1b34:14d5: PUSH word ptr [BP + -0xc] 
1b34:14d8: CALLF 0x2000:0c43 
1b34:14dd: ADD SP,0xa 
1b34:14e0: INC word ptr [BP + -0x14] 
1b34:14e3: MOV AX,word ptr [BP + -0x14] 
1b34:14e6: CMP AX,word ptr [BP + -0x10] 
1b34:14e9: JGE 0x1000:c82e 
1b34:14eb: JMP 0x1000:c77f 
1b34:14ee: CMP word ptr [0x3d40],0x0 
1b34:14f3: JZ 0x1000:c840 
1b34:14f5: CMP word ptr [0x2e5c],0x1 
1b34:14fa: JZ 0x1000:c840 
1b34:14fc: PUSH CS 
1b34:14fd: CALL 0x1000:c25e 
1b34:1500: MOV SP,BP 
1b34:1502: POP BP 
1b34:1503: RETF 
