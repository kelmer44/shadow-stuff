168f:01f2: PUSH BP 
168f:01f3: MOV BP,SP 
168f:01f5: SUB SP,0x6 
168f:01f8: MOV word ptr [BP + -0x4],DS 
168f:01fb: MOV word ptr [BP + -0x6],0x3286 
168f:0200: MOV word ptr [BP + -0x2],0x0 
168f:0205: JMP 0x1000:6b49 
168f:0207: LES BX,[BP + -0x6] 
168f:020a: MOV AX,word ptr ES:[BX + 0x2] 
168f:020e: OR AX,word ptr ES:[BX + 0x4] 
168f:0212: JZ 0x1000:6b42 
168f:0214: CMP byte ptr ES:[BX],0x0 
168f:0218: JNZ 0x1000:6b42 
168f:021a: PUSH word ptr [BP + -0x2] 
168f:021d: PUSH CS 
168f:021e: CALL 0x1000:6979 
168f:0221: INC SP 
168f:0222: INC SP 
168f:0223: OR AX,AX 
168f:0225: JNZ 0x1000:6b42 
168f:0227: PUSH word ptr [BP + -0x2] 
168f:022a: PUSH CS 
168f:022b: CALL 0x1000:69b9 
168f:022e: INC SP 
168f:022f: INC SP 
168f:0230: LES BX,[BP + -0x6] 
168f:0233: PUSH word ptr ES:[BX + 0x4] 
168f:0237: PUSH word ptr ES:[BX + 0x2] 
168f:023b: CALLF 0x2000:3957 
168f:0240: ADD SP,0x4 
168f:0243: LES BX,[BP + -0x6] 
168f:0246: MOV word ptr ES:[BX + 0x4],0x0 
168f:024c: MOV word ptr ES:[BX + 0x2],0x0 
168f:0252: ADD word ptr [BP + -0x6],0x6 
168f:0256: INC word ptr [BP + -0x2] 
168f:0259: CMP word ptr [BP + -0x2],0x14 
168f:025d: JL 0x1000:6af7 
168f:025f: MOV SP,BP 
168f:0261: POP BP 
168f:0262: RETF 
