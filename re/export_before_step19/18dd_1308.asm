18dd:1308: PUSH BP 
18dd:1309: MOV BP,SP 
18dd:130b: SUB SP,0xa 
18dd:130e: PUSH CS 
18dd:130f: CALL 0x1000:904f 
18dd:1312: PUSH CS 
18dd:1313: CALL 0x1000:8ffa 
18dd:1316: MOV AH,0x0 
18dd:1318: MOV word ptr [BP + -0x6],AX 
18dd:131b: LES BX,[0x5e86] 
18dd:131f: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:1323: CBW 
18dd:1324: PUSH AX 
18dd:1325: PUSH CS 
18dd:1326: CALL 0x1000:8e7c 
18dd:1329: INC SP 
18dd:132a: INC SP 
18dd:132b: MOV word ptr [BP + -0x8],DX 
18dd:132e: MOV word ptr [BP + -0xa],AX 
18dd:1331: LES BX,[BP + -0xa] 
18dd:1334: MOV word ptr ES:[BX + 0x6],0x0 
18dd:133a: MOV BX,AX 
18dd:133c: MOV AX,word ptr ES:[BX] 
18dd:133f: MOV word ptr [BP + -0x4],AX 
18dd:1342: MOV BX,word ptr [BP + -0xa] 
18dd:1345: MOV AX,word ptr ES:[BX + 0x2] 
18dd:1349: MOV word ptr [BP + -0x2],AX 
18dd:134c: CMP word ptr [BP + 0x6],0x0 
18dd:1350: JNZ 0x1000:a12c 
18dd:1352: MOV AX,word ptr [BP + -0x6] 
18dd:1355: SHL AX,0x1 
18dd:1357: MOV word ptr [BP + -0x4],AX 
18dd:135a: JMP 0x1000:a132 
18dd:135c: MOV AX,word ptr [BP + -0x6] 
18dd:135f: MOV word ptr [BP + -0x2],AX 
18dd:1362: PUSH word ptr [BP + -0x2] 
18dd:1365: PUSH word ptr [BP + -0x4] 
18dd:1368: LES BX,[0x5e86] 
18dd:136c: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:1370: CBW 
18dd:1371: PUSH AX 
18dd:1372: CALLF 0x1000:ceb0 
18dd:1377: ADD SP,0x6 
18dd:137a: OR AX,AX 
18dd:137c: JZ 0x1000:a177 
18dd:137e: CMP word ptr [BP + 0x6],0x0 
18dd:1382: JNZ 0x1000:a15f 
18dd:1384: LES BX,[BP + -0xa] 
18dd:1387: OR word ptr ES:[BX + 0x22],0x8 
18dd:138d: JMP 0x1000:a168 
18dd:138f: LES BX,[BP + -0xa] 
18dd:1392: OR word ptr ES:[BX + 0x22],0x10 
18dd:1398: LES BX,[0x5e86] 
18dd:139c: OR byte ptr ES:[BX + 0x9],0x1 
18dd:13a1: MOV word ptr [0x60c6],0x1 
18dd:13a7: MOV SP,BP 
18dd:13a9: POP BP 
18dd:13aa: RETF 
