168f:0f68: PUSH BP 
168f:0f69: MOV BP,SP 
168f:0f6b: SUB SP,0x4 
168f:0f6e: LES BX,[BP + 0x6] 
168f:0f71: CMP byte ptr ES:[BX + 0xb],0xff 
168f:0f76: JZ 0x1000:78a7 
168f:0f78: MOV AL,byte ptr ES:[BX + 0xb] 
168f:0f7c: CBW 
168f:0f7d: MOV DX,0x6 
168f:0f80: MUL DX 
168f:0f82: MOV BX,AX 
168f:0f84: ADD BX,0x3286 
168f:0f88: MOV AX,DS 
168f:0f8a: MOV ES,AX 
168f:0f8c: PUSH word ptr ES:[BX + 0x4] 
168f:0f90: PUSH word ptr ES:[BX + 0x2] 
168f:0f94: PUSH word ptr [BP + 0xa] 
168f:0f97: CALLF 0x1000:c09c 
168f:0f9c: ADD SP,0x6 
168f:0f9f: MOV word ptr [BP + -0x2],DX 
168f:0fa2: MOV word ptr [BP + -0x4],AX 
168f:0fa5: LES BX,[BP + -0x4] 
168f:0fa8: MOV AL,byte ptr ES:[BX + 0x1] 
168f:0fac: MOV AH,0x0 
168f:0fae: LES BX,[BP + 0x6] 
168f:0fb1: MOV word ptr ES:[BX + 0x12],AX 
168f:0fb5: JMP 0x1000:78b0 
168f:0fb7: LES BX,[BP + 0x6] 
168f:0fba: MOV word ptr ES:[BX + 0x12],0x0 
168f:0fc0: LES BX,[BP + 0x6] 
168f:0fc3: MOV word ptr ES:[BX + 0xe],0x0 
168f:0fc9: MOV AX,word ptr [BP + 0xa] 
168f:0fcc: MOV word ptr ES:[BX + 0xc],AX 
168f:0fd0: MOV byte ptr ES:[BX + 0x14],0xff 
168f:0fd5: MOV SP,BP 
168f:0fd7: POP BP 
168f:0fd8: RETF 
