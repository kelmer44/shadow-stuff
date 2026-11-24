1d54:02a1: PUSH BP 
1d54:02a2: MOV BP,SP 
1d54:02a4: SUB SP,0x6 
1d54:02a7: MOV AX,word ptr [BP + 0x6] 
1d54:02aa: MOV [0x5e62],AX 
1d54:02ad: MOV AX,word ptr [BP + 0x8] 
1d54:02b0: MOV [0x5e64],AX 
1d54:02b3: MOV AX,word ptr [BP + 0xa] 
1d54:02b6: MOV [0x5e68],AX 
1d54:02b9: MOV word ptr [BP + -0x4],DS 
1d54:02bc: MOV word ptr [BP + -0x6],0x5ef2 
1d54:02c1: MOV word ptr [BP + -0x2],0x0 
1d54:02c6: JMP 0x1000:d81e 
1d54:02c8: MOV DX,word ptr [BP + -0x4] 
1d54:02cb: MOV AX,word ptr [BP + -0x6] 
1d54:02ce: ADD word ptr [BP + -0x6],0x8 
1d54:02d2: PUSH DX 
1d54:02d3: PUSH AX 
1d54:02d4: PUSH CS 
1d54:02d5: CALL 0x1000:d783 
1d54:02d8: ADD SP,0x4 
1d54:02db: INC word ptr [BP + -0x2] 
1d54:02de: MOV AX,word ptr [BP + -0x2] 
1d54:02e1: CMP AX,word ptr [0x5e68] 
1d54:02e5: JL 0x1000:d808 
1d54:02e7: MOV AX,word ptr [BP + 0xc] 
1d54:02ea: MOV [0x60ac],AX 
1d54:02ed: MOV SP,BP 
1d54:02ef: POP BP 
1d54:02f0: RETF 
