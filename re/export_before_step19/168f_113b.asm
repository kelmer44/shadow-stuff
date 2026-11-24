168f:113b: PUSH BP 
168f:113c: MOV BP,SP 
168f:113e: SUB SP,0x8 
168f:1141: LES BX,[BP + 0x6] 
168f:1144: MOV AX,word ptr ES:[BX + 0x22] 
168f:1148: AND AX,0x3 
168f:114b: MOV word ptr [BP + -0x4],AX 
168f:114e: MOV AX,word ptr ES:[BX + 0x24] 
168f:1152: SUB AX,word ptr ES:[BX] 
168f:1155: MOV word ptr [BP + -0x8],AX 
168f:1158: MOV AX,word ptr ES:[BX + 0x26] 
168f:115c: SUB AX,word ptr ES:[BX + 0x2] 
168f:1160: MOV word ptr [BP + -0x6],AX 
168f:1163: MOV AX,word ptr ES:[BX + 0x8] 
168f:1167: MOV word ptr [BP + -0x2],AX 
168f:116a: CMP word ptr [BP + -0x4],0x1 
168f:116e: JZ 0x1000:7a7e 
168f:1170: CMP word ptr [BP + -0x4],0x0 
168f:1174: JNZ 0x1000:7a94 
168f:1176: PUSH word ptr [BP + -0x8] 
168f:1179: PUSH CS 
168f:117a: CALL 0x1000:7843 
168f:117d: INC SP 
168f:117e: INC SP 
168f:117f: PUSH AX 
168f:1180: PUSH word ptr [BP + -0x6] 
168f:1183: PUSH CS 
168f:1184: CALL 0x1000:7843 
168f:1187: INC SP 
168f:1188: INC SP 
168f:1189: POP DX 
168f:118a: CMP DX,AX 
168f:118c: JLE 0x1000:7a94 
168f:118e: CMP word ptr [BP + -0x8],0x0 
168f:1192: JLE 0x1000:7a89 
168f:1194: MOV word ptr [BP + -0x2],0x2 
168f:1199: CMP word ptr [BP + -0x8],0x0 
168f:119d: JGE 0x1000:7a94 
168f:119f: MOV word ptr [BP + -0x2],0x4 
168f:11a4: CMP word ptr [BP + -0x4],0x2 
168f:11a8: JZ 0x1000:7ab8 
168f:11aa: CMP word ptr [BP + -0x4],0x0 
168f:11ae: JNZ 0x1000:7ace 
168f:11b0: PUSH word ptr [BP + -0x6] 
168f:11b3: PUSH CS 
168f:11b4: CALL 0x1000:7843 
168f:11b7: INC SP 
168f:11b8: INC SP 
168f:11b9: PUSH AX 
168f:11ba: PUSH word ptr [BP + -0x8] 
168f:11bd: PUSH CS 
168f:11be: CALL 0x1000:7843 
168f:11c1: INC SP 
168f:11c2: INC SP 
168f:11c3: POP DX 
168f:11c4: CMP DX,AX 
168f:11c6: JLE 0x1000:7ace 
168f:11c8: CMP word ptr [BP + -0x6],0x0 
168f:11cc: JLE 0x1000:7ac3 
168f:11ce: MOV word ptr [BP + -0x2],0x3 
168f:11d3: CMP word ptr [BP + -0x6],0x0 
168f:11d7: JGE 0x1000:7ace 
168f:11d9: MOV word ptr [BP + -0x2],0x1 
168f:11de: PUSH word ptr [BP + -0x2] 
168f:11e1: PUSH word ptr [BP + 0x8] 
168f:11e4: PUSH word ptr [BP + 0x6] 
168f:11e7: PUSH CS 
168f:11e8: CALL 0x1000:797c 
168f:11eb: ADD SP,0x6 
168f:11ee: MOV SP,BP 
168f:11f0: POP BP 
168f:11f1: RETF 
