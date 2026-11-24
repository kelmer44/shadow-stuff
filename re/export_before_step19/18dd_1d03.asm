18dd:1d03: PUSH BP 
18dd:1d04: MOV BP,SP 
18dd:1d06: SUB SP,0x8 
18dd:1d09: MOV AX,word ptr [BP + 0x6] 
18dd:1d0c: SHL AX,0x1 
18dd:1d0e: SHL AX,0x1 
18dd:1d10: LES BX,[BP + 0x8] 
18dd:1d13: ADD BX,AX 
18dd:1d15: MOV DX,word ptr ES:[BX + 0x2] 
18dd:1d19: MOV AX,word ptr ES:[BX] 
18dd:1d1c: MOV word ptr [BP + -0x2],DX 
18dd:1d1f: MOV word ptr [BP + -0x4],AX 
18dd:1d22: MOV BX,word ptr [BP + 0x8] 
18dd:1d25: MOV word ptr [BP + -0x6],ES 
18dd:1d28: MOV word ptr [BP + -0x8],BX 
18dd:1d2b: MOV DX,word ptr [BP + -0x6] 
18dd:1d2e: MOV AX,BX 
18dd:1d30: MOV CX,word ptr [BP + -0x2] 
18dd:1d33: MOV BX,word ptr [BP + -0x4] 
18dd:1d36: CALLF 0x1000:0395 
18dd:1d3b: XOR CX,CX 
18dd:1d3d: MOV BX,0x1 
18dd:1d40: CALLF 0x1000:0395 
18dd:1d45: MOV SP,BP 
18dd:1d47: POP BP 
18dd:1d48: RETF 
