18dd:000b: PUSH BP 
18dd:000c: MOV BP,SP 
18dd:000e: SUB SP,0x8 
18dd:0011: MOV AX,0x3ed 
18dd:0014: PUSH AX 
18dd:0015: PUSH word ptr [BP + 0x8] 
18dd:0018: PUSH word ptr [BP + 0x6] 
18dd:001b: CALLF 0x2000:3181 
18dd:0020: ADD SP,0x6 
18dd:0023: MOV word ptr [BP + -0x2],DX 
18dd:0026: MOV word ptr [BP + -0x4],AX 
18dd:0029: MOV DX,0xffff 
18dd:002c: MOV AX,DX 
18dd:002e: PUSH DX 
18dd:002f: PUSH AX 
18dd:0030: MOV AX,word ptr [BP + 0xa] 
18dd:0033: CWD 
18dd:0034: MOV CL,0x2 
18dd:0036: CALLF 0x1000:0512 
18dd:003b: PUSH DX 
18dd:003c: PUSH AX 
18dd:003d: PUSH word ptr [BP + -0x2] 
18dd:0040: PUSH word ptr [BP + -0x4] 
18dd:0043: CALLF 0x2000:3156 
18dd:0048: ADD SP,0xc 
18dd:004b: XOR DX,DX 
18dd:004d: MOV AX,0x4 
18dd:0050: PUSH DX 
18dd:0051: PUSH AX 
18dd:0052: PUSH SS 
18dd:0053: LEA AX,[BP + -0x8] 
18dd:0056: PUSH AX 
18dd:0057: PUSH word ptr [BP + -0x2] 
18dd:005a: PUSH word ptr [BP + -0x4] 
18dd:005d: CALLF 0x2000:32e1 
18dd:0062: ADD SP,0xc 
18dd:0065: MOV DX,0xffff 
18dd:0068: MOV AX,DX 
18dd:006a: PUSH DX 
18dd:006b: PUSH AX 
18dd:006c: PUSH word ptr [BP + -0x6] 
18dd:006f: PUSH word ptr [BP + -0x8] 
18dd:0072: PUSH word ptr [BP + -0x2] 
18dd:0075: PUSH word ptr [BP + -0x4] 
18dd:0078: CALLF 0x2000:3156 
18dd:007d: ADD SP,0xc 
18dd:0080: PUSH word ptr [BP + 0x12] 
18dd:0083: PUSH word ptr [BP + 0x10] 
18dd:0086: PUSH word ptr [BP + 0xe] 
18dd:0089: PUSH word ptr [BP + 0xc] 
18dd:008c: PUSH word ptr [BP + -0x2] 
18dd:008f: PUSH word ptr [BP + -0x4] 
18dd:0092: CALLF 0x2000:32e1 
18dd:0097: ADD SP,0xc 
18dd:009a: PUSH word ptr [BP + -0x2] 
18dd:009d: PUSH word ptr [BP + -0x4] 
18dd:00a0: CALLF 0x2000:337d 
18dd:00a5: ADD SP,0x4 
18dd:00a8: MOV SP,BP 
18dd:00aa: POP BP 
18dd:00ab: RETF 
