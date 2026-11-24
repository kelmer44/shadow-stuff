1f95:000f: PUSH BP 
1f95:0010: MOV BP,SP 
1f95:0012: SUB SP,0x2 
1f95:0015: MOV word ptr [BP + -0x2],0x0 
1f95:001a: JMP 0x1000:f9d9 
1f95:001c: MOV AX,word ptr [BP + -0x2] 
1f95:001f: MOV DX,0xa 
1f95:0022: MUL DX 
1f95:0024: LES BX,[BP + 0xa] 
1f95:0027: ADD BX,AX 
1f95:0029: MOV AX,word ptr ES:[BX] 
1f95:002c: CMP AX,word ptr [BP + 0x6] 
1f95:002f: JG 0x1000:f9d6 
1f95:0031: MOV AX,word ptr [BP + -0x2] 
1f95:0034: MOV DX,0xa 
1f95:0037: MUL DX 
1f95:0039: MOV BX,word ptr [BP + 0xa] 
1f95:003c: ADD BX,AX 
1f95:003e: MOV AX,word ptr ES:[BX + 0x4] 
1f95:0042: CMP AX,word ptr [BP + 0x6] 
1f95:0045: JL 0x1000:f9d6 
1f95:0047: MOV AX,word ptr [BP + -0x2] 
1f95:004a: MOV DX,0xa 
1f95:004d: MUL DX 
1f95:004f: MOV BX,word ptr [BP + 0xa] 
1f95:0052: ADD BX,AX 
1f95:0054: MOV AX,word ptr ES:[BX + 0x2] 
1f95:0058: CMP AX,word ptr [BP + 0x8] 
1f95:005b: JG 0x1000:f9d6 
1f95:005d: MOV AX,word ptr [BP + -0x2] 
1f95:0060: MOV DX,0xa 
1f95:0063: MUL DX 
1f95:0065: MOV BX,word ptr [BP + 0xa] 
1f95:0068: ADD BX,AX 
1f95:006a: MOV AX,word ptr ES:[BX + 0x6] 
1f95:006e: CMP AX,word ptr [BP + 0x8] 
1f95:0071: JL 0x1000:f9d6 
1f95:0073: MOV AX,word ptr [BP + -0x2] 
1f95:0076: MOV DX,0xa 
1f95:0079: MUL DX 
1f95:007b: MOV BX,word ptr [BP + 0xa] 
1f95:007e: ADD BX,AX 
1f95:0080: MOV AX,word ptr ES:[BX + 0x8] 
1f95:0084: JMP 0x1000:f9e7 
1f95:0086: INC word ptr [BP + -0x2] 
1f95:0089: MOV AX,word ptr [BP + -0x2] 
1f95:008c: CMP AX,word ptr [BP + 0xe] 
1f95:008f: JGE 0x1000:f9e4 
1f95:0091: JMP 0x1000:f96c 
1f95:0094: MOV AX,word ptr [BP + 0x10] 
1f95:0097: MOV SP,BP 
1f95:0099: POP BP 
1f95:009a: RETF 
