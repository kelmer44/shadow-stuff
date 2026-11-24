18dd:2239: LES BX,[0x5e86] 
18dd:223d: CMP word ptr ES:[BX + 0xa],0x0 
18dd:2242: JBE 0x1000:b018 
18dd:2244: DEC word ptr ES:[BX + 0xa] 
18dd:2248: LES BX,[0x5e86] 
18dd:224c: CMP word ptr ES:[BX + 0xa],0x0 
18dd:2251: JNZ 0x1000:b02a 
18dd:2253: AND byte ptr ES:[BX + 0x9],0xfd 
18dd:2258: JMP 0x1000:b030 
18dd:225a: MOV word ptr [0x60c6],0x1 
18dd:2260: RETF 
