25df:00df: PUSH BP 
25df:00e0: MOV BP,SP 
25df:00e2: SUB SP,0x8 
25df:00e5: MOV DX,word ptr [0x8d] 
25df:00e9: MOV AX,[0x8b] 
25df:00ec: MOV CX,word ptr [BP + 0x8] 
25df:00ef: MOV BX,word ptr [BP + 0x6] 
25df:00f2: CALLF 0x1000:0395 
25df:00f7: MOV word ptr [BP + -0x6],DX 
25df:00fa: MOV word ptr [BP + -0x8],AX 
25df:00fd: MOV CX,word ptr [0x89] 
25df:0101: MOV BX,word ptr [0x87] 
25df:0105: MOV DX,word ptr [BP + -0x6] 
25df:0108: MOV AX,word ptr [BP + -0x8] 
25df:010b: CALLF 0x1000:03f0 
25df:0110: JC 0x2000:5f17 
25df:0112: MOV CX,word ptr [0x91] 
25df:0116: MOV BX,word ptr [0x8f] 
25df:011a: MOV DX,word ptr [BP + -0x6] 
25df:011d: MOV AX,word ptr [BP + -0x8] 
25df:0120: CALLF 0x1000:03f0 
25df:0125: JBE 0x2000:5f1f 
25df:0127: MOV DX,0xffff 
25df:012a: MOV AX,0xffff 
25df:012d: JMP 0x2000:5f46 
25df:012f: LES BX,[0x8b] 
25df:0133: MOV word ptr [BP + -0x2],ES 
25df:0136: MOV word ptr [BP + -0x4],BX 
25df:0139: PUSH word ptr [BP + -0x6] 
25df:013c: PUSH word ptr [BP + -0x8] 
25df:013f: CALL 0x2000:5df8 
25df:0142: OR AX,AX 
25df:0144: JNZ 0x2000:5f3e 
25df:0146: MOV DX,0xffff 
25df:0149: MOV AX,0xffff 
25df:014c: JMP 0x2000:5f46 
25df:014e: MOV DX,word ptr [BP + -0x2] 
25df:0151: MOV AX,word ptr [BP + -0x4] 
25df:0154: JMP 0x2000:5f46 
25df:0156: MOV SP,BP 
25df:0158: POP BP 
25df:0159: RETF 
