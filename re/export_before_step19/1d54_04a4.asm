1d54:04a4: PUSH BP 
1d54:04a5: MOV BP,SP 
1d54:04a7: SUB SP,0x6 
1d54:04aa: MOV word ptr [BP + -0x4],DS 
1d54:04ad: MOV word ptr [BP + -0x6],0x5ef2 
1d54:04b2: MOV word ptr [BP + -0x2],0x0 
1d54:04b7: JMP 0x1000:da19 
1d54:04b9: LES BX,[BP + -0x6] 
1d54:04bc: PUSH word ptr ES:[BX + 0x4] 
1d54:04c0: PUSH word ptr ES:[BX + 0x6] 
1d54:04c4: PUSH word ptr ES:[BX + 0x2] 
1d54:04c8: PUSH word ptr ES:[BX] 
1d54:04cb: PUSH CS 
1d54:04cc: CALL 0x1000:d92e 
1d54:04cf: ADD SP,0x8 
1d54:04d2: ADD word ptr [BP + -0x6],0x8 
1d54:04d6: INC word ptr [BP + -0x2] 
1d54:04d9: MOV AX,word ptr [BP + -0x2] 
1d54:04dc: CMP AX,word ptr [0x3d42] 
1d54:04e0: JL 0x1000:d9f9 
1d54:04e2: MOV word ptr [0x3d42],0x0 
1d54:04e8: MOV AX,[0x3d3c] 
1d54:04eb: ADD word ptr [0x3d3a],AX 
1d54:04ef: CMP word ptr [0x3d3a],0x77 
1d54:04f4: JLE 0x1000:da3c 
1d54:04f6: MOV word ptr [0x3d3c],0xffff 
1d54:04fc: CMP word ptr [0x3d3a],0x70 
1d54:0501: JGE 0x1000:da49 
1d54:0503: MOV word ptr [0x3d3c],0x1 
1d54:0509: MOV SP,BP 
1d54:050b: POP BP 
1d54:050c: RETF 
