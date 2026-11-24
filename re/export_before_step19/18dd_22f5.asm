18dd:22f5: CMP word ptr [0x3d54],0x0 
18dd:22fa: JNZ 0x1000:b101 
18dd:22fc: LES BX,[0x5e86] 
18dd:2300: AND byte ptr ES:[BX + 0x9],0xef 
18dd:2305: MOV AX,[0x3d56] 
18dd:2308: MOV DX,0xa 
18dd:230b: MUL DX 
18dd:230d: MOV BX,AX 
18dd:230f: ADD BX,0x5e9a 
18dd:2313: MOV AX,DS 
18dd:2315: MOV ES,AX 
18dd:2317: MOV DX,word ptr ES:[BX + 0x8] 
18dd:231b: MOV AX,word ptr ES:[BX + 0x6] 
18dd:231f: LES BX,[0x5e86] 
18dd:2323: MOV word ptr ES:[BX + 0x6],DX 
18dd:2327: MOV word ptr ES:[BX + 0x4],AX 
18dd:232b: PUSH CS 
18dd:232c: CALL 0x1000:9058 
18dd:232f: JMP 0x1000:b107 
18dd:2331: MOV word ptr [0x60c6],0x1 
18dd:2337: RETF 
