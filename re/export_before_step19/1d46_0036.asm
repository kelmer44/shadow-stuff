1d46:0036: PUSH BP 
1d46:0037: MOV BP,SP 
1d46:0039: SUB SP,0x2 
1d46:003c: MOV word ptr [0x2dfe],0x0 
1d46:0042: MOV word ptr [BP + -0x2],0x0 
1d46:0047: JMP 0x1000:d4d3 
1d46:0049: MOV BX,word ptr [BP + -0x2] 
1d46:004c: SHL BX,0x1 
1d46:004e: CMP word ptr [BX + 0x392a],0x0 
1d46:0053: JLE 0x1000:d4b9 
1d46:0055: INC word ptr [0x2dfe] 
1d46:0059: MOV BX,word ptr [BP + -0x2] 
1d46:005c: SHL BX,0x1 
1d46:005e: CMP word ptr [BX + 0x392a],0x2 
1d46:0063: JNZ 0x1000:d4d0 
1d46:0065: MOV BX,word ptr [BP + -0x2] 
1d46:0068: SHL BX,0x1 
1d46:006a: MOV word ptr [BX + 0x392a],0x1 
1d46:0070: INC word ptr [BP + -0x2] 
1d46:0073: CMP word ptr [BP + -0x2],0x100 
1d46:0078: JL 0x1000:d4a9 
1d46:007a: MOV SP,BP 
1d46:007c: POP BP 
1d46:007d: RETF 
