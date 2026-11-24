25a8:0039: PUSH BP 
25a8:003a: MOV BP,SP 
25a8:003c: CMP word ptr [0x5aee],0x20 
25a8:0041: JNZ 0x2000:5ac8 
25a8:0043: MOV AX,0x1 
25a8:0046: JMP 0x2000:5ae6 
25a8:0048: MOV DX,word ptr [BP + 0x8] 
25a8:004b: MOV AX,word ptr [BP + 0x6] 
25a8:004e: MOV BX,word ptr [0x5aee] 
25a8:0052: SHL BX,0x1 
25a8:0054: SHL BX,0x1 
25a8:0056: MOV word ptr [BX + 0x6308],DX 
25a8:005a: MOV word ptr [BX + 0x6306],AX 
25a8:005e: INC word ptr [0x5aee] 
25a8:0062: XOR AX,AX 
25a8:0064: JMP 0x2000:5ae6 
25a8:0066: POP BP 
25a8:0067: RETF 
