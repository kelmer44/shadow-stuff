1dbc:08f6: PUSH BP 
1dbc:08f7: MOV BP,SP 
1dbc:08f9: SUB SP,0xc 
1dbc:08fc: CALLF 0x2000:5559 
1dbc:0901: CALLF 0x2000:5569 
1dbc:0906: CALLF 0x1000:fb8c 
1dbc:090b: CALLF 0x1000:8ef5 
1dbc:0910: MOV byte ptr [0x2e5f],0xff 
1dbc:0915: CALLF 0x1000:69f6 
1dbc:091a: CALLF 0x1000:7556 
1dbc:091f: LES BX,[0x60cc] 
1dbc:0923: MOV word ptr [BP + -0xa],ES 
1dbc:0926: MOV word ptr [BP + -0xc],BX 
1dbc:0929: XOR DX,DX 
1dbc:092b: MOV AX,0x2 
1dbc:092e: PUSH DX 
1dbc:092f: PUSH AX 
1dbc:0930: MOV AX,0x3d2c 
1dbc:0933: MOV DX,DS 
1dbc:0935: MOV BX,0x2dee 
1dbc:0938: MOV CX,DS 
1dbc:093a: XOR DX,DX 
1dbc:093c: SUB AX,BX 
1dbc:093e: SBB DX,0x0 
1dbc:0941: PUSH DX 
1dbc:0942: PUSH AX 
1dbc:0943: CALLF 0x1000:0451 
1dbc:0948: SHL AX,0x1 
1dbc:094a: RCL DX,0x1 
1dbc:094c: MOV word ptr [BP + -0x6],DX 
1dbc:094f: MOV word ptr [BP + -0x8],AX 
1dbc:0952: PUSH DX 
1dbc:0953: PUSH AX 
1dbc:0954: PUSH word ptr [BP + -0xa] 
1dbc:0957: PUSH word ptr [BP + -0xc] 
1dbc:095a: PUSH word ptr [BP + 0x8] 
1dbc:095d: PUSH word ptr [BP + 0x6] 
1dbc:0960: CALLF 0x2000:32e1 
1dbc:0965: ADD SP,0xc 
1dbc:0968: MOV word ptr [BP + -0x2],DX 
1dbc:096b: MOV word ptr [BP + -0x4],AX 
1dbc:096e: CMP DX,word ptr [BP + -0x6] 
1dbc:0971: JNZ 0x1000:e538 
1dbc:0973: CMP AX,word ptr [BP + -0x8] 
1dbc:0976: JZ 0x1000:e543 
1dbc:0978: MOV AX,0xd 
1dbc:097b: PUSH AX 
1dbc:097c: CALLF 0x1000:6b53 
1dbc:0981: INC SP 
1dbc:0982: INC SP 
1dbc:0983: PUSH word ptr [BP + -0x6] 
1dbc:0986: PUSH word ptr [BP + -0x8] 
1dbc:0989: PUSH word ptr [BP + -0xa] 
1dbc:098c: PUSH word ptr [BP + -0xc] 
1dbc:098f: PUSH CS 
1dbc:0990: CALL 0x1000:e26b 
1dbc:0993: ADD SP,0x8 
1dbc:0996: PUSH word ptr [BP + -0x6] 
1dbc:0999: PUSH word ptr [BP + -0x8] 
1dbc:099c: PUSH DS 
1dbc:099d: MOV AX,0x2dee 
1dbc:09a0: PUSH AX 
1dbc:09a1: PUSH word ptr [BP + -0xa] 
1dbc:09a4: PUSH word ptr [BP + -0xc] 
1dbc:09a7: CALLF 0x2000:699f 
1dbc:09ac: ADD SP,0xc 
1dbc:09af: PUSH word ptr [0x2df8] 
1dbc:09b3: PUSH word ptr [0x2df2] 
1dbc:09b7: CALLF 0x1000:75a3 
1dbc:09bc: ADD SP,0x4 
1dbc:09bf: MOV word ptr [0x3d30],0x1 
1dbc:09c5: CALLF 0x1000:8fc5 
1dbc:09ca: CALLF 0x1000:c8da 
1dbc:09cf: PUSH CS 
1dbc:09d0: CALL 0x1000:e1a8 
1dbc:09d3: MOV word ptr [0x3d30],0x0 
1dbc:09d9: MOV AX,0x100 
1dbc:09dc: PUSH AX 
1dbc:09dd: MOV AL,[0x2e06] 
1dbc:09e0: MOV AH,0x0 
1dbc:09e2: PUSH AX 
1dbc:09e3: PUSH word ptr [0x5e60] 
1dbc:09e7: PUSH word ptr [0x5e5e] 
1dbc:09eb: PUSH word ptr [0x5e78] 
1dbc:09ef: PUSH word ptr [0x5e76] 
1dbc:09f3: CALLF 0x2000:073e 
1dbc:09f8: ADD SP,0xc 
1dbc:09fb: PUSH word ptr [0x5e60] 
1dbc:09ff: PUSH word ptr [0x5e5e] 
1dbc:0a03: CALLF 0x1000:dbb4 
1dbc:0a08: ADD SP,0x4 
1dbc:0a0b: CMP word ptr [0x2e2c],0x0 
1dbc:0a10: JZ 0x1000:e5dd 
1dbc:0a12: PUSH word ptr [0x2e2c] 
1dbc:0a16: CALLF 0x1000:d751 
1dbc:0a1b: INC SP 
1dbc:0a1c: INC SP 
1dbc:0a1d: MOV DX,0x2000 
1dbc:0a20: XOR AX,AX 
1dbc:0a22: PUSH DX 
1dbc:0a23: PUSH AX 
1dbc:0a24: PUSH word ptr [0x2e0e] 
1dbc:0a28: CALLF 0x2000:34f5 
1dbc:0a2d: ADD SP,0x6 
1dbc:0a30: MOV AX,0x1 
1dbc:0a33: MOV SP,BP 
1dbc:0a35: POP BP 
1dbc:0a36: RETF 
