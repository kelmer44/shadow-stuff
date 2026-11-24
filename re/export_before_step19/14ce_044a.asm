14ce:044a: PUSH BP 
14ce:044b: MOV BP,SP 
14ce:044d: SUB SP,0x6 
14ce:0450: MOV word ptr [BP + -0x2],0x0 
14ce:0455: MOV word ptr [BP + -0x6],0x1 
14ce:045a: JMP 0x1000:517e 
14ce:045c: MOV word ptr [BP + -0x4],0x1 
14ce:0461: JMP 0x1000:5175 
14ce:0463: MOV AX,word ptr [BP + -0x6] 
14ce:0466: MOV DX,0xc 
14ce:0469: MUL DX 
14ce:046b: MOV BX,AX 
14ce:046d: ADD BX,0xa34 
14ce:0471: MOV AX,DS 
14ce:0473: MOV ES,AX 
14ce:0475: MOV AX,word ptr [BP + -0x4] 
14ce:0478: SHL AX,0x1 
14ce:047a: ADD BX,AX 
14ce:047c: MOV AX,word ptr ES:[BX] 
14ce:047f: MOV DX,word ptr [BP + -0x4] 
14ce:0482: DEC DX 
14ce:0483: SHL DX,0x1 
14ce:0485: SHL DX,0x1 
14ce:0487: ADD DX,word ptr [BP + -0x6] 
14ce:048a: DEC DX 
14ce:048b: CMP AX,DX 
14ce:048d: JNZ 0x1000:5172 
14ce:048f: INC word ptr [BP + -0x2] 
14ce:0492: INC word ptr [BP + -0x4] 
14ce:0495: CMP word ptr [BP + -0x4],0x4 
14ce:0499: JLE 0x1000:5143 
14ce:049b: INC word ptr [BP + -0x6] 
14ce:049e: CMP word ptr [BP + -0x6],0x4 
14ce:04a2: JLE 0x1000:513c 
14ce:04a4: CMP word ptr [BP + -0x2],0x10 
14ce:04a8: JNZ 0x1000:518f 
14ce:04aa: MOV AX,0x1 
14ce:04ad: JMP 0x1000:5191 
14ce:04af: XOR AX,AX 
14ce:04b1: MOV SP,BP 
14ce:04b3: POP BP 
14ce:04b4: RETF 
