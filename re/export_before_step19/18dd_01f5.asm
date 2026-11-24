18dd:01f5: XOR DX,DX 
18dd:01f7: MOV AX,0xbb8 
18dd:01fa: PUSH DX 
18dd:01fb: PUSH AX 
18dd:01fc: PUSH word ptr [0x4218] 
18dd:0200: PUSH word ptr [0x4216] 
18dd:0204: PUSH word ptr [0x2df8] 
18dd:0208: PUSH word ptr [0x4238] 
18dd:020c: PUSH word ptr [0x4236] 
18dd:0210: PUSH CS 
18dd:0211: CALL 0x1000:8ddb 
18dd:0214: ADD SP,0xe 
18dd:0217: CMP word ptr [0x3d30],0x0 
18dd:021c: JNZ 0x1000:8ff4 
18dd:021e: PUSH CS 
18dd:021f: CALL 0x1000:8f7c 
18dd:0222: JMP 0x1000:8ff9 
18dd:0224: CALLF 0x1000:e12d 
18dd:0229: RETF 
