1dbc:06ab: PUSH BP 
1dbc:06ac: MOV BP,SP 
1dbc:06ae: SUB SP,0x4 
1dbc:06b1: PUSH SI 
1dbc:06b2: MOV SI,word ptr [BP + 0xa] 
1dbc:06b5: MOV word ptr [BP + -0x2],0x5 
1dbc:06ba: MOV word ptr [BP + -0x4],0x0 
1dbc:06bf: JMP 0x1000:e294 
1dbc:06c1: MOV AL,byte ptr [BP + -0x2] 
1dbc:06c4: LES BX,[BP + 0x6] 
1dbc:06c7: XOR byte ptr ES:[BX],AL 
1dbc:06ca: ADD word ptr [BP + -0x2],0x5 
1dbc:06ce: INC word ptr [BP + 0x6] 
1dbc:06d1: INC word ptr [BP + -0x4] 
1dbc:06d4: MOV AX,word ptr [BP + -0x4] 
1dbc:06d7: CMP AX,SI 
1dbc:06d9: JL 0x1000:e281 
1dbc:06db: POP SI 
1dbc:06dc: MOV SP,BP 
1dbc:06de: POP BP 
1dbc:06df: RETF 
