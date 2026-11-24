1c9c:000c: PUSH BP 
1c9c:000d: MOV BP,SP 
1c9c:000f: MOV word ptr [0x60d4],0x0 
1c9c:0015: MOV word ptr [0x60a6],0x15 
1c9c:001b: MOV AX,word ptr [BP + 0x6] 
1c9c:001e: MOV [0x60b2],AX 
1c9c:0021: PUSH word ptr [BP + 0xc] 
1c9c:0024: PUSH word ptr [BP + 0xa] 
1c9c:0027: PUSH AX 
1c9c:0028: CALLF 0x1000:aad3 
1c9c:002d: MOV SP,BP 
1c9c:002f: PUSH DX 
1c9c:0030: PUSH AX 
1c9c:0031: CALLF 0x1000:b7c3 
1c9c:0036: MOV SP,BP 
1c9c:0038: MOV AX,word ptr [BP + 0x8] 
1c9c:003b: MOV [0x60e8],AX 
1c9c:003e: MOV word ptr [0x3d50],0x1 
1c9c:0044: MOV byte ptr [0x3d62],0x1 
1c9c:0049: POP BP 
1c9c:004a: RETF 
