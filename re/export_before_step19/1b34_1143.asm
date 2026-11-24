1b34:1143: JBE 0x1000:c463 
1b34:1145: PUSH word ptr [BP + 0x8] 
1b34:1148: PUSH CS 
1b34:1149: CALL 0x1000:c09c 
1b34:114c: ADD SP,0x6 
1b34:114f: MOV word ptr [BP + -0x16],DX 
1b34:1152: MOV word ptr [BP + -0x18],AX 
1b34:1155: LES BX,[BP + -0x18] 
1b34:1158: MOV AL,byte ptr ES:[BX + 0x1] 
1b34:115c: MOV AH,0x0 
1b34:115e: MOV word ptr [BP + -0x10],AX 
1b34:1161: ADD word ptr [BP + -0x18],0x2 
1b34:1165: CMP word ptr [BP + 0xa],0x0 
1b34:1169: JNZ 0x1000:c4b2 
1b34:116b: CALLF 0x2000:5559 
1b34:1170: JMP 0x1000:c511 
1b34:1172: CMP word ptr [BP + 0xa],0x0 
1b34:1176: JGE 0x1000:c4d2 
1b34:1178: PUSH word ptr [BP + -0x20] 
1b34:117b: PUSH word ptr [BP + -0x22] 
1b34:117e: XOR AX,AX 
1b34:1180: PUSH AX 
1b34:1181: PUSH AX 
1b34:1182: MOV AX,word ptr [BP + 0xa] 
1b34:1185: NEG AX 
1b34:1187: PUSH AX 
1b34:1188: CALLF 0x2000:0c43 
1b34:118d: ADD SP,0xa 
1b34:1190: JMP 0x1000:c511 
1b34:1192: CMP word ptr [BP + 0xa],0x7d00 
1b34:1197: JGE 0x1000:c4f2 
1b34:1199: PUSH word ptr [0x4214] 
1b34:119d: PUSH word ptr [0x4212] 
1b34:11a1: XOR AX,AX 
1b34:11a3: PUSH AX 
1b34:11a4: PUSH AX 
1b34:11a5: PUSH word ptr [BP + 0xa] 
1b34:11a8: CALLF 0x2000:0c43 
1b34:11ad: ADD SP,0xa 
1b34:11b0: JMP 0x1000:c511 
1b34:11b2: CMP word ptr [BP + 0xa],0x7d00 
1b34:11b7: JNZ 0x1000:c511 
1b34:11b9: PUSH word ptr [0x59f2] 
1b34:11bd: PUSH word ptr [0x59f0] 
1b34:11c1: PUSH word ptr [0x59f6] 
1b34:11c5: PUSH word ptr [0x59f4] 
1b34:11c9: CALLF 0x2000:4cbe 
1b34:11ce: ADD SP,0x8 
1b34:11d1: PUSH word ptr [0x5e84] 
1b34:11d5: PUSH word ptr [0x5e82] 
1b34:11d9: PUSH word ptr [0x59f2] 
1b34:11dd: PUSH word ptr [0x59f0] 
1b34:11e1: CALLF 0x2000:4cbe 
1b34:11e6: ADD SP,0x8 
1b34:11e9: LES BX,[0x60dc] 
1b34:11ed: MOV word ptr [BP + -0x1a],ES 
1b34:11f0: MOV word ptr [BP + -0x1c],BX 
1b34:11f3: MOV AX,[0x3d5a] 
1b34:11f6: MOV word ptr [BP + -0xe],AX 
1b34:11f9: OR AX,AX 
1b34:11fb: JZ 0x1000:c585 
1b34:11fd: MOV AL,byte ptr ES:[BX] 
1b34:1200: CBW 
1b34:1201: MOV word ptr [BP + -0xc],AX 
1b34:1204: INC word ptr [0x60dc] 
1b34:1208: MOV AX,[0x420c] 
1b34:120b: CMP AX,word ptr [BP + -0xc] 
1b34:120e: JZ 0x1000:c585 
1b34:1210: MOV AX,0x3 
1b34:1213: PUSH AX 
1b34:1214: MOV AX,0x2 
1b34:1217: PUSH AX 
1b34:1218: MOV AX,0x1 
1b34:121b: PUSH AX 
1b34:121c: XOR AX,AX 
1b34:121e: PUSH AX 
1b34:121f: CALLF 0x1000:f04b 
1b34:1224: ADD SP,0x8 
1b34:1227: PUSH word ptr [0x5e80] 
1b34:122b: PUSH word ptr [0x5e7e] 
1b34:122f: PUSH word ptr [BP + -0xc] 
1b34:1232: PUSH DS 
1b34:1233: MOV AX,0x4602 
1b34:1236: PUSH AX 
1b34:1237: CALLF 0x2000:436c 
1b34:123c: ADD SP,0xa 
1b34:123f: MOV AX,word ptr [BP + -0xc] 
1b34:1242: MOV [0x420c],AX 
1b34:1245: MOV word ptr [BP + -0x14],0x0 
1b34:124a: JMP 0x1000:c6ca 
1b34:124d: CALLF 0x1000:68f0 
1b34:1252: CMP word ptr [0x3d5a],0x0 
1b34:1257: JZ 0x1000:c5bd 
1b34:1259: LES BX,[BP + -0x1c] 
1b34:125c: MOV word ptr [0x60de],ES 
1b34:1260: MOV word ptr [0x60dc],BX 
1b34:1264: MOV AX,[0x3d5a] 
1b34:1267: MOV word ptr [BP + -0xe],AX 
1b34:126a: INC word ptr [0x60dc] 
1b34:126e: MOV BX,word ptr [0x60dc] 
1b34:1272: MOV AL,byte ptr ES:[BX] 
1b34:1275: CBW 
1b34:1276: MOV word ptr [BP + -0xa],AX 
1b34:1279: INC word ptr [0x60dc] 
1b34:127d: MOV word ptr [BP + -0x6],0x0 
1b34:1282: MOV word ptr [BP + -0x12],0x0 
1b34:1287: JMP 0x1000:c6bc 
1b34:128a: PUSH word ptr [0x59f2] 
1b34:128e: PUSH word ptr [0x59f0] 
1b34:1292: PUSH word ptr [0x5e84] 
1b34:1296: PUSH word ptr [0x5e82] 
1b34:129a: CALLF 0x2000:4cbe 
1b34:129f: ADD SP,0x8 
1b34:12a2: PUSH word ptr [BP + -0x10] 
1b34:12a5: XOR AX,AX 
1b34:12a7: PUSH AX 
1b34:12a8: PUSH AX 
1b34:12a9: PUSH word ptr [BP + -0x6] 
1b34:12ac: PUSH word ptr [BP + -0x12] 
1b34:12af: PUSH word ptr [BP + -0x16] 
1b34:12b2: PUSH word ptr [BP + -0x18] 
1b34:12b5: PUSH word ptr [BP + -0x20] 
1b34:12b8: PUSH word ptr [BP + -0x22] 
1b34:12bb: PUSH CS 
1b34:12bc: CALL 0x1000:c0b5 
1b34:12bf: ADD SP,0x12 
1b34:12c2: MOV word ptr [BP + -0x6],AX 
1b34:12c5: CALLF 0x1000:68f0 
1b34:12ca: PUSH CS 
1b34:12cb: CALL 0x1000:bfef 
1b34:12ce: CMP word ptr [BP + -0x8],0x1 
1b34:12d2: JNZ 0x1000:c627 
1b34:12d4: MOV word ptr [BP + -0x8],0x2 
1b34:12d9: PUSH word ptr [BP + -0x2] 
1b34:12dc: PUSH word ptr [BP + -0x4] 
1b34:12df: CALLF 0x1000:dbb4 
1b34:12e4: ADD SP,0x4 
1b34:12e7: CALLF 0x2000:5569 
1b34:12ec: CMP word ptr [BP + -0xe],0x0 
1b34:12f0: JZ 0x1000:c67c 
1b34:12f2: MOV AX,word ptr [BP + -0x12] 
1b34:12f5: CMP AX,word ptr [BP + -0xa] 
1b34:12f8: JNZ 0x1000:c67c 
1b34:12fa: LES BX,[0x60dc] 
1b34:12fe: MOV AL,byte ptr ES:[BX] 
1b34:1301: CBW 
1b34:1302: MOV word ptr [BP + -0xc],AX 
1b34:1305: INC word ptr [0x60dc] 
1b34:1309: INC word ptr [0x60dc] 
1b34:130d: CMP word ptr [0x2e10],0x0 
1b34:1312: JZ 0x1000:c664 
1b34:1314: PUSH word ptr [0x5e80] 
1b34:1318: PUSH word ptr [0x5e7e] 
1b34:131c: CALLF 0x1000:fb46 
1b34:1321: ADD SP,0x4 
1b34:1324: DEC word ptr [BP + -0xe] 
1b34:1327: CMP word ptr [BP + -0xe],0x0 
1b34:132b: JZ 0x1000:c67c 
1b34:132d: LES BX,[0x60dc] 
1b34:1331: MOV AL,byte ptr ES:[BX] 
1b34:1334: CBW 
1b34:1335: MOV word ptr [BP + -0xa],AX 
1b34:1338: INC word ptr [0x60dc] 
1b34:133c: CALLF 0x1000:6ec4 
1b34:1341: MOV AL,[0x5a06] 
1b34:1344: MOV byte ptr [BP + -0x1d],AL 
1b34:1347: CMP word ptr [BP + -0x6],0x0 
1b34:134b: JZ 0x1000:c690 
1b34:134d: DEC word ptr [BP + -0x12] 
1b34:1350: CMP byte ptr [BP + -0x1d],0x1c 
1b34:1354: JNZ 0x1000:c6ae 
1b34:1356: MOV AX,word ptr [BP + -0x10] 
1b34:1359: MOV word ptr [BP + -0x12],AX 
1b34:135c: MOV AX,word ptr [BP + 0xc] 
1b34:135f: MOV word ptr [BP + -0x14],AX 
1b34:1362: CMP word ptr [0x3d50],0x0 
1b34:1367: JZ 0x1000:c6ae 
1b34:1369: CALLF 0x1000:888f 
1b34:136e: CMP byte ptr [BP + -0x1d],0x1 
1b34:1372: JNZ 0x1000:c6b9 
1b34:1374: CALLF 0x1000:dd34 
1b34:1379: INC word ptr [BP + -0x12] 
1b34:137c: MOV AX,word ptr [BP + -0x12] 
1b34:137f: CMP AX,word ptr [BP + -0x10] 
1b34:1382: JGE 0x1000:c6c7 
1b34:1384: JMP 0x1000:c5ca 
1b34:1387: INC word ptr [BP + -0x14] 
1b34:138a: MOV AX,word ptr [BP + -0x14] 
1b34:138d: CMP AX,word ptr [BP + 0xc] 
1b34:1390: JGE 0x1000:c6d5 
1b34:1392: JMP 0x1000:c58d 
1b34:1395: PUSH word ptr [BP + -0x20] 
1b34:1398: PUSH word ptr [BP + -0x22] 
1b34:139b: CALLF 0x2000:3957 
1b34:13a0: ADD SP,0x4 
1b34:13a3: CMP word ptr [BP + -0x8],0x0 
1b34:13a7: JZ 0x1000:c6f9 
1b34:13a9: PUSH word ptr [0x5e60] 
1b34:13ad: PUSH word ptr [0x5e5e] 
1b34:13b1: CALLF 0x1000:dbb4 
1b34:13b6: ADD SP,0x4 
1b34:13b9: CMP word ptr [0x3d50],0x0 
1b34:13be: JZ 0x1000:c704 
1b34:13c0: PUSH CS 
1b34:13c1: CALL 0x1000:babc 
1b34:13c4: CALLF 0x1000:c887 
1b34:13c9: PUSH word ptr [0x59f2] 
1b34:13cd: PUSH word ptr [0x59f0] 
1b34:13d1: PUSH word ptr [0x5e84] 
1b34:13d5: PUSH word ptr [0x5e82] 
1b34:13d9: CALLF 0x2000:4cbe 
1b34:13de: ADD SP,0x8 
1b34:13e1: MOV SP,BP 
1b34:13e3: POP BP 
1b34:13e4: RETF 
