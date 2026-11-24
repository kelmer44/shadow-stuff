168f:120d: PUSH BP 
168f:120e: MOV BP,SP 
168f:1210: SUB SP,0xa 
168f:1213: LES BX,[BP + 0x6] 
168f:1216: CMP word ptr ES:[BX + 0x6],0x1 
168f:121b: JNZ 0x1000:7b2e 
168f:121d: MOV word ptr ES:[BX + 0x6],0x0 
168f:1223: MOV AX,word ptr ES:[BX + 0x8] 
168f:1227: ADD AX,word ptr ES:[BX + 0x4] 
168f:122b: DEC AX 
168f:122c: MOV word ptr [BP + -0xa],AX 
168f:122f: PUSH AX 
168f:1230: PUSH word ptr [BP + 0x8] 
168f:1233: PUSH BX 
168f:1234: PUSH CS 
168f:1235: CALL 0x1000:7858 
168f:1238: ADD SP,0x6 
168f:123b: JMP 0x1000:7bdd 
168f:123e: LES BX,[BP + 0x6] 
168f:1241: CMP byte ptr ES:[BX + 0x14],0xff 
168f:1246: JZ 0x1000:7b3b 
168f:1248: JMP 0x1000:7bd4 
168f:124b: MOV AL,byte ptr ES:[BX + 0xb] 
168f:124f: CBW 
168f:1250: MOV DX,0x6 
168f:1253: MUL DX 
168f:1255: MOV BX,AX 
168f:1257: ADD BX,0x3286 
168f:125b: MOV AX,DS 
168f:125d: MOV ES,AX 
168f:125f: PUSH word ptr ES:[BX + 0x4] 
168f:1263: PUSH word ptr ES:[BX + 0x2] 
168f:1267: LES BX,[BP + 0x6] 
168f:126a: PUSH word ptr ES:[BX + 0xc] 
168f:126e: CALLF 0x1000:c09c 
168f:1273: ADD SP,0x6 
168f:1276: INC AX 
168f:1277: INC AX 
168f:1278: MOV word ptr [BP + -0x2],DX 
168f:127b: MOV word ptr [BP + -0x4],AX 
168f:127e: LES BX,[BP + 0x6] 
168f:1281: MOV AX,word ptr ES:[BX + 0xe] 
168f:1285: SHL AX,0x1 
168f:1287: SHL AX,0x1 
168f:1289: INC AX 
168f:128a: SHL AX,0x1 
168f:128c: LES BX,[BP + -0x4] 
168f:128f: ADD BX,AX 
168f:1291: MOV AX,word ptr ES:[BX] 
168f:1294: MOV word ptr [BP + -0x6],AX 
168f:1297: MOV CL,0xe 
168f:1299: SAR AX,CL 
168f:129b: MOV word ptr [BP + -0x8],AX 
168f:129e: AND word ptr [BP + -0x6],0x3fff 
168f:12a3: CMP AX,0x1 
168f:12a6: JNZ 0x1000:7bb8 
168f:12a8: CMP word ptr [BP + -0x6],0x1 
168f:12ac: JGE 0x1000:7ba3 
168f:12ae: MOV word ptr [BP + -0x6],0x1 
168f:12b3: LES BX,[BP + 0x6] 
168f:12b6: MOV AX,word ptr ES:[BX + 0x10] 
168f:12ba: MOV DX,word ptr [BP + -0x6] 
168f:12bd: DEC DX 
168f:12be: CMP AX,DX 
168f:12c0: JL 0x1000:7bbf 
168f:12c2: MOV word ptr ES:[BX + 0x10],0x0 
168f:12c8: LES BX,[BP + 0x6] 
168f:12cb: INC word ptr ES:[BX + 0xe] 
168f:12cf: LES BX,[BP + 0x6] 
168f:12d2: MOV AX,word ptr ES:[BX + 0xe] 
168f:12d6: CMP AX,word ptr ES:[BX + 0x12] 
168f:12da: JL 0x1000:7bdd 
168f:12dc: MOV word ptr ES:[BX + 0xe],0x0 
168f:12e2: JMP 0x1000:7bdd 
168f:12e4: LES BX,[BP + 0x6] 
168f:12e7: MOV word ptr ES:[BX + 0x10],0x0 
168f:12ed: MOV SP,BP 
168f:12ef: POP BP 
168f:12f0: RETF 
