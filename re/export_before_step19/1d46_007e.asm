1d46:007e: PUSH BP 
1d46:007f: MOV BP,SP 
1d46:0081: MOV AX,word ptr [BP + 0xc] 
1d46:0084: INC AX 
1d46:0085: SUB AX,word ptr [BP + 0x8] 
1d46:0088: PUSH AX 
1d46:0089: MOV AX,word ptr [BP + 0xa] 
1d46:008c: INC AX 
1d46:008d: SUB AX,word ptr [BP + 0x6] 
1d46:0090: PUSH AX 
1d46:0091: PUSH word ptr [BP + 0x8] 
1d46:0094: PUSH word ptr [BP + 0x6] 
1d46:0097: PUSH word ptr [0x59f2] 
1d46:009b: PUSH word ptr [0x59f0] 
1d46:009f: PUSH word ptr [BP + 0x8] 
1d46:00a2: PUSH word ptr [BP + 0x6] 
1d46:00a5: PUSH word ptr [0x5e84] 
1d46:00a9: PUSH word ptr [0x5e82] 
1d46:00ad: CALLF 0x2000:4d08 
1d46:00b2: MOV SP,BP 
1d46:00b4: POP BP 
1d46:00b5: RETF 
