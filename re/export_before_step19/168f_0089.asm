168f:0089: PUSH BP 
168f:008a: MOV BP,SP 
168f:008c: SUB SP,0x6 
168f:008f: MOV word ptr [BP + -0x4],DS 
168f:0092: MOV word ptr [BP + -0x6],0x2e54 
168f:0097: MOV word ptr [BP + -0x2],0x0 
168f:009c: JMP 0x1000:69ad 
168f:009e: LES BX,[BP + -0x6] 
168f:00a1: MOV AL,byte ptr ES:[BX + 0xb] 
168f:00a5: CMP AL,byte ptr [BP + 0x6] 
168f:00a8: JNZ 0x1000:69a6 
168f:00aa: CMP word ptr ES:[BX + 0x1a],0x0 
168f:00af: JZ 0x1000:69a6 
168f:00b1: MOV AX,0x1 
168f:00b4: JMP 0x1000:69b5 
168f:00b6: ADD word ptr [BP + -0x6],0x34 
168f:00ba: INC word ptr [BP + -0x2] 
168f:00bd: CMP word ptr [BP + -0x2],0xb 
168f:00c1: JL 0x1000:698e 
168f:00c3: XOR AX,AX 
168f:00c5: MOV SP,BP 
168f:00c7: POP BP 
168f:00c8: RETF 
