25df:0098: PUSH BP 
25df:0099: MOV BP,SP 
25df:009b: MOV CX,word ptr [0x89] 
25df:009f: MOV BX,word ptr [0x87] 
25df:00a3: MOV DX,word ptr [BP + 0x8] 
25df:00a6: MOV AX,word ptr [BP + 0x6] 
25df:00a9: CALLF 0x1000:03f0 
25df:00ae: JC 0x2000:5ec2 
25df:00b0: MOV CX,word ptr [0x91] 
25df:00b4: MOV BX,word ptr [0x8f] 
25df:00b8: MOV DX,word ptr [BP + 0x8] 
25df:00bb: MOV AX,word ptr [BP + 0x6] 
25df:00be: CALLF 0x1000:03f0 
25df:00c3: JA 0x2000:5ec2 
25df:00c5: PUSH word ptr [BP + 0x8] 
25df:00c8: PUSH word ptr [BP + 0x6] 
25df:00cb: CALL 0x2000:5df8 
25df:00ce: OR AX,AX 
25df:00d0: JNZ 0x2000:5ec9 
25df:00d2: MOV AX,0xffff 
25df:00d5: JMP 0x2000:5ecd 
25df:00d9: XOR AX,AX 
25df:00db: JMP 0x2000:5ecd 
25df:00dd: POP BP 
25df:00de: RETF 
