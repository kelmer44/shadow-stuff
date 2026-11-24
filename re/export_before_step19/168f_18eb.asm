168f:18eb: PUSH BP 
168f:18ec: MOV BP,SP 
168f:18ee: LES BX,[BP + 0x6] 
168f:18f1: CMP word ptr ES:[BX + 0x8],0x1 
168f:18f6: JZ 0x1000:81ef 
168f:18f8: CMP word ptr ES:[BX + 0x8],0x3 
168f:18fd: JNZ 0x1000:8219 
168f:18ff: LES BX,[BP + 0x6] 
168f:1902: MOV AX,word ptr ES:[BX + 0x24] 
168f:1906: CMP AX,word ptr [BP + 0xa] 
168f:1909: JLE 0x1000:8203 
168f:190b: LES BX,[BP + 0xe] 
168f:190e: MOV word ptr ES:[BX],0x1 
168f:1913: LES BX,[BP + 0x6] 
168f:1916: MOV AX,word ptr ES:[BX + 0x24] 
168f:191a: CMP AX,word ptr [BP + 0xa] 
168f:191d: JGE 0x1000:8241 
168f:191f: LES BX,[BP + 0xe] 
168f:1922: MOV word ptr ES:[BX],0xffff 
168f:1927: JMP 0x1000:8241 
168f:1929: LES BX,[BP + 0x6] 
168f:192c: MOV AX,word ptr ES:[BX + 0x26] 
168f:1930: CMP AX,word ptr [BP + 0xc] 
168f:1933: JLE 0x1000:822d 
168f:1935: LES BX,[BP + 0x12] 
168f:1938: MOV word ptr ES:[BX],0x1 
168f:193d: LES BX,[BP + 0x6] 
168f:1940: MOV AX,word ptr ES:[BX + 0x26] 
168f:1944: CMP AX,word ptr [BP + 0xc] 
168f:1947: JGE 0x1000:8241 
168f:1949: LES BX,[BP + 0x12] 
168f:194c: MOV word ptr ES:[BX],0xffff 
168f:1951: POP BP 
168f:1952: RETF 
