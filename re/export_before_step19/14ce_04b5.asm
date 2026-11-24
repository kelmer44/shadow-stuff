14ce:04b5: PUSH BP 
14ce:04b6: MOV BP,SP 
14ce:04b8: SUB SP,0x4 
14ce:04bb: PUSH word ptr [0x59f2] 
14ce:04bf: PUSH word ptr [0x59f0] 
14ce:04c3: PUSH word ptr [0x5e84] 
14ce:04c7: PUSH word ptr [0x5e82] 
14ce:04cb: CALLF 0x2000:4cbe 
14ce:04d0: ADD SP,0x8 
14ce:04d3: PUSH word ptr [0x5df4] 
14ce:04d7: PUSH word ptr [0x5df2] 
14ce:04db: XOR AX,AX 
14ce:04dd: PUSH AX 
14ce:04de: PUSH AX 
14ce:04df: MOV AX,0x11 
14ce:04e2: PUSH AX 
14ce:04e3: CALLF 0x2000:0c43 
14ce:04e8: ADD SP,0xa 
14ce:04eb: MOV word ptr [BP + -0x4],0x1 
14ce:04f0: JMP 0x1000:51f6 
14ce:04f2: MOV word ptr [BP + -0x2],0x1 
14ce:04f7: JMP 0x1000:51ed 
14ce:04f9: XOR AX,AX 
14ce:04fb: PUSH AX 
14ce:04fc: PUSH AX 
14ce:04fd: PUSH word ptr [BP + -0x2] 
14ce:0500: PUSH word ptr [BP + -0x4] 
14ce:0503: PUSH CS 
14ce:0504: CALL 0x1000:4ce5 
14ce:0507: ADD SP,0x8 
14ce:050a: INC word ptr [BP + -0x2] 
14ce:050d: CMP word ptr [BP + -0x2],0x4 
14ce:0511: JLE 0x1000:51d9 
14ce:0513: INC word ptr [BP + -0x4] 
14ce:0516: CMP word ptr [BP + -0x4],0x4 
14ce:051a: JLE 0x1000:51d2 
14ce:051c: PUSH CS 
14ce:051d: CALL 0x1000:4d35 
14ce:0520: MOV SP,BP 
14ce:0522: POP BP 
14ce:0523: RETF 
