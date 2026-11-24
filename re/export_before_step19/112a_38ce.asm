112a:38ce: PUSH BP 
112a:38cf: MOV BP,SP 
112a:38d1: SUB SP,0x2 
112a:38d4: MOV word ptr [BP + -0x2],0x0 
112a:38d9: JMP 0x1000:4b89 
112a:38db: MOV BX,word ptr [BP + -0x2] 
112a:38de: SHL BX,0x1 
112a:38e0: MOV word ptr [BX + 0x392a],0x1 
112a:38e6: INC word ptr [BP + -0x2] 
112a:38e9: CMP word ptr [BP + -0x2],0xff 
112a:38ee: JLE 0x1000:4b7b 
112a:38f0: MOV SP,BP 
112a:38f2: POP BP 
112a:38f3: RETF 
