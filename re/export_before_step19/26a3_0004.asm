26a3:0004: PUSH BP 
26a3:0005: MOV BP,SP 
26a3:0007: PUSH SI 
26a3:0008: LES BX,[BP + 0x6] 
26a3:000b: MOV AX,word ptr ES:[BX + 0x12] 
26a3:000f: MOV DX,word ptr [BP + 0x6] 
26a3:0012: CMP AX,DX 
26a3:0014: JZ 0x2000:6a4c 
26a3:0016: MOV AX,0xffff 
26a3:0019: JMP 0x2000:6b19 
26a3:001c: LES BX,[BP + 0x6] 
26a3:001f: CMP word ptr ES:[BX],0x0 
26a3:0023: JL 0x2000:6aba 
26a3:0025: LES BX,[BP + 0x6] 
26a3:0028: TEST word ptr ES:[BX + 0x2],0x8 
26a3:002e: JNZ 0x2000:6a7c 
26a3:0030: LES BX,[BP + 0x6] 
26a3:0033: MOV DX,word ptr ES:[BX + 0xe] 
26a3:0037: MOV AX,word ptr ES:[BX + 0xc] 
26a3:003b: MOV CX,word ptr [BP + 0x8] 
26a3:003e: MOV BX,word ptr [BP + 0x6] 
26a3:0041: ADD BX,0x5 
26a3:0044: CMP DX,CX 
26a3:0046: JNZ 0x2000:6ab6 
26a3:0048: CMP AX,BX 
26a3:004a: JNZ 0x2000:6ab6 
26a3:004c: LES BX,[BP + 0x6] 
26a3:004f: MOV word ptr ES:[BX],0x0 
26a3:0054: LES BX,[BP + 0x6] 
26a3:0057: MOV DX,word ptr ES:[BX + 0xe] 
26a3:005b: MOV AX,word ptr ES:[BX + 0xc] 
26a3:005f: MOV CX,word ptr [BP + 0x8] 
26a3:0062: MOV BX,word ptr [BP + 0x6] 
26a3:0065: ADD BX,0x5 
26a3:0068: CMP DX,CX 
26a3:006a: JNZ 0x2000:6ab6 
26a3:006c: CMP AX,BX 
26a3:006e: JNZ 0x2000:6ab6 
26a3:0070: LES BX,[BP + 0x6] 
26a3:0073: MOV DX,word ptr ES:[BX + 0xa] 
26a3:0077: MOV AX,word ptr ES:[BX + 0x8] 
26a3:007b: LES BX,[BP + 0x6] 
26a3:007e: MOV word ptr ES:[BX + 0xe],DX 
26a3:0082: MOV word ptr ES:[BX + 0xc],AX 
26a3:0086: XOR AX,AX 
26a3:0088: JMP 0x2000:6b19 
26a3:008a: LES BX,[BP + 0x6] 
26a3:008d: MOV SI,word ptr ES:[BX + 0x6] 
26a3:0091: LES BX,[BP + 0x6] 
26a3:0094: ADD SI,word ptr ES:[BX] 
26a3:0097: INC SI 
26a3:0098: LES BX,[BP + 0x6] 
26a3:009b: SUB word ptr ES:[BX],SI 
26a3:009e: PUSH SI 
26a3:009f: LES BX,[BP + 0x6] 
26a3:00a2: MOV DX,word ptr ES:[BX + 0xa] 
26a3:00a6: MOV AX,word ptr ES:[BX + 0x8] 
26a3:00aa: LES BX,[BP + 0x6] 
26a3:00ad: MOV word ptr ES:[BX + 0xe],DX 
26a3:00b1: MOV word ptr ES:[BX + 0xc],AX 
26a3:00b5: PUSH DX 
26a3:00b6: PUSH AX 
26a3:00b7: LES BX,[BP + 0x6] 
26a3:00ba: MOV AL,byte ptr ES:[BX + 0x4] 
26a3:00be: CBW 
26a3:00bf: PUSH AX 
26a3:00c0: CALLF 0x2000:65a1 
26a3:00c5: ADD SP,0x8 
26a3:00c8: CMP AX,SI 
26a3:00ca: JZ 0x2000:6b15 
26a3:00cc: LES BX,[BP + 0x6] 
26a3:00cf: TEST word ptr ES:[BX + 0x2],0x200 
26a3:00d5: JNZ 0x2000:6b15 
26a3:00d7: LES BX,[BP + 0x6] 
26a3:00da: OR word ptr ES:[BX + 0x2],0x10 
26a3:00e0: MOV AX,0xffff 
26a3:00e3: JMP 0x2000:6b19 
26a3:00e5: XOR AX,AX 
26a3:00e7: JMP 0x2000:6b19 
26a3:00e9: POP SI 
26a3:00ea: POP BP 
26a3:00eb: RETF 
