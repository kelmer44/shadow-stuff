112a:00c0: PUSH BP 
112a:00c1: MOV BP,SP 
112a:00c3: SUB SP,0xa 
112a:00c6: PUSH word ptr [BP + 0x8] 
112a:00c9: PUSH word ptr [BP + 0x6] 
112a:00cc: CALLF 0x2000:541e 
112a:00d1: ADD SP,0x4 
112a:00d4: MOV word ptr [BP + -0xa],AX 
112a:00d7: MOV AX,0x140 
112a:00da: SUB AX,word ptr [BP + -0xa] 
112a:00dd: MOV BX,0x2 
112a:00e0: CWD 
112a:00e1: IDIV BX 
112a:00e3: ADD AX,0xfff6 
112a:00e6: MOV word ptr [BP + -0x8],AX 
112a:00e9: ADD AX,word ptr [BP + -0xa] 
112a:00ec: ADD AX,0x14 
112a:00ef: MOV word ptr [BP + -0x4],AX 
112a:00f2: MOV word ptr [BP + -0x6],0x55 
112a:00f7: MOV word ptr [BP + -0x2],0x73 
112a:00fc: MOV AX,0x15 
112a:00ff: PUSH AX 
112a:0100: PUSH word ptr [BP + -0x6] 
112a:0103: PUSH word ptr [BP + -0x4] 
112a:0106: PUSH word ptr [BP + -0x6] 
112a:0109: PUSH word ptr [BP + -0x8] 
112a:010c: CALLF 0x2000:4d5a 
112a:0111: ADD SP,0xa 
112a:0114: MOV AX,0x15 
112a:0117: PUSH AX 
112a:0118: PUSH word ptr [BP + -0x2] 
112a:011b: PUSH word ptr [BP + -0x8] 
112a:011e: PUSH word ptr [BP + -0x6] 
112a:0121: PUSH word ptr [BP + -0x8] 
112a:0124: CALLF 0x2000:4d5a 
112a:0129: ADD SP,0xa 
112a:012c: MOV AX,0x11 
112a:012f: PUSH AX 
112a:0130: PUSH word ptr [BP + -0x2] 
112a:0133: PUSH word ptr [BP + -0x4] 
112a:0136: PUSH word ptr [BP + -0x6] 
112a:0139: PUSH word ptr [BP + -0x4] 
112a:013c: CALLF 0x2000:4d5a 
112a:0141: ADD SP,0xa 
112a:0144: MOV AX,0x11 
112a:0147: PUSH AX 
112a:0148: PUSH word ptr [BP + -0x2] 
112a:014b: PUSH word ptr [BP + -0x4] 
112a:014e: PUSH word ptr [BP + -0x2] 
112a:0151: PUSH word ptr [BP + -0x8] 
112a:0154: CALLF 0x2000:4d5a 
112a:0159: ADD SP,0xa 
112a:015c: MOV AX,0x13 
112a:015f: PUSH AX 
112a:0160: MOV AX,word ptr [BP + -0x2] 
112a:0163: DEC AX 
112a:0164: PUSH AX 
112a:0165: MOV AX,word ptr [BP + -0x4] 
112a:0168: DEC AX 
112a:0169: PUSH AX 
112a:016a: MOV AX,word ptr [BP + -0x6] 
112a:016d: INC AX 
112a:016e: PUSH AX 
112a:016f: MOV AX,word ptr [BP + -0x8] 
112a:0172: INC AX 
112a:0173: PUSH AX 
112a:0174: CALLF 0x2000:501a 
112a:0179: ADD SP,0xa 
112a:017c: MOV AX,0x78 
112a:017f: PUSH AX 
112a:0180: CALLF 0x1000:b664 
112a:0185: INC SP 
112a:0186: INC SP 
112a:0187: PUSH word ptr [BP + 0x8] 
112a:018a: PUSH word ptr [BP + 0x6] 
112a:018d: PUSH word ptr [0x59f2] 
112a:0191: PUSH word ptr [0x59f0] 
112a:0195: MOV AX,word ptr [BP + -0x6] 
112a:0198: ADD AX,0xb 
112a:019b: PUSH AX 
112a:019c: MOV AX,word ptr [BP + -0x8] 
112a:019f: ADD AX,0xb 
112a:01a2: PUSH AX 
112a:01a3: CALLF 0x2000:52a4 
112a:01a8: ADD SP,0xc 
112a:01ab: MOV AX,0x77 
112a:01ae: PUSH AX 
112a:01af: CALLF 0x1000:b664 
112a:01b4: INC SP 
112a:01b5: INC SP 
112a:01b6: PUSH word ptr [BP + 0x8] 
112a:01b9: PUSH word ptr [BP + 0x6] 
112a:01bc: PUSH word ptr [0x59f2] 
112a:01c0: PUSH word ptr [0x59f0] 
112a:01c4: MOV AX,word ptr [BP + -0x6] 
112a:01c7: ADD AX,0xa 
112a:01ca: PUSH AX 
112a:01cb: MOV AX,word ptr [BP + -0x8] 
112a:01ce: ADD AX,0xa 
112a:01d1: PUSH AX 
112a:01d2: CALLF 0x2000:52a4 
112a:01d7: ADD SP,0xc 
112a:01da: CALLF 0x2000:5569 
112a:01df: PUSH CS 
112a:01e0: CALL 0x1000:12a6 
112a:01e3: CMP byte ptr [0x5a06],0x0 
112a:01e8: JNZ 0x1000:1491 
112a:01ea: CMP word ptr [0x5a0c],0x0 
112a:01ef: JZ 0x1000:1483 
112a:01f1: MOV SP,BP 
112a:01f3: POP BP 
112a:01f4: RETF 
