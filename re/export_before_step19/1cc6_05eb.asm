1cc6:05eb: PUSH BP 
1cc6:05ec: MOV BP,SP 
1cc6:05ee: SUB SP,0x16 
1cc6:05f1: MOV word ptr [BP + -0x2],0x0 
1cc6:05f6: MOV word ptr [BP + -0x14],DS 
1cc6:05f9: MOV word ptr [BP + -0x16],0x3090 
1cc6:05fe: LES BX,[BP + 0x6] 
1cc6:0601: MOV AX,word ptr ES:[BX] 
1cc6:0604: MOV word ptr [BP + -0x10],AX 
1cc6:0607: MOV AX,word ptr ES:[BX + 0x2] 
1cc6:060b: MOV word ptr [BP + -0xe],AX 
1cc6:060e: MOV AX,word ptr ES:[BX + 0x4] 
1cc6:0612: MOV word ptr [BP + -0xc],AX 
1cc6:0615: MOV word ptr [BP + -0x12],0x0 
1cc6:061a: JMP 0x1000:d31e 
1cc6:061d: LES BX,[BP + -0x16] 
1cc6:0620: MOV AL,byte ptr ES:[BX] 
1cc6:0623: CBW 
1cc6:0624: CMP AX,word ptr [BP + 0xa] 
1cc6:0627: JZ 0x1000:d28c 
1cc6:0629: JMP 0x1000:d317 
1cc6:062c: PUSH SS 
1cc6:062d: LEA AX,[BP + -0x4] 
1cc6:0630: PUSH AX 
1cc6:0631: PUSH SS 
1cc6:0632: LEA AX,[BP + -0x6] 
1cc6:0635: PUSH AX 
1cc6:0636: PUSH SS 
1cc6:0637: LEA AX,[BP + -0x8] 
1cc6:063a: PUSH AX 
1cc6:063b: PUSH SS 
1cc6:063c: LEA AX,[BP + -0xa] 
1cc6:063f: PUSH AX 
1cc6:0640: PUSH word ptr [BP + -0x12] 
1cc6:0643: CALLF 0x1000:7fdd 
1cc6:0648: ADD SP,0x12 
1cc6:064b: CMP word ptr [BP + 0xa],0x1 
1cc6:064f: JZ 0x1000:d2b7 
1cc6:0651: CMP word ptr [BP + 0xa],0x3 
1cc6:0655: JNZ 0x1000:d2c9 
1cc6:0657: MOV AX,word ptr [BP + -0x10] 
1cc6:065a: CMP AX,word ptr [BP + -0xa] 
1cc6:065d: JL 0x1000:d309 
1cc6:065f: MOV AX,word ptr [BP + -0xc] 
1cc6:0662: CMP AX,word ptr [BP + -0x6] 
1cc6:0665: JG 0x1000:d309 
1cc6:0667: JMP 0x1000:d304 
1cc6:0669: CMP word ptr [BP + 0xa],0x2 
1cc6:066d: JNZ 0x1000:d2e9 
1cc6:066f: MOV AX,word ptr [BP + -0xe] 
1cc6:0672: CMP AX,word ptr [BP + -0x8] 
1cc6:0675: JL 0x1000:d2e9 
1cc6:0677: CMP AX,word ptr [BP + -0x4] 
1cc6:067a: JG 0x1000:d2e9 
1cc6:067c: MOV AX,word ptr [BP + -0xc] 
1cc6:067f: CMP AX,word ptr [BP + -0xa] 
1cc6:0682: JL 0x1000:d2e9 
1cc6:0684: MOV word ptr [BP + -0x2],0x1 
1cc6:0689: CMP word ptr [BP + 0xa],0x4 
1cc6:068d: JNZ 0x1000:d309 
1cc6:068f: MOV AX,word ptr [BP + -0xe] 
1cc6:0692: CMP AX,word ptr [BP + -0x8] 
1cc6:0695: JL 0x1000:d309 
1cc6:0697: CMP AX,word ptr [BP + -0x4] 
1cc6:069a: JG 0x1000:d309 
1cc6:069c: MOV AX,word ptr [BP + -0x10] 
1cc6:069f: CMP AX,word ptr [BP + -0x6] 
1cc6:06a2: JG 0x1000:d309 
1cc6:06a4: MOV word ptr [BP + -0x2],0x1 
1cc6:06a9: CMP word ptr [BP + -0x2],0x0 
1cc6:06ad: JZ 0x1000:d317 
1cc6:06af: MOV AX,0x400 
1cc6:06b2: OR AX,word ptr [BP + -0x12] 
1cc6:06b5: JMP 0x1000:d32c 
1cc6:06b7: ADD word ptr [BP + -0x16],0x8 
1cc6:06bb: INC word ptr [BP + -0x12] 
1cc6:06be: MOV AX,word ptr [BP + -0x12] 
1cc6:06c1: CMP AX,word ptr [0x2dfc] 
1cc6:06c5: JGE 0x1000:d32a 
1cc6:06c7: JMP 0x1000:d27d 
1cc6:06ca: XOR AX,AX 
1cc6:06cc: MOV SP,BP 
1cc6:06ce: POP BP 
1cc6:06cf: RETF 
