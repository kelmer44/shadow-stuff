168f:1e9e: PUSH BP 
168f:1e9f: MOV BP,SP 
168f:1ea1: SUB SP,0x8 
168f:1ea4: MOV word ptr [BP + -0x6],DS 
168f:1ea7: MOV word ptr [BP + -0x8],0x2e54 
168f:1eac: MOV word ptr [BP + -0x4],0x0 
168f:1eb1: JMP 0x1000:87da 
168f:1eb3: LES BX,[BP + -0x8] 
168f:1eb6: CMP word ptr ES:[BX + 0x1a],0x0 
168f:1ebb: JZ 0x1000:87d3 
168f:1ebd: PUSH word ptr [BP + -0x4] 
168f:1ec0: PUSH CS 
168f:1ec1: CALL 0x1000:82c5 
168f:1ec4: INC SP 
168f:1ec5: INC SP 
168f:1ec6: MOV word ptr [BP + -0x2],AX 
168f:1ec9: LES BX,[BP + -0x8] 
168f:1ecc: TEST word ptr ES:[BX + 0x22],0x3 
168f:1ed2: JZ 0x1000:87d3 
168f:1ed4: PUSH AX 
168f:1ed5: PUSH word ptr [BP + -0x4] 
168f:1ed8: PUSH word ptr [BP + -0x6] 
168f:1edb: PUSH BX 
168f:1edc: PUSH CS 
168f:1edd: CALL 0x1000:86d3 
168f:1ee0: ADD SP,0x8 
168f:1ee3: ADD word ptr [BP + -0x8],0x34 
168f:1ee7: INC word ptr [BP + -0x4] 
168f:1eea: CMP word ptr [BP + -0x4],0xb 
168f:1eee: JL 0x1000:87a3 
168f:1ef0: MOV SP,BP 
168f:1ef2: POP BP 
168f:1ef3: RETF 
