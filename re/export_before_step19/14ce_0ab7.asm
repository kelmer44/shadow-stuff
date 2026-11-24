14ce:0ab7: PUSH BP 
14ce:0ab8: MOV BP,SP 
14ce:0aba: SUB SP,0x4 
14ce:0abd: MOV AX,0x12 
14ce:0ac0: PUSH AX 
14ce:0ac1: PUSH DS 
14ce:0ac2: MOV AX,0x2b34 
14ce:0ac5: PUSH AX 
14ce:0ac6: CALLF 0x1000:ecda 
14ce:0acb: ADD SP,0x6 
14ce:0ace: MOV word ptr [BP + -0x2],DX 
14ce:0ad1: MOV word ptr [BP + -0x4],AX 
14ce:0ad4: MOV AX,0x1e40 
14ce:0ad7: PUSH AX 
14ce:0ad8: PUSH DS 
14ce:0ad9: MOV AX,0xb62 
14ce:0adc: PUSH AX 
14ce:0add: PUSH DX 
14ce:0ade: PUSH word ptr [BP + -0x4] 
14ce:0ae1: CALLF 0x2000:699f 
14ce:0ae6: ADD SP,0xa 
14ce:0ae9: MOV SP,BP 
14ce:0aeb: POP BP 
14ce:0aec: RETF 
