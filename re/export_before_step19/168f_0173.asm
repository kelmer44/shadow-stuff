168f:0173: PUSH BP 
168f:0174: MOV BP,SP 
168f:0176: SUB SP,0x6 
168f:0179: LES BX,[BP + 0x6] 
168f:017c: MOV AL,byte ptr ES:[BX + 0xb] 
168f:0180: MOV byte ptr [BP + -0x1],AL 
168f:0183: CMP byte ptr [BP + -0x1],0xff 
168f:0187: JZ 0x1000:6ade 
168f:0189: MOV AL,byte ptr [BP + -0x1] 
168f:018c: CBW 
168f:018d: MOV DX,0x6 
168f:0190: MUL DX 
168f:0192: MOV BX,AX 
168f:0194: ADD BX,0x3286 
168f:0198: MOV AX,DS 
168f:019a: MOV ES,AX 
168f:019c: MOV word ptr [BP + -0x4],ES 
168f:019f: MOV word ptr [BP + -0x6],BX 
168f:01a2: MOV AX,word ptr ES:[BX + 0x2] 
168f:01a6: OR AX,word ptr ES:[BX + 0x4] 
168f:01aa: JZ 0x1000:6ade 
168f:01ac: CMP byte ptr ES:[BX],0x0 
168f:01b0: JNZ 0x1000:6ade 
168f:01b2: MOV AL,byte ptr [BP + -0x1] 
168f:01b5: CBW 
168f:01b6: PUSH AX 
168f:01b7: PUSH CS 
168f:01b8: CALL 0x1000:6979 
168f:01bb: INC SP 
168f:01bc: INC SP 
168f:01bd: OR AX,AX 
168f:01bf: JNZ 0x1000:6ade 
168f:01c1: MOV AL,byte ptr [BP + -0x1] 
168f:01c4: CBW 
168f:01c5: PUSH AX 
168f:01c6: PUSH CS 
168f:01c7: CALL 0x1000:69b9 
168f:01ca: INC SP 
168f:01cb: INC SP 
168f:01cc: LES BX,[BP + -0x6] 
168f:01cf: PUSH word ptr ES:[BX + 0x4] 
168f:01d3: PUSH word ptr ES:[BX + 0x2] 
168f:01d7: CALLF 0x2000:3957 
168f:01dc: ADD SP,0x4 
168f:01df: LES BX,[BP + -0x6] 
168f:01e2: MOV word ptr ES:[BX + 0x4],0x0 
168f:01e8: MOV word ptr ES:[BX + 0x2],0x0 
168f:01ee: MOV SP,BP 
168f:01f0: POP BP 
168f:01f1: RETF 
