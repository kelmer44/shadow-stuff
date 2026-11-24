112a:04c7: PUSH BP 
112a:04c8: MOV BP,SP 
112a:04ca: SUB SP,0x6 
112a:04cd: MOV word ptr [BP + -0x6],0xc4 
112a:04d2: MOV word ptr [BP + -0x4],0xe 
112a:04d7: PUSH word ptr [0x5db6] 
112a:04db: PUSH word ptr [0x5db4] 
112a:04df: XOR AX,AX 
112a:04e1: PUSH AX 
112a:04e2: PUSH AX 
112a:04e3: PUSH AX 
112a:04e4: CALLF 0x2000:0c43 
112a:04e9: ADD SP,0xa 
112a:04ec: PUSH word ptr [0x5db6] 
112a:04f0: PUSH word ptr [0x5db4] 
112a:04f4: XOR AX,AX 
112a:04f6: PUSH AX 
112a:04f7: PUSH AX 
112a:04f8: MOV AX,word ptr [BP + 0x6] 
112a:04fb: INC AX 
112a:04fc: PUSH AX 
112a:04fd: CALLF 0x2000:0c43 
112a:0502: ADD SP,0xa 
112a:0505: MOV BX,word ptr [0x55e] 
112a:0509: SHL BX,0x1 
112a:050b: CMP word ptr [BX + 0x392a],0x1 
112a:0510: JGE 0x1000:17df 
112a:0512: MOV word ptr [0x55e],0xffff 
112a:0518: MOV word ptr [BP + -0x2],0x0 
112a:051d: JMP 0x1000:17d1 
112a:051f: MOV BX,word ptr [BP + -0x2] 
112a:0522: SHL BX,0x1 
112a:0524: CMP word ptr [BX + 0x392a],0x0 
112a:0529: JLE 0x1000:17d1 
112a:052b: MOV AX,word ptr [BP + -0x2] 
112a:052e: MOV [0x55e],AX 
112a:0531: CMP word ptr [BP + -0x2],0xff 
112a:0536: JGE 0x1000:17df 
112a:0538: CMP word ptr [0x55e],-0x1 
112a:053d: JZ 0x1000:17bf 
112a:053f: CMP word ptr [0x55e],-0x1 
112a:0544: JZ 0x1000:1805 
112a:0546: PUSH word ptr [0x5dac] 
112a:054a: PUSH word ptr [0x5daa] 
112a:054e: MOV AL,byte ptr [BP + 0x8] 
112a:0551: MOV AH,0x0 
112a:0553: PUSH AX 
112a:0554: PUSH word ptr [BP + -0x4] 
112a:0557: PUSH word ptr [BP + -0x6] 
112a:055a: PUSH word ptr [0x55e] 
112a:055e: PUSH CS 
112a:055f: CALL 0x1000:1641 
112a:0562: ADD SP,0xc 
112a:0565: MOV SP,BP 
112a:0567: POP BP 
112a:0568: RETF 
