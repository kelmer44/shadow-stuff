168f:0045: PUSH BP 
168f:0046: MOV BP,SP 
168f:0048: SUB SP,0x6 
168f:004b: MOV word ptr [BP + -0x4],DS 
168f:004e: MOV word ptr [BP + -0x6],0x3286 
168f:0053: MOV word ptr [BP + -0x2],0x0 
168f:0058: JMP 0x1000:696c 
168f:005a: LES BX,[BP + -0x6] 
168f:005d: MOV AL,byte ptr ES:[BX] 
168f:0060: CBW 
168f:0061: CMP AX,word ptr [BP + 0x6] 
168f:0064: JNZ 0x1000:6965 
168f:0066: MOV AL,byte ptr ES:[BX + 0x1] 
168f:006a: CBW 
168f:006b: CMP AX,word ptr [BP + 0x8] 
168f:006e: JNZ 0x1000:6965 
168f:0070: MOV AX,word ptr [BP + -0x2] 
168f:0073: JMP 0x1000:6975 
168f:0075: ADD word ptr [BP + -0x6],0x6 
168f:0079: INC word ptr [BP + -0x2] 
168f:007c: CMP word ptr [BP + -0x2],0x14 
168f:0080: JL 0x1000:694a 
168f:0082: MOV AX,0xffff 
168f:0085: MOV SP,BP 
168f:0087: POP BP 
168f:0088: RETF 
