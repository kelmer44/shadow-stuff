168f:1b87: PUSH BP 
168f:1b88: MOV BP,SP 
168f:1b8a: SUB SP,0xa 
168f:1b8d: MOV BX,word ptr [0x2e04] 
168f:1b91: SHL BX,0x1 
168f:1b93: SHL BX,0x1 
168f:1b95: ADD BX,0x41a8 
168f:1b99: MOV AX,DS 
168f:1b9b: MOV ES,AX 
168f:1b9d: MOV word ptr [BP + -0x8],ES 
168f:1ba0: MOV word ptr [BP + -0xa],BX 
168f:1ba3: MOV word ptr [BP + -0x6],0x0 
168f:1ba8: JMP 0x1000:84c4 
168f:1baa: LES BX,[BP + -0xa] 
168f:1bad: MOV AX,word ptr ES:[BX] 
168f:1bb0: MOV word ptr [BP + -0x2],AX 
168f:1bb3: SUB word ptr [BP + -0xa],0x2 
168f:1bb7: MOV BX,word ptr [BP + -0xa] 
168f:1bba: MOV AX,word ptr ES:[BX] 
168f:1bbd: MOV word ptr [BP + -0x4],AX 
168f:1bc0: SUB word ptr [BP + -0xa],0x2 
168f:1bc4: CMP AX,word ptr [BP + 0x6] 
168f:1bc7: JGE 0x1000:84c1 
168f:1bc9: MOV AX,word ptr [BP + -0x2] 
168f:1bcc: CMP AX,word ptr [BP + 0x8] 
168f:1bcf: JGE 0x1000:84cd 
168f:1bd1: INC word ptr [BP + -0x6] 
168f:1bd4: MOV AX,word ptr [BP + -0x6] 
168f:1bd7: CMP AX,word ptr [0x2e04] 
168f:1bdb: JC 0x1000:849a 
168f:1bdd: CMP word ptr [BP + -0x2],0xc7 
168f:1be2: JL 0x1000:84d9 
168f:1be4: MOV word ptr [BP + -0x2],0xbe 
168f:1be9: MOV AX,word ptr [BP + -0x2] 
168f:1bec: MOV SP,BP 
168f:1bee: POP BP 
168f:1bef: RETF 
