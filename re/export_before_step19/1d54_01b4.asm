1d54:01b4: PUSH BP 
1d54:01b5: MOV BP,SP 
1d54:01b7: SUB SP,0x2 
1d54:01ba: MOV word ptr [BP + -0x2],0x0 
1d54:01bf: JMP 0x1000:d736 
1d54:01c1: LES BX,[0x5e76] 
1d54:01c5: ADD BX,word ptr [BP + -0x2] 
1d54:01c8: MOV AL,byte ptr ES:[BX] 
1d54:01cb: MOV BX,word ptr [0x5e76] 
1d54:01cf: ADD BX,word ptr [BP + -0x2] 
1d54:01d2: MOV DL,byte ptr ES:[BX] 
1d54:01d5: MOV DH,0x0 
1d54:01d7: PUSH AX 
1d54:01d8: MOV AX,0x100 
1d54:01db: SUB AX,DX 
1d54:01dd: MOV BX,0x10 
1d54:01e0: CWD 
1d54:01e1: IDIV BX 
1d54:01e3: MUL word ptr [BP + 0x6] 
1d54:01e6: POP DX 
1d54:01e7: ADD DL,AL 
1d54:01e9: LES BX,[0x5e5e] 
1d54:01ed: ADD BX,word ptr [BP + -0x2] 
1d54:01f0: MOV byte ptr ES:[BX],DL 
1d54:01f3: INC word ptr [BP + -0x2] 
1d54:01f6: CMP word ptr [BP + -0x2],0x300 
1d54:01fb: JL 0x1000:d701 
1d54:01fd: PUSH word ptr [0x5e60] 
1d54:0201: PUSH word ptr [0x5e5e] 
1d54:0205: CALLF 0x1000:dbb4 
1d54:020a: ADD SP,0x4 
1d54:020d: MOV SP,BP 
1d54:020f: POP BP 
1d54:0210: RETF 
