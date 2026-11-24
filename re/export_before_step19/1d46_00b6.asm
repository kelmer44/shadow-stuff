1d46:00b6: PUSH BP 
1d46:00b7: MOV BP,SP 
1d46:00b9: PUSH SI 
1d46:00ba: PUSH DI 
1d46:00bb: MOV DI,word ptr [BP + 0x8] 
1d46:00be: MOV SI,word ptr [BP + 0x6] 
1d46:00c1: MOV AX,word ptr [BP + 0xc] 
1d46:00c4: INC AX 
1d46:00c5: SUB AX,DI 
1d46:00c7: PUSH AX 
1d46:00c8: MOV AX,word ptr [BP + 0xa] 
1d46:00cb: INC AX 
1d46:00cc: SUB AX,SI 
1d46:00ce: PUSH AX 
1d46:00cf: PUSH DI 
1d46:00d0: PUSH SI 
1d46:00d1: PUSH word ptr [0x59f6] 
1d46:00d5: PUSH word ptr [0x59f4] 
1d46:00d9: PUSH DI 
1d46:00da: PUSH SI 
1d46:00db: PUSH word ptr [0x59f2] 
1d46:00df: PUSH word ptr [0x59f0] 
1d46:00e3: CALLF 0x2000:4d08 
1d46:00e8: ADD SP,0x14 
1d46:00eb: POP DI 
1d46:00ec: POP SI 
1d46:00ed: POP BP 
1d46:00ee: RETF 
