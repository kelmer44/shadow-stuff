18dd:0a75: PUSH BP 
18dd:0a76: MOV BP,SP 
18dd:0a78: SUB SP,0x2 
18dd:0a7b: MOV word ptr [BP + -0x2],0xff 
18dd:0a80: JMP 0x1000:9887 
18dd:0a82: MOV AX,0x100 
18dd:0a85: PUSH AX 
18dd:0a86: PUSH word ptr [BP + -0x2] 
18dd:0a89: PUSH word ptr [0x5e60] 
18dd:0a8d: PUSH word ptr [0x5e5e] 
18dd:0a91: PUSH word ptr [0x5e78] 
18dd:0a95: PUSH word ptr [0x5e76] 
18dd:0a99: CALLF 0x2000:073e 
18dd:0a9e: ADD SP,0xc 
18dd:0aa1: PUSH word ptr [0x5e60] 
18dd:0aa5: PUSH word ptr [0x5e5e] 
18dd:0aa9: CALLF 0x1000:dbb4 
18dd:0aae: ADD SP,0x4 
18dd:0ab1: MOV AX,[0x6096] 
18dd:0ab4: SUB word ptr [BP + -0x2],AX 
18dd:0ab7: CMP word ptr [BP + -0x2],0x0 
18dd:0abb: JG 0x1000:9852 
18dd:0abd: MOV AX,0x100 
18dd:0ac0: PUSH AX 
18dd:0ac1: XOR AX,AX 
18dd:0ac3: PUSH AX 
18dd:0ac4: PUSH word ptr [0x5e60] 
18dd:0ac8: PUSH word ptr [0x5e5e] 
18dd:0acc: PUSH word ptr [0x5e78] 
18dd:0ad0: PUSH word ptr [0x5e76] 
18dd:0ad4: CALLF 0x2000:073e 
18dd:0ad9: ADD SP,0xc 
18dd:0adc: PUSH word ptr [0x5e60] 
18dd:0ae0: PUSH word ptr [0x5e5e] 
18dd:0ae4: CALLF 0x1000:dbb4 
18dd:0ae9: ADD SP,0x4 
18dd:0aec: MOV word ptr [0x6084],0x0 
18dd:0af2: MOV word ptr [0x3d2e],0x1 
18dd:0af8: MOV SP,BP 
18dd:0afa: POP BP 
18dd:0afb: RETF 
