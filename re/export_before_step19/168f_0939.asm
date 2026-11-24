168f:0939: PUSH BP 
168f:093a: MOV BP,SP 
168f:093c: SUB SP,0xc 
168f:093f: PUSH word ptr [0x4214] 
168f:0943: PUSH word ptr [0x4212] 
168f:0947: XOR AX,AX 
168f:0949: PUSH AX 
168f:094a: PUSH AX 
168f:094b: PUSH CS 
168f:094c: CALL 0x1000:6e4d 
168f:094f: ADD SP,0x8 
168f:0952: MOV word ptr [BP + -0xa],DX 
168f:0955: MOV word ptr [BP + -0xc],AX 
168f:0958: LES BX,[BP + -0xc] 
168f:095b: MOV AL,byte ptr ES:[BX + 0x1] 
168f:095f: MOV AH,0x0 
168f:0961: MOV word ptr [BP + -0x2],AX 
168f:0964: MOV word ptr [BP + -0x6],DS 
168f:0967: MOV word ptr [BP + -0x8],0x34e0 
168f:096c: ADD word ptr [BP + -0xc],0x8 
168f:0970: MOV word ptr [BP + -0x4],0x0 
168f:0975: JMP 0x1000:7287 
168f:0977: LES BX,[BP + -0xc] 
168f:097a: MOV AL,byte ptr ES:[BX] 
168f:097d: LES BX,[BP + -0x8] 
168f:0980: MOV byte ptr ES:[BX],AL 
168f:0983: INC word ptr [BP + -0x8] 
168f:0986: MOV BX,word ptr [BP + -0x8] 
168f:0989: MOV byte ptr ES:[BX],0x10 
168f:098d: INC word ptr [BP + -0x8] 
168f:0990: ADD word ptr [BP + -0xc],0x8 
168f:0994: INC word ptr [BP + -0x4] 
168f:0997: MOV AX,word ptr [BP + -0x4] 
168f:099a: CMP AX,word ptr [BP + -0x2] 
168f:099d: JL 0x1000:7267 
168f:099f: MOV AL,byte ptr [BP + -0x2] 
168f:09a2: MOV [0x34de],AL 
168f:09a5: MOV SP,BP 
168f:09a7: POP BP 
168f:09a8: RETF 
