1dbc:0490: PUSH BP 
1dbc:0491: MOV BP,SP 
1dbc:0493: SUB SP,0x4 
1dbc:0496: CMP word ptr [0x461e],0x0 
1dbc:049b: JNZ 0x1000:e070 
1dbc:049d: MOV word ptr [0x461e],0x1 
1dbc:04a3: CALLF 0x2000:2314 
1dbc:04a8: MOV byte ptr [0x4280],0xff 
1dbc:04ad: JMP 0x1000:e126 
1dbc:04b0: MOV word ptr [0x461e],0x0 
1dbc:04b6: LES BX,[0x59f0] 
1dbc:04ba: MOV word ptr [BP + -0x2],ES 
1dbc:04bd: MOV word ptr [BP + -0x4],BX 
1dbc:04c0: LES BX,[0x59f4] 
1dbc:04c4: MOV word ptr [0x59f2],ES 
1dbc:04c8: MOV word ptr [0x59f0],BX 
1dbc:04cc: MOV AX,0x9c 
1dbc:04cf: PUSH AX 
1dbc:04d0: MOV AX,0x73 
1dbc:04d3: PUSH AX 
1dbc:04d4: MOV AX,0xd2 
1dbc:04d7: PUSH AX 
1dbc:04d8: MOV AX,0x55 
1dbc:04db: PUSH AX 
1dbc:04dc: MOV AX,0x6e 
1dbc:04df: PUSH AX 
1dbc:04e0: PUSH CS 
1dbc:04e1: CALL 0x1000:dc4d 
1dbc:04e4: ADD SP,0xa 
1dbc:04e7: XOR AX,AX 
1dbc:04e9: PUSH AX 
1dbc:04ea: CALLF 0x1000:b664 
1dbc:04ef: INC SP 
1dbc:04f0: INC SP 
1dbc:04f1: PUSH word ptr [0x60d2] 
1dbc:04f5: PUSH word ptr [0x60d0] 
1dbc:04f9: MOV AX,0x1 
1dbc:04fc: PUSH AX 
1dbc:04fd: CALLF 0x1000:aad3 
1dbc:0502: ADD SP,0x6 
1dbc:0505: PUSH DX 
1dbc:0506: PUSH AX 
1dbc:0507: PUSH word ptr [0x59f6] 
1dbc:050b: PUSH word ptr [0x59f4] 
1dbc:050f: MOV AX,0x5a 
1dbc:0512: PUSH AX 
1dbc:0513: MOV AX,0x78 
1dbc:0516: PUSH AX 
1dbc:0517: CALLF 0x2000:52a4 
1dbc:051c: ADD SP,0xc 
1dbc:051f: PUSH word ptr [BP + 0x8] 
1dbc:0522: PUSH word ptr [BP + 0x6] 
1dbc:0525: PUSH word ptr [0x59f6] 
1dbc:0529: PUSH word ptr [0x59f4] 
1dbc:052d: MOV AX,0x68 
1dbc:0530: PUSH AX 
1dbc:0531: MOV AX,0x86 
1dbc:0534: PUSH AX 
1dbc:0535: CALLF 0x2000:52a4 
1dbc:053a: ADD SP,0xc 
1dbc:053d: LES BX,[BP + -0x4] 
1dbc:0540: MOV word ptr [0x59f2],ES 
1dbc:0544: MOV word ptr [0x59f0],BX 
1dbc:0548: MOV byte ptr [0x5a06],0x0 
1dbc:054d: CMP byte ptr [0x5a06],0x0 
1dbc:0552: JZ 0x1000:e10d 
1dbc:0554: CMP byte ptr [0x5a06],0x1 
1dbc:0559: JNZ 0x1000:e11f 
1dbc:055b: PUSH CS 
1dbc:055c: CALL 0x1000:dd34 
1dbc:055f: CMP byte ptr [0x5a06],0x0 
1dbc:0564: JNZ 0x1000:e11f 
1dbc:0566: MOV AX,0x1 
1dbc:0569: MOV SP,BP 
1dbc:056b: POP BP 
1dbc:056c: RETF 
