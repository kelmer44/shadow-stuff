1c9c:0130: PUSH BP 
1c9c:0131: MOV BP,SP 
1c9c:0133: SUB SP,0x12 
1c9c:0136: MOV word ptr [0x3d40],0x0 
1c9c:013c: CMP word ptr [0x2e28],0xf 
1c9c:0141: JNZ 0x1000:cb06 
1c9c:0143: JMP 0x1000:cbb1 
1c9c:0146: MOV AX,0x32 
1c9c:0149: PUSH AX 
1c9c:014a: XOR AX,AX 
1c9c:014c: PUSH AX 
1c9c:014d: PUSH SS 
1c9c:014e: LEA AX,[BP + -0xc] 
1c9c:0151: PUSH AX 
1c9c:0152: PUSH CS 
1c9c:0153: CALL 0x1000:ca0b 
1c9c:0156: ADD SP,0x8 
1c9c:0159: PUSH SS 
1c9c:015a: LEA AX,[BP + -0xc] 
1c9c:015d: PUSH AX 
1c9c:015e: CALLF 0x1000:d1d2 
1c9c:0163: ADD SP,0x4 
1c9c:0166: MOV word ptr [BP + -0xe],AX 
1c9c:0169: OR AX,AX 
1c9c:016b: JNZ 0x1000:cb30 
1c9c:016d: JMP 0x1000:cbb1 
1c9c:0170: MOV word ptr [0x3d40],0x1 
1c9c:0176: AND word ptr [BP + -0xe],0xff 
1c9c:017b: MOV BX,word ptr [BP + -0xe] 
1c9c:017e: SHL BX,0x1 
1c9c:0180: SHL BX,0x1 
1c9c:0182: SHL BX,0x1 
1c9c:0184: ADD BX,0x32fe 
1c9c:0188: MOV AX,DS 
1c9c:018a: MOV ES,AX 
1c9c:018c: MOV word ptr [BP + -0x10],ES 
1c9c:018f: MOV word ptr [BP + -0x12],BX 
1c9c:0192: MOV AX,[0x2e5c] 
1c9c:0195: MOV [0x5e90],AX 
1c9c:0198: MOV AX,word ptr ES:[BX + 0x4] 
1c9c:019c: MOV [0x5eec],AX 
1c9c:019f: MOV AX,word ptr ES:[BX + 0x6] 
1c9c:01a3: ADD AX,0xfffa 
1c9c:01a6: MOV [0x6082],AX 
1c9c:01a9: CMP byte ptr ES:[BX + 0x3],0x0 
1c9c:01ae: JNZ 0x1000:cb7c 
1c9c:01b0: LES BX,[0x60c8] 
1c9c:01b4: MOV word ptr [BP + -0x2],ES 
1c9c:01b7: MOV word ptr [BP + -0x4],BX 
1c9c:01ba: JMP 0x1000:cb86 
1c9c:01bc: LES BX,[0x60a2] 
1c9c:01c0: MOV word ptr [BP + -0x2],ES 
1c9c:01c3: MOV word ptr [BP + -0x4],BX 
1c9c:01c6: CMP word ptr [BP + 0x6],0x0 
1c9c:01ca: JZ 0x1000:cbb1 
1c9c:01cc: CMP word ptr [0x3d54],0x0 
1c9c:01d1: JZ 0x1000:cb9a 
1c9c:01d3: CMP word ptr [0x3d50],0x0 
1c9c:01d8: JNZ 0x1000:cbb1 
1c9c:01da: PUSH word ptr [BP + -0x2] 
1c9c:01dd: PUSH word ptr [BP + -0x4] 
1c9c:01e0: MOV AX,0x14 
1c9c:01e3: PUSH AX 
1c9c:01e4: LES BX,[BP + -0x12] 
1c9c:01e7: PUSH word ptr ES:[BX] 
1c9c:01ea: PUSH CS 
1c9c:01eb: CALL 0x1000:c9cc 
1c9c:01ee: ADD SP,0x8 
1c9c:01f1: MOV SP,BP 
1c9c:01f3: POP BP 
1c9c:01f4: RETF 
