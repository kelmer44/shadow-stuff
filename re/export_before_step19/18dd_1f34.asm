18dd:1f34: PUSH BP 
18dd:1f35: MOV BP,SP 
18dd:1f37: SUB SP,0xc 
18dd:1f3a: LES BX,[0x5e86] 
18dd:1f3e: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:1f42: CBW 
18dd:1f43: PUSH AX 
18dd:1f44: PUSH CS 
18dd:1f45: CALL 0x1000:8e7c 
18dd:1f48: INC SP 
18dd:1f49: INC SP 
18dd:1f4a: MOV word ptr [BP + -0x2],DX 
18dd:1f4d: MOV word ptr [BP + -0x4],AX 
18dd:1f50: PUSH CS 
18dd:1f51: CALL 0x1000:904f 
18dd:1f54: PUSH CS 
18dd:1f55: CALL 0x1000:8ffa 
18dd:1f58: MOV AH,0x0 
18dd:1f5a: MOV word ptr [BP + -0xc],AX 
18dd:1f5d: PUSH CS 
18dd:1f5e: CALL 0x1000:902e 
18dd:1f61: MOV word ptr [BP + -0xa],AX 
18dd:1f64: PUSH CS 
18dd:1f65: CALL 0x1000:8ffa 
18dd:1f68: MOV AH,0x0 
18dd:1f6a: MOV word ptr [BP + -0x8],AX 
18dd:1f6d: PUSH CS 
18dd:1f6e: CALL 0x1000:8ffa 
18dd:1f71: MOV AH,0x0 
18dd:1f73: MOV word ptr [BP + -0x6],AX 
18dd:1f76: PUSH AX 
18dd:1f77: PUSH word ptr [0x3d5e] 
18dd:1f7b: CALLF 0x1000:6d74 
18dd:1f80: ADD SP,0x4 
18dd:1f83: CBW 
18dd:1f84: PUSH AX 
18dd:1f85: MOV AX,0xa 
18dd:1f88: PUSH AX 
18dd:1f89: CALLF 0x1000:78c9 
18dd:1f8e: ADD SP,0x4 
18dd:1f91: CMP word ptr [BP + -0xc],-0x1 
18dd:1f95: JZ 0x1000:ad8c 
18dd:1f97: MOV word ptr [0x307a],0x0 
18dd:1f9d: MOV word ptr [0x307c],0xa0 
18dd:1fa3: MOV AX,word ptr [BP + -0xc] 
18dd:1fa6: MOV DX,0x34 
18dd:1fa9: MUL DX 
18dd:1fab: MOV BX,AX 
18dd:1fad: ADD BX,0x2e54 
18dd:1fb1: MOV AX,DS 
18dd:1fb3: MOV ES,AX 
18dd:1fb5: MOV AL,byte ptr ES:[BX + 0x1c] 
18dd:1fb9: MOV [0x3078],AL 
18dd:1fbc: MOV word ptr [0x3d5e],0x0 
18dd:1fc2: MOV AX,0xc7 
18dd:1fc5: PUSH AX 
18dd:1fc6: XOR AX,AX 
18dd:1fc8: PUSH AX 
18dd:1fc9: MOV AX,0xa 
18dd:1fcc: PUSH AX 
18dd:1fcd: CALLF 0x1000:87e4 
18dd:1fd2: ADD SP,0x6 
18dd:1fd5: PUSH word ptr [BP + -0x8] 
18dd:1fd8: PUSH word ptr [BP + -0xa] 
18dd:1fdb: MOV AX,0xa 
18dd:1fde: PUSH AX 
18dd:1fdf: PUSH CS 
18dd:1fe0: CALL 0x1000:abe8 
18dd:1fe3: ADD SP,0x6 
18dd:1fe6: MOV AX,word ptr [BP + -0xc] 
18dd:1fe9: MOV [0x3d34],AX 
18dd:1fec: MOV word ptr [0x3d5c],0x1 
18dd:1ff2: MOV SP,BP 
18dd:1ff4: POP BP 
18dd:1ff5: RETF 
