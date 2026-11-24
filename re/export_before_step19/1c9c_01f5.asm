1c9c:01f5: PUSH BP 
1c9c:01f6: MOV BP,SP 
1c9c:01f8: SUB SP,0xe 
1c9c:01fb: MOV AX,0x32 
1c9c:01fe: PUSH AX 
1c9c:01ff: XOR AX,AX 
1c9c:0201: PUSH AX 
1c9c:0202: PUSH SS 
1c9c:0203: LEA AX,[BP + -0x8] 
1c9c:0206: PUSH AX 
1c9c:0207: PUSH CS 
1c9c:0208: CALL 0x1000:ca0b 
1c9c:020b: ADD SP,0x8 
1c9c:020e: PUSH SS 
1c9c:020f: LEA AX,[BP + -0x8] 
1c9c:0212: PUSH AX 
1c9c:0213: CALLF 0x1000:d1d2 
1c9c:0218: ADD SP,0x4 
1c9c:021b: MOV word ptr [BP + -0xa],AX 
1c9c:021e: OR AX,AX 
1c9c:0220: JZ 0x1000:cc57 
1c9c:0222: AND word ptr [BP + -0xa],0xff 
1c9c:0227: MOV BX,word ptr [BP + -0xa] 
1c9c:022a: SHL BX,0x1 
1c9c:022c: SHL BX,0x1 
1c9c:022e: SHL BX,0x1 
1c9c:0230: ADD BX,0x32fe 
1c9c:0234: MOV AX,DS 
1c9c:0236: MOV ES,AX 
1c9c:0238: MOV word ptr [BP + -0xc],ES 
1c9c:023b: MOV word ptr [BP + -0xe],BX 
1c9c:023e: CMP byte ptr ES:[BX + 0x3],0x0 
1c9c:0243: JNZ 0x1000:cc40 
1c9c:0245: MOV BX,word ptr ES:[BX] 
1c9c:0248: SHL BX,0x1 
1c9c:024a: MOV word ptr [BX + 0x392a],0x1 
1c9c:0250: MOV BX,word ptr [BP + -0xe] 
1c9c:0253: MOV AX,word ptr ES:[BX] 
1c9c:0256: MOV [0x4210],AX 
1c9c:0259: MOV BX,word ptr [BP + -0xe] 
1c9c:025c: MOV byte ptr ES:[BX + 0x2],0x0 
1c9c:0261: PUSH word ptr [0x60ca] 
1c9c:0265: PUSH word ptr [0x60c8] 
1c9c:0269: MOV AX,0xa 
1c9c:026c: PUSH AX 
1c9c:026d: MOV BX,word ptr [BP + -0xe] 
1c9c:0270: PUSH word ptr ES:[BX] 
1c9c:0273: PUSH CS 
1c9c:0274: CALL 0x1000:c9cc 
1c9c:0277: ADD SP,0x8 
1c9c:027a: INC word ptr [0x2dfe] 
1c9c:027e: JMP 0x1000:cc57 
1c9c:0280: PUSH word ptr [0x60d2] 
1c9c:0284: PUSH word ptr [0x60d0] 
1c9c:0288: MOV AX,0xa 
1c9c:028b: PUSH AX 
1c9c:028c: MOV AX,0x4 
1c9c:028f: PUSH AX 
1c9c:0290: PUSH CS 
1c9c:0291: CALL 0x1000:c9cc 
1c9c:0294: ADD SP,0x8 
1c9c:0297: MOV SP,BP 
1c9c:0299: POP BP 
1c9c:029a: RETF 
