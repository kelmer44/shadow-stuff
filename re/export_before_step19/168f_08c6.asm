168f:08c6: PUSH BP 
168f:08c7: MOV BP,SP 
168f:08c9: SUB SP,0x8 
168f:08cc: MOV word ptr [BP + -0x6],DS 
168f:08cf: MOV word ptr [BP + -0x8],0x34e0 
168f:08d4: MOV AL,[0x34de] 
168f:08d7: MOV AH,0x0 
168f:08d9: MOV word ptr [BP + -0x2],AX 
168f:08dc: MOV word ptr [BP + -0x4],0x0 
168f:08e1: JMP 0x1000:71e5 
168f:08e3: LES BX,[BP + -0x8] 
168f:08e6: MOV AL,byte ptr ES:[BX] 
168f:08e9: CMP AL,byte ptr [BP + 0x6] 
168f:08ec: JA 0x1000:71ed 
168f:08ee: ADD word ptr [BP + -0x8],0x2 
168f:08f2: INC word ptr [BP + -0x4] 
168f:08f5: MOV AX,word ptr [BP + -0x4] 
168f:08f8: CMP AX,word ptr [BP + -0x2] 
168f:08fb: JL 0x1000:71d3 
168f:08fd: MOV AX,word ptr [BP + -0x2] 
168f:0900: SUB AX,word ptr [BP + -0x4] 
168f:0903: SHL AX,0x1 
168f:0905: PUSH AX 
168f:0906: MOV DX,word ptr [BP + -0x6] 
168f:0909: MOV AX,word ptr [BP + -0x8] 
168f:090c: INC AX 
168f:090d: INC AX 
168f:090e: PUSH DX 
168f:090f: PUSH AX 
168f:0910: PUSH DX 
168f:0911: PUSH word ptr [BP + -0x8] 
168f:0914: CALLF 0x2000:699f 
168f:0919: ADD SP,0xa 
168f:091c: MOV AL,byte ptr [BP + 0x6] 
168f:091f: LES BX,[BP + -0x8] 
168f:0922: MOV byte ptr ES:[BX],AL 
168f:0925: INC word ptr [BP + -0x8] 
168f:0928: MOV AL,byte ptr [BP + 0x8] 
168f:092b: MOV BX,word ptr [BP + -0x8] 
168f:092e: MOV byte ptr ES:[BX],AL 
168f:0931: INC byte ptr [0x34de] 
168f:0935: MOV SP,BP 
168f:0937: POP BP 
168f:0938: RETF 
