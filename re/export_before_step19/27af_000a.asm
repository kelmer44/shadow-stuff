27af:000a: PUSH BP 
27af:000b: MOV BP,SP 
27af:000d: CMP word ptr [BP + 0x8],0x0 
27af:0011: JG 0x2000:7b1a 
27af:0013: JL 0x2000:7b0b 
27af:0015: CMP word ptr [BP + 0x6],0x0 
27af:0019: JNC 0x2000:7b1a 
27af:001b: MOV DX,word ptr [BP + 0x8] 
27af:001e: MOV AX,word ptr [BP + 0x6] 
27af:0021: NEG DX 
27af:0023: NEG AX 
27af:0025: SBB DX,0x0 
27af:0028: JMP 0x2000:7b20 
27af:002a: MOV DX,word ptr [BP + 0x8] 
27af:002d: MOV AX,word ptr [BP + 0x6] 
27af:0030: JMP 0x2000:7b22 
27af:0032: POP BP 
27af:0033: RETF 
