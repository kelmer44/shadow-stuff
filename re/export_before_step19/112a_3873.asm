112a:3873: PUSH BP 
112a:3874: MOV BP,SP 
112a:3876: SUB SP,0x2 
112a:3879: MOV BX,word ptr [0x55e] 
112a:387d: SHL BX,0x1 
112a:387f: CMP word ptr [BX + 0x392a],0x1 
112a:3884: JGE 0x1000:4b59 
112a:3886: CMP word ptr [0x55e],0x1 
112a:388b: JLE 0x1000:4b53 
112a:388d: MOV AX,[0x55e] 
112a:3890: DEC AX 
112a:3891: MOV word ptr [BP + -0x2],AX 
112a:3894: JMP 0x1000:4b39 
112a:3896: DEC word ptr [BP + -0x2] 
112a:3899: MOV BX,word ptr [BP + -0x2] 
112a:389c: SHL BX,0x1 
112a:389e: CMP word ptr [BX + 0x392a],0x1 
112a:38a3: JGE 0x1000:4b4b 
112a:38a5: CMP word ptr [BP + -0x2],-0x1 
112a:38a9: JNZ 0x1000:4b36 
112a:38ab: MOV AX,word ptr [BP + -0x2] 
112a:38ae: MOV [0x55e],AX 
112a:38b1: JMP 0x1000:4b59 
112a:38b3: MOV word ptr [0x55e],0xffff 
112a:38b9: CMP word ptr [0x392a],0x2 
112a:38be: JNZ 0x1000:4b6a 
112a:38c0: PUSH CS 
112a:38c1: CALL 0x1000:375d 
112a:38c4: MOV word ptr [0x392a],0x1 
112a:38ca: MOV SP,BP 
112a:38cc: POP BP 
112a:38cd: RETF 
