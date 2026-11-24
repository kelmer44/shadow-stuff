1cc6:06d0: PUSH BP 
1cc6:06d1: MOV BP,SP 
1cc6:06d3: SUB SP,0xc 
1cc6:06d6: MOV word ptr [BP + -0xc],0x0 
1cc6:06db: MOV word ptr [BP + -0xa],0x0 
1cc6:06e0: MOV AX,word ptr [BP + 0x8] 
1cc6:06e3: SUB AX,word ptr [BP + 0xc] 
1cc6:06e6: MOV word ptr [BP + -0x8],AX 
1cc6:06e9: MOV AX,word ptr [BP + 0xa] 
1cc6:06ec: SUB AX,word ptr [BP + 0xe] 
1cc6:06ef: MOV word ptr [BP + -0x6],AX 
1cc6:06f2: MOV AX,word ptr [BP + 0x8] 
1cc6:06f5: ADD AX,word ptr [BP + 0xc] 
1cc6:06f8: MOV word ptr [BP + -0x4],AX 
1cc6:06fb: MOV AX,word ptr [BP + 0xa] 
1cc6:06fe: MOV word ptr [BP + -0x2],AX 
1cc6:0701: PUSH word ptr [BP + 0x10] 
1cc6:0704: PUSH SS 
1cc6:0705: LEA AX,[BP + -0x8] 
1cc6:0708: PUSH AX 
1cc6:0709: PUSH CS 
1cc6:070a: CALL 0x1000:cf9e 
1cc6:070d: ADD SP,0x6 
1cc6:0710: MOV word ptr [BP + -0xc],AX 
1cc6:0713: OR AX,AX 
1cc6:0715: JZ 0x1000:d392 
1cc6:0717: PUSH word ptr [BP + 0x10] 
1cc6:071a: PUSH SS 
1cc6:071b: LEA AX,[BP + -0x8] 
1cc6:071e: PUSH AX 
1cc6:071f: PUSH CS 
1cc6:0720: CALL 0x1000:d24b 
1cc6:0723: ADD SP,0x6 
1cc6:0726: MOV word ptr [BP + -0xa],AX 
1cc6:0729: OR AX,AX 
1cc6:072b: JZ 0x1000:d3bb 
1cc6:072d: MOV word ptr [BP + -0xc],AX 
1cc6:0730: JMP 0x1000:d3bb 
1cc6:0732: PUSH SS 
1cc6:0733: LEA AX,[BP + -0x8] 
1cc6:0736: PUSH AX 
1cc6:0737: PUSH CS 
1cc6:0738: CALL 0x1000:d117 
1cc6:073b: ADD SP,0x4 
1cc6:073e: MOV word ptr [BP + -0xc],AX 
1cc6:0741: OR AX,AX 
1cc6:0743: JNZ 0x1000:d3bb 
1cc6:0745: PUSH SS 
1cc6:0746: LEA AX,[BP + -0x8] 
1cc6:0749: PUSH AX 
1cc6:074a: PUSH word ptr [BP + 0x6] 
1cc6:074d: PUSH CS 
1cc6:074e: CALL 0x1000:d054 
1cc6:0751: ADD SP,0x6 
1cc6:0754: MOV word ptr [BP + -0xc],AX 
1cc6:0757: OR AX,AX 
1cc6:0759: JZ 0x1000:d3c0 
1cc6:075b: MOV AX,word ptr [BP + -0xc] 
1cc6:075e: JMP 0x1000:d3c2 
1cc6:0760: XOR AX,AX 
1cc6:0762: MOV SP,BP 
1cc6:0764: POP BP 
1cc6:0765: RETF 
