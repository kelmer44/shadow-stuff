112a:2788: PUSH BP 
112a:2789: MOV BP,SP 
112a:278b: SUB SP,0x2 
112a:278e: MOV word ptr [BP + -0x2],0x0 
112a:2793: JMP 0x1000:3a4f 
112a:2795: MOV BX,word ptr [BP + -0x2] 
112a:2798: SHL BX,0x1 
112a:279a: CMP word ptr [BX + 0x392a],0x2 
112a:279f: JNZ 0x1000:3a4c 
112a:27a1: MOV BX,word ptr [BP + -0x2] 
112a:27a4: SHL BX,0x1 
112a:27a6: MOV word ptr [BX + 0x392a],0x1 
112a:27ac: INC word ptr [BP + -0x2] 
112a:27af: CMP word ptr [BP + -0x2],0xff 
112a:27b4: JLE 0x1000:3a35 
112a:27b6: CMP word ptr [0x55e],-0x1 
112a:27bb: JZ 0x1000:3a76 
112a:27bd: MOV BX,word ptr [0x55e] 
112a:27c1: SHL BX,0x1 
112a:27c3: CMP word ptr [BX + 0x392a],0x1 
112a:27c8: JNZ 0x1000:3a76 
112a:27ca: MOV BX,word ptr [0x55e] 
112a:27ce: SHL BX,0x1 
112a:27d0: MOV word ptr [BX + 0x392a],0x2 
112a:27d6: MOV SP,BP 
112a:27d8: POP BP 
112a:27d9: RETF 
