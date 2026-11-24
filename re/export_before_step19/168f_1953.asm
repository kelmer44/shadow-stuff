168f:1953: PUSH BP 
168f:1954: MOV BP,SP 
168f:1956: LES BX,[BP + 0xc] 
168f:1959: CMP word ptr ES:[BX],0x1 
168f:195d: JL 0x1000:8263 
168f:195f: MOV AL,[0x2e2a] 
168f:1962: CBW 
168f:1963: ADD word ptr ES:[BX],AX 
168f:1966: CMP word ptr ES:[BX],0x1 
168f:196a: JGE 0x1000:827e 
168f:196c: MOV word ptr ES:[BX],0x1 
168f:1971: JMP 0x1000:827e 
168f:1973: LES BX,[BP + 0xc] 
168f:1976: CMP word ptr ES:[BX],-0x1 
168f:197a: JG 0x1000:827e 
168f:197c: MOV AL,[0x2e2a] 
168f:197f: CBW 
168f:1980: SUB word ptr ES:[BX],AX 
168f:1983: CMP word ptr ES:[BX],-0x1 
168f:1987: JLE 0x1000:827e 
168f:1989: MOV word ptr ES:[BX],0xffff 
168f:198e: MOV AX,[0x2df8] 
168f:1991: CMP AX,word ptr [0x2dfa] 
168f:1995: JNZ 0x1000:82c3 
168f:1997: CMP word ptr [BP + 0x6],0x1 
168f:199b: JNZ 0x1000:8296 
168f:199d: MOV AX,[0x2e24] 
168f:19a0: LES BX,[BP + 0x8] 
168f:19a3: ADD word ptr ES:[BX],AX 
168f:19a6: CMP word ptr [BP + 0x6],0x2 
168f:19aa: JNZ 0x1000:82a5 
168f:19ac: MOV AX,[0x2e26] 
168f:19af: LES BX,[BP + 0xc] 
168f:19b2: ADD word ptr ES:[BX],AX 
168f:19b5: CMP word ptr [BP + 0x6],0x3 
168f:19b9: JNZ 0x1000:82b4 
168f:19bb: MOV AX,[0x2e24] 
168f:19be: LES BX,[BP + 0x8] 
168f:19c1: SUB word ptr ES:[BX],AX 
168f:19c4: CMP word ptr [BP + 0x6],0x4 
168f:19c8: JNZ 0x1000:82c3 
168f:19ca: MOV AX,[0x2e26] 
168f:19cd: LES BX,[BP + 0xc] 
168f:19d0: SUB word ptr ES:[BX],AX 
168f:19d3: POP BP 
168f:19d4: RETF 
