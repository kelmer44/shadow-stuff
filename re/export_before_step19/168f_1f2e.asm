168f:1f2e: PUSH BP 
168f:1f2f: MOV BP,SP 
168f:1f31: SUB SP,0x6 
168f:1f34: MOV word ptr [BP + -0x4],DS 
168f:1f37: MOV word ptr [BP + -0x6],0x2e54 
168f:1f3c: MOV word ptr [BP + -0x2],0x0 
168f:1f41: JMP 0x1000:8859 
168f:1f43: LES BX,[BP + -0x6] 
168f:1f46: CMP word ptr ES:[BX + 0x1a],0x0 
168f:1f4b: JZ 0x1000:8852 
168f:1f4d: CMP byte ptr ES:[BX + 0x32],0x0 
168f:1f52: JZ 0x1000:8852 
168f:1f54: PUSH word ptr [BP + -0x2] 
168f:1f57: PUSH word ptr ES:[BX + 0x2] 
168f:1f5b: PUSH CS 
168f:1f5c: CALL 0x1000:71b6 
168f:1f5f: ADD SP,0x4 
168f:1f62: ADD word ptr [BP + -0x6],0x34 
168f:1f66: INC word ptr [BP + -0x2] 
168f:1f69: CMP word ptr [BP + -0x2],0xb 
168f:1f6d: JL 0x1000:8833 
168f:1f6f: MOV SP,BP 
168f:1f71: POP BP 
168f:1f72: RETF 
