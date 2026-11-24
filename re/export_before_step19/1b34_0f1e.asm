1b34:0f1e: PUSH BP 
1b34:0f1f: MOV BP,SP 
1b34:0f21: SUB SP,0x4 
1b34:0f24: CMP word ptr [0x3d40],0x0 
1b34:0f29: JZ 0x1000:c2d8 
1b34:0f2b: MOV AX,[0x2e54] 
1b34:0f2e: MOV word ptr [BP + -0x4],AX 
1b34:0f31: MOV AX,[0x2e56] 
1b34:0f34: ADD AX,0xffdd 
1b34:0f37: MOV word ptr [BP + -0x2],AX 
1b34:0f3a: CMP word ptr [0x5e90],0x1 
1b34:0f3f: JNZ 0x1000:c284 
1b34:0f41: DEC word ptr [BP + -0x2] 
1b34:0f44: CMP word ptr [0x5e90],0x2 
1b34:0f49: JNZ 0x1000:c28f 
1b34:0f4b: ADD word ptr [BP + -0x4],0x4 
1b34:0f4f: CMP word ptr [0x5e90],0x3 
1b34:0f54: JNZ 0x1000:c299 
1b34:0f56: INC word ptr [BP + -0x2] 
1b34:0f59: CMP word ptr [0x5e90],0x4 
1b34:0f5e: JNZ 0x1000:c2a4 
1b34:0f60: SUB word ptr [BP + -0x4],0x5 
1b34:0f64: MOV AX,0x7 
1b34:0f67: PUSH AX 
1b34:0f68: MOV AX,0x3 
1b34:0f6b: PUSH AX 
1b34:0f6c: CALLF 0x1000:7052 
1b34:0f71: INC SP 
1b34:0f72: INC SP 
1b34:0f73: ADD AX,word ptr [0x6082] 
1b34:0f77: DEC AX 
1b34:0f78: PUSH AX 
1b34:0f79: MOV AX,0x3 
1b34:0f7c: PUSH AX 
1b34:0f7d: CALLF 0x1000:7052 
1b34:0f82: INC SP 
1b34:0f83: INC SP 
1b34:0f84: ADD AX,word ptr [0x5eec] 
1b34:0f88: DEC AX 
1b34:0f89: PUSH AX 
1b34:0f8a: PUSH word ptr [BP + -0x2] 
1b34:0f8d: PUSH word ptr [BP + -0x4] 
1b34:0f90: CALLF 0x2000:0528 
1b34:0f95: ADD SP,0xa 
1b34:0f98: MOV SP,BP 
1b34:0f9a: POP BP 
1b34:0f9b: RETF 
