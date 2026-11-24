168f:0106: PUSH BP 
168f:0107: MOV BP,SP 
168f:0109: SUB SP,0x6 
168f:010c: MOV word ptr [BP + -0x4],DS 
168f:010f: MOV word ptr [BP + -0x6],0x3286 
168f:0114: MOV word ptr [BP + -0x2],0x0 
168f:0119: JMP 0x1000:6a59 
168f:011b: LES BX,[BP + -0x6] 
168f:011e: MOV AX,word ptr ES:[BX + 0x2] 
168f:0122: OR AX,word ptr ES:[BX + 0x4] 
168f:0126: JZ 0x1000:6a52 
168f:0128: CMP byte ptr ES:[BX],0x0 
168f:012c: JNZ 0x1000:6a52 
168f:012e: MOV AL,[0x2e5f] 
168f:0131: CBW 
168f:0132: CMP AX,word ptr [BP + -0x2] 
168f:0135: JZ 0x1000:6a52 
168f:0137: PUSH word ptr [BP + -0x2] 
168f:013a: PUSH CS 
168f:013b: CALL 0x1000:69b9 
168f:013e: INC SP 
168f:013f: INC SP 
168f:0140: LES BX,[BP + -0x6] 
168f:0143: PUSH word ptr ES:[BX + 0x4] 
168f:0147: PUSH word ptr ES:[BX + 0x2] 
168f:014b: CALLF 0x2000:3957 
168f:0150: ADD SP,0x4 
168f:0153: LES BX,[BP + -0x6] 
168f:0156: MOV word ptr ES:[BX + 0x4],0x0 
168f:015c: MOV word ptr ES:[BX + 0x2],0x0 
168f:0162: ADD word ptr [BP + -0x6],0x6 
168f:0166: INC word ptr [BP + -0x2] 
168f:0169: CMP word ptr [BP + -0x2],0x14 
168f:016d: JL 0x1000:6a0b 
168f:016f: MOV SP,BP 
168f:0171: POP BP 
168f:0172: RETF 
