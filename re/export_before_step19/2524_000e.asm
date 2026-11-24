2524:000e: PUSH BP 
2524:000f: MOV BP,SP 
2524:0011: PUSH word ptr [BP + 0xe] 
2524:0014: PUSH word ptr [BP + 0xa] 
2524:0017: PUSH word ptr [BP + 0x8] 
2524:001a: PUSH word ptr [BP + 0x6] 
2524:001d: CALLF 0x2000:4f8e 
2524:0022: MOV AX,word ptr [BP + 0xc] 
2524:0025: MOV word ptr [BP + -0x6],AX 
2524:0028: CALLF 0x2000:4f8e 
2524:002d: ADD SP,0x6 
2524:0030: PUSH word ptr [BP + 0xc] 
2524:0033: PUSH word ptr [BP + 0x6] 
2524:0036: PUSH word ptr [BP + 0x8] 
2524:0039: PUSH word ptr [BP + 0x6] 
2524:003c: CALLF 0x2000:4d5a 
2524:0041: MOV AX,word ptr [BP + 0xa] 
2524:0044: MOV word ptr [BP + -0x6],AX 
2524:0047: MOV word ptr [BP + -0xa],AX 
2524:004a: CALLF 0x2000:4d5a 
2524:004f: ADD SP,0xa 
2524:0052: POP BP 
2524:0053: RETF 
