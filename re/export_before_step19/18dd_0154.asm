18dd:0154: PUSH BP 
18dd:0155: MOV BP,SP 
18dd:0157: SUB SP,0x2 
18dd:015a: CALLF 0x1000:93f9 
18dd:015f: MOV byte ptr [0x2e06],0xff 
18dd:0164: MOV AL,0x0 
18dd:0166: MOV [0x2e2a],AL 
18dd:0169: CBW 
18dd:016a: MOV [0x60da],AX 
18dd:016d: MOV [0x60e0],AX 
18dd:0170: MOV [0x60e2],AX 
18dd:0173: MOV [0x60e4],AX 
18dd:0176: MOV [0x2dfc],AX 
18dd:0179: XOR AX,AX 
18dd:017b: MOV [0x2e26],AX 
18dd:017e: MOV [0x2e24],AX 
18dd:0181: MOV [0x2e28],AX 
18dd:0184: MOV word ptr [BP + -0x2],AX 
18dd:0187: JMP 0x1000:8f72 
18dd:0189: MOV BX,word ptr [BP + -0x2] 
18dd:018c: SHL BX,0x1 
18dd:018e: SHL BX,0x1 
18dd:0190: SHL BX,0x1 
18dd:0192: ADD BX,0x32fe 
18dd:0196: MOV AX,DS 
18dd:0198: MOV ES,AX 
18dd:019a: MOV byte ptr ES:[BX + 0x2],0x0 
18dd:019f: INC word ptr [BP + -0x2] 
18dd:01a2: CMP word ptr [BP + -0x2],0x14 
18dd:01a6: JL 0x1000:8f59 
18dd:01a8: MOV SP,BP 
18dd:01aa: POP BP 
18dd:01ab: RETF 
