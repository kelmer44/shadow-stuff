18dd:07c9: PUSH BP 
18dd:07ca: MOV BP,SP 
18dd:07cc: SUB SP,0x4 
18dd:07cf: PUSH CS 
18dd:07d0: CALL 0x1000:904f 
18dd:07d3: PUSH CS 
18dd:07d4: CALL 0x1000:8ffa 
18dd:07d7: MOV AH,0x0 
18dd:07d9: MOV word ptr [BP + -0x4],AX 
18dd:07dc: PUSH CS 
18dd:07dd: CALL 0x1000:8ffa 
18dd:07e0: MOV AH,0x0 
18dd:07e2: MOV word ptr [BP + -0x2],AX 
18dd:07e5: CALLF 0x1000:fbc5 
18dd:07ea: OR AX,AX 
18dd:07ec: JNZ 0x1000:961a 
18dd:07ee: MOV AX,[0x420c] 
18dd:07f1: CMP AX,word ptr [BP + -0x4] 
18dd:07f4: JZ 0x1000:95fb 
18dd:07f6: MOV AX,0x3 
18dd:07f9: PUSH AX 
18dd:07fa: MOV AX,0x2 
18dd:07fd: PUSH AX 
18dd:07fe: MOV AX,0x1 
18dd:0801: PUSH AX 
18dd:0802: XOR AX,AX 
18dd:0804: PUSH AX 
18dd:0805: CALLF 0x1000:f04b 
18dd:080a: ADD SP,0x8 
18dd:080d: PUSH word ptr [0x5e80] 
18dd:0811: PUSH word ptr [0x5e7e] 
18dd:0815: PUSH word ptr [BP + -0x4] 
18dd:0818: PUSH DS 
18dd:0819: MOV AX,0x458a 
18dd:081c: PUSH AX 
18dd:081d: CALLF 0x2000:436c 
18dd:0822: ADD SP,0xa 
18dd:0825: MOV AX,word ptr [BP + -0x4] 
18dd:0828: MOV [0x420c],AX 
18dd:082b: CMP word ptr [0x2e10],0x0 
18dd:0830: JZ 0x1000:961a 
18dd:0832: MOV byte ptr [0x4366],0x1 
18dd:0837: PUSH word ptr [BP + -0x2] 
18dd:083a: PUSH word ptr [0x5e80] 
18dd:083e: PUSH word ptr [0x5e7e] 
18dd:0842: CALLF 0x1000:fb62 
18dd:0847: ADD SP,0x6 
18dd:084a: MOV SP,BP 
18dd:084c: POP BP 
18dd:084d: RETF 
