168f:09d2: PUSH BP 
168f:09d3: MOV BP,SP 
168f:09d5: SUB SP,0xa 
168f:09d8: LES BX,[BP + 0x6] 
168f:09db: MOV word ptr [BP + -0x8],ES 
168f:09de: MOV word ptr [BP + -0xa],BX 
168f:09e1: MOV byte ptr [BP + -0x1],0x54 
168f:09e5: MOV word ptr [BP + -0x4],0x0 
168f:09ea: MOV word ptr [BP + -0x6],0x0 
168f:09ef: JMP 0x1000:730f 
168f:09f1: MOV AL,byte ptr [BP + -0x1] 
168f:09f4: MOV AH,0x0 
168f:09f6: CWD 
168f:09f7: MOV CX,word ptr [BP + 0x10] 
168f:09fa: MOV BX,word ptr [BP + 0xe] 
168f:09fd: ADD BX,word ptr [BP + -0x6] 
168f:0a00: ADC CX,word ptr [BP + -0x4] 
168f:0a03: ADD BX,0x1 
168f:0a06: ADC CX,0x0 
168f:0a09: CALLF 0x1000:0411 
168f:0a0e: LES BX,[BP + -0xa] 
168f:0a11: SUB byte ptr ES:[BX],AL 
168f:0a14: INC word ptr [BP + -0xa] 
168f:0a17: ADD word ptr [BP + -0x6],0x1 
168f:0a1b: ADC word ptr [BP + -0x4],0x0 
168f:0a1f: MOV DX,word ptr [BP + -0x4] 
168f:0a22: MOV AX,word ptr [BP + -0x6] 
168f:0a25: CMP DX,word ptr [BP + 0xc] 
168f:0a28: JC 0x1000:72e1 
168f:0a2a: JNZ 0x1000:7321 
168f:0a2c: CMP AX,word ptr [BP + 0xa] 
168f:0a2f: JC 0x1000:72e1 
168f:0a31: MOV SP,BP 
168f:0a33: POP BP 
168f:0a34: RETF 
