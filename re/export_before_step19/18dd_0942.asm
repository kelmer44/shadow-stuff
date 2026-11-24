18dd:0942: PUSH BP 
18dd:0943: MOV BP,SP 
18dd:0945: SUB SP,0x2 
18dd:0948: MOV AX,0x100 
18dd:094b: PUSH AX 
18dd:094c: XOR AX,AX 
18dd:094e: PUSH AX 
18dd:094f: PUSH word ptr [0x5e60] 
18dd:0953: PUSH word ptr [0x5e5e] 
18dd:0957: PUSH word ptr [0x5e78] 
18dd:095b: PUSH word ptr [0x5e76] 
18dd:095f: CALLF 0x2000:073e 
18dd:0964: ADD SP,0xc 
18dd:0967: PUSH word ptr [0x5e60] 
18dd:096b: PUSH word ptr [0x5e5e] 
18dd:096f: CALLF 0x1000:dbb4 
18dd:0974: ADD SP,0x4 
18dd:0977: PUSH word ptr [0x59f6] 
18dd:097b: PUSH word ptr [0x59f4] 
18dd:097f: PUSH word ptr [0x59f2] 
18dd:0983: PUSH word ptr [0x59f0] 
18dd:0987: CALLF 0x2000:4cbe 
18dd:098c: ADD SP,0x8 
18dd:098f: MOV word ptr [BP + -0x2],0x0 
18dd:0994: JMP 0x1000:979b 
18dd:0996: MOV AX,0x100 
18dd:0999: PUSH AX 
18dd:099a: PUSH word ptr [BP + -0x2] 
18dd:099d: PUSH word ptr [0x5e60] 
18dd:09a1: PUSH word ptr [0x5e5e] 
18dd:09a5: PUSH word ptr [0x5e78] 
18dd:09a9: PUSH word ptr [0x5e76] 
18dd:09ad: CALLF 0x2000:073e 
18dd:09b2: ADD SP,0xc 
18dd:09b5: PUSH word ptr [0x5e60] 
18dd:09b9: PUSH word ptr [0x5e5e] 
18dd:09bd: CALLF 0x1000:dbb4 
18dd:09c2: ADD SP,0x4 
18dd:09c5: MOV AX,[0x6096] 
18dd:09c8: ADD word ptr [BP + -0x2],AX 
18dd:09cb: CMP word ptr [BP + -0x2],0xff 
18dd:09d0: JL 0x1000:9766 
18dd:09d2: MOV AX,0x100 
18dd:09d5: PUSH AX 
18dd:09d6: MOV AX,0xff 
18dd:09d9: PUSH AX 
18dd:09da: PUSH word ptr [0x5e60] 
18dd:09de: PUSH word ptr [0x5e5e] 
18dd:09e2: PUSH word ptr [0x5e78] 
18dd:09e6: PUSH word ptr [0x5e76] 
18dd:09ea: CALLF 0x2000:073e 
18dd:09ef: ADD SP,0xc 
18dd:09f2: PUSH word ptr [0x5e60] 
18dd:09f6: PUSH word ptr [0x5e5e] 
18dd:09fa: CALLF 0x1000:dbb4 
18dd:09ff: ADD SP,0x4 
18dd:0a02: MOV word ptr [0x6084],0x0 
18dd:0a08: MOV word ptr [0x3d2e],0x0 
18dd:0a0e: MOV SP,BP 
18dd:0a10: POP BP 
18dd:0a11: RETF 
