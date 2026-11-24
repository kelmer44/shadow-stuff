168f:038b: PUSH BP 
168f:038c: MOV BP,SP 
168f:038e: SUB SP,0x6 
168f:0391: MOV word ptr [BP + -0x4],DS 
168f:0394: MOV word ptr [BP + -0x6],0x3286 
168f:0399: MOV word ptr [BP + -0x2],0x0 
168f:039e: JMP 0x1000:6ca9 
168f:03a0: LES BX,[BP + -0x6] 
168f:03a3: MOV AX,word ptr ES:[BX + 0x2] 
168f:03a7: OR AX,word ptr ES:[BX + 0x4] 
168f:03ab: JNZ 0x1000:6ca2 
168f:03ad: MOV AX,word ptr [BP + -0x2] 
168f:03b0: JMP 0x1000:6cb2 
168f:03b2: ADD word ptr [BP + -0x6],0x6 
168f:03b6: INC word ptr [BP + -0x2] 
168f:03b9: CMP word ptr [BP + -0x2],0x14 
168f:03bd: JL 0x1000:6c90 
168f:03bf: MOV AX,0xffff 
168f:03c2: MOV SP,BP 
168f:03c4: POP BP 
168f:03c5: RETF 
