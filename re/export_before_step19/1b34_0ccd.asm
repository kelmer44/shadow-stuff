1b34:0ccd: PUSH BP 
1b34:0cce: MOV BP,SP 
1b34:0cd0: SUB SP,0x2 
1b34:0cd3: PUSH word ptr [0x59f2] 
1b34:0cd7: PUSH word ptr [0x59f0] 
1b34:0cdb: PUSH word ptr [0x59f6] 
1b34:0cdf: PUSH word ptr [0x59f4] 
1b34:0ce3: CALLF 0x2000:4cbe 
1b34:0ce8: ADD SP,0x8 
1b34:0ceb: MOV word ptr [BP + -0x2],0x0 
1b34:0cf0: JMP 0x1000:c07c 
1b34:0cf2: CMP word ptr [BP + 0x6],-0x1 
1b34:0cf6: JNZ 0x1000:c054 
1b34:0cf8: MOV AX,0x28 
1b34:0cfb: PUSH AX 
1b34:0cfc: CALLF 0x2000:005b 
1b34:0d01: INC SP 
1b34:0d02: INC SP 
1b34:0d03: PUSH word ptr [BP + -0x2] 
1b34:0d06: MOV AX,0x28 
1b34:0d09: PUSH AX 
1b34:0d0a: CALLF 0x2000:00d6 
1b34:0d0f: ADD SP,0x4 
1b34:0d12: JMP 0x1000:c06e 
1b34:0d14: MOV AX,0x28 
1b34:0d17: PUSH AX 
1b34:0d18: CALLF 0x2000:0099 
1b34:0d1d: INC SP 
1b34:0d1e: INC SP 
1b34:0d1f: PUSH word ptr [BP + -0x2] 
1b34:0d22: MOV AX,0x28 
1b34:0d25: PUSH AX 
1b34:0d26: CALLF 0x2000:011d 
1b34:0d2b: ADD SP,0x4 
1b34:0d2e: CALLF 0x2000:5569 
1b34:0d33: CALLF 0x1000:6ec4 
1b34:0d38: ADD word ptr [BP + -0x2],0x28 
1b34:0d3c: CMP word ptr [BP + -0x2],0x140 
1b34:0d41: JL 0x1000:c032 
1b34:0d43: MOV SP,BP 
1b34:0d45: POP BP 
1b34:0d46: RETF 
