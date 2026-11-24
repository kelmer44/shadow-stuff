1b34:03ab: PUSH BP 
1b34:03ac: MOV BP,SP 
1b34:03ae: LES BX,[BP + 0x6] 
1b34:03b1: INC word ptr [BP + 0x6] 
1b34:03b4: CMP byte ptr ES:[BX],0x0 
1b34:03b8: JNZ 0x1000:b6ee 
1b34:03ba: MOV DX,word ptr [BP + 0x8] 
1b34:03bd: MOV AX,word ptr [BP + 0x6] 
1b34:03c0: POP BP 
1b34:03c1: RETF 
