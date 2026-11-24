112a:0475: PUSH BP 
112a:0476: MOV BP,SP 
112a:0478: SUB SP,0x6 
112a:047b: MOV word ptr [BP + -0x6],0x89 
112a:0480: MOV word ptr [BP + -0x4],0x41 
112a:0485: MOV word ptr [BP + -0x2],0x17 
112a:048a: PUSH word ptr [0x5db6] 
112a:048e: PUSH word ptr [0x5db4] 
112a:0492: XOR AX,AX 
112a:0494: PUSH AX 
112a:0495: PUSH AX 
112a:0496: MOV AX,0xa 
112a:0499: PUSH AX 
112a:049a: CALLF 0x2000:0c43 
112a:049f: ADD SP,0xa 
112a:04a2: PUSH word ptr [0x5db6] 
112a:04a6: PUSH word ptr [0x5db4] 
112a:04aa: MOV AX,word ptr [BP + 0x6] 
112a:04ad: MUL word ptr [BP + -0x2] 
112a:04b0: ADD AX,word ptr [BP + -0x4] 
112a:04b3: PUSH AX 
112a:04b4: PUSH word ptr [BP + -0x6] 
112a:04b7: MOV AX,0xb 
112a:04ba: PUSH AX 
112a:04bb: CALLF 0x2000:0c43 
112a:04c0: ADD SP,0xa 
112a:04c3: MOV SP,BP 
112a:04c5: POP BP 
112a:04c6: RETF 
