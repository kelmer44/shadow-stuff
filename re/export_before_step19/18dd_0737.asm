18dd:0737: PUSH BP 
18dd:0738: MOV BP,SP 
18dd:073a: SUB SP,0x2 
18dd:073d: PUSH CS 
18dd:073e: CALL 0x1000:904f 
18dd:0741: PUSH CS 
18dd:0742: CALL 0x1000:8ffa 
18dd:0745: MOV AH,0x0 
18dd:0747: MOV word ptr [BP + -0x2],AX 
18dd:074a: CMP AX,0xff 
18dd:074d: JNZ 0x1000:952c 
18dd:074f: CALLF 0x1000:fb8c 
18dd:0754: MOV word ptr [0x420c],0xffff 
18dd:075a: JMP 0x1000:9595 
18dd:075c: CALLF 0x1000:fbc5 
18dd:0761: OR AX,AX 
18dd:0763: JNZ 0x1000:9595 
18dd:0765: CMP byte ptr [0x4626],0x0 
18dd:076a: JNZ 0x1000:9595 
18dd:076c: MOV AX,[0x420c] 
18dd:076f: CMP AX,word ptr [BP + -0x2] 
18dd:0772: JZ 0x1000:9579 
18dd:0774: MOV AX,0x3 
18dd:0777: PUSH AX 
18dd:0778: MOV AX,0x2 
18dd:077b: PUSH AX 
18dd:077c: MOV AX,0x1 
18dd:077f: PUSH AX 
18dd:0780: XOR AX,AX 
18dd:0782: PUSH AX 
18dd:0783: CALLF 0x1000:f04b 
18dd:0788: ADD SP,0x8 
18dd:078b: PUSH word ptr [0x5e80] 
18dd:078f: PUSH word ptr [0x5e7e] 
18dd:0793: PUSH word ptr [BP + -0x2] 
18dd:0796: PUSH DS 
18dd:0797: MOV AX,0x4582 
18dd:079a: PUSH AX 
18dd:079b: CALLF 0x2000:436c 
18dd:07a0: ADD SP,0xa 
18dd:07a3: MOV AX,word ptr [BP + -0x2] 
18dd:07a6: MOV [0x420c],AX 
18dd:07a9: CMP word ptr [0x2e10],0x0 
18dd:07ae: JZ 0x1000:9595 
18dd:07b0: MOV byte ptr [0x4366],0x1 
18dd:07b5: PUSH word ptr [0x5e80] 
18dd:07b9: PUSH word ptr [0x5e7e] 
18dd:07bd: CALLF 0x1000:fb46 
18dd:07c2: ADD SP,0x4 
18dd:07c5: MOV SP,BP 
18dd:07c7: POP BP 
18dd:07c8: RETF 
