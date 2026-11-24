18dd:0f62: PUSH BP 
18dd:0f63: MOV BP,SP 
18dd:0f65: SUB SP,0x6 
18dd:0f68: MOV word ptr [BP + -0x4],DS 
18dd:0f6b: MOV word ptr [BP + -0x6],0x32fe 
18dd:0f70: MOV word ptr [BP + -0x2],0x0 
18dd:0f75: JMP 0x1000:9d5f 
18dd:0f77: LES BX,[BP + -0x6] 
18dd:0f7a: CMP byte ptr ES:[BX + 0x2],0x0 
18dd:0f7f: JNZ 0x1000:9d58 
18dd:0f81: MOV DX,word ptr [BP + -0x4] 
18dd:0f84: MOV AX,BX 
18dd:0f86: JMP 0x1000:9d69 
18dd:0f88: ADD word ptr [BP + -0x6],0x8 
18dd:0f8c: INC word ptr [BP + -0x2] 
18dd:0f8f: CMP word ptr [BP + -0x2],0x14 
18dd:0f93: JL 0x1000:9d47 
18dd:0f95: XOR DX,DX 
18dd:0f97: MOV AX,DX 
18dd:0f99: MOV SP,BP 
18dd:0f9b: POP BP 
18dd:0f9c: RETF 
