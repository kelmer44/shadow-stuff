1cc6:0034: PUSH BP 
1cc6:0035: MOV BP,SP 
1cc6:0037: SUB SP,0x8 
1cc6:003a: LES BX,[BP + 0x6] 
1cc6:003d: MOV AX,word ptr ES:[BX] 
1cc6:0040: SUB AX,word ptr [BP + 0xe] 
1cc6:0043: JGE 0x1000:ccac 
1cc6:0045: MOV AX,word ptr [BP + 0xe] 
1cc6:0048: INC AX 
1cc6:0049: MOV word ptr ES:[BX],AX 
1cc6:004c: LES BX,[BP + 0x6] 
1cc6:004f: MOV AX,word ptr ES:[BX] 
1cc6:0052: ADD AX,word ptr [BP + 0xe] 
1cc6:0055: CMP AX,0x13f 
1cc6:0058: JLE 0x1000:ccc4 
1cc6:005a: MOV AX,0x13f 
1cc6:005d: SUB AX,word ptr [BP + 0xe] 
1cc6:0060: DEC AX 
1cc6:0061: MOV word ptr ES:[BX],AX 
1cc6:0064: LES BX,[BP + 0x6] 
1cc6:0067: MOV AX,word ptr ES:[BX] 
1cc6:006a: SUB AX,word ptr [BP + 0xe] 
1cc6:006d: MOV word ptr [BP + -0x8],AX 
1cc6:0070: LES BX,[BP + 0xa] 
1cc6:0073: MOV AX,word ptr ES:[BX] 
1cc6:0076: SUB AX,word ptr [BP + 0x10] 
1cc6:0079: MOV word ptr [BP + -0x6],AX 
1cc6:007c: LES BX,[BP + 0x6] 
1cc6:007f: MOV AX,word ptr ES:[BX] 
1cc6:0082: ADD AX,word ptr [BP + 0xe] 
1cc6:0085: MOV word ptr [BP + -0x4],AX 
1cc6:0088: LES BX,[BP + 0xa] 
1cc6:008b: MOV AX,word ptr ES:[BX] 
1cc6:008e: MOV word ptr [BP + -0x2],AX 
1cc6:0091: MOV AX,0x1 
1cc6:0094: PUSH AX 
1cc6:0095: PUSH SS 
1cc6:0096: LEA AX,[BP + -0x8] 
1cc6:0099: PUSH AX 
1cc6:009a: CALLF 0x1000:d24b 
1cc6:009f: ADD SP,0x6 
1cc6:00a2: OR AX,AX 
1cc6:00a4: JZ 0x1000:cd09 
1cc6:00a6: JMP 0x1000:cdcc 
1cc6:00a9: MOV AX,0x2 
1cc6:00ac: PUSH AX 
1cc6:00ad: PUSH SS 
1cc6:00ae: LEA AX,[BP + -0x8] 
1cc6:00b1: PUSH AX 
1cc6:00b2: CALLF 0x1000:d24b 
1cc6:00b7: ADD SP,0x6 
1cc6:00ba: OR AX,AX 
1cc6:00bc: JZ 0x1000:cd21 
1cc6:00be: JMP 0x1000:cdcc 
1cc6:00c1: MOV AX,0x3 
1cc6:00c4: PUSH AX 
1cc6:00c5: PUSH SS 
1cc6:00c6: LEA AX,[BP + -0x8] 
1cc6:00c9: PUSH AX 
1cc6:00ca: CALLF 0x1000:d24b 
1cc6:00cf: ADD SP,0x6 
1cc6:00d2: OR AX,AX 
1cc6:00d4: JZ 0x1000:cd39 
1cc6:00d6: JMP 0x1000:cdcc 
1cc6:00d9: MOV AX,0x4 
1cc6:00dc: PUSH AX 
1cc6:00dd: PUSH SS 
1cc6:00de: LEA AX,[BP + -0x8] 
1cc6:00e1: PUSH AX 
1cc6:00e2: CALLF 0x1000:d24b 
1cc6:00e7: ADD SP,0x6 
1cc6:00ea: OR AX,AX 
1cc6:00ec: JZ 0x1000:cd51 
1cc6:00ee: JMP 0x1000:cdcc 
1cc6:00f1: LES BX,[BP + 0xa] 
1cc6:00f4: MOV AX,word ptr ES:[BX] 
1cc6:00f7: SUB AX,word ptr [BP + 0x10] 
1cc6:00fa: LES BX,[BP + 0x6] 
1cc6:00fd: MOV BX,word ptr ES:[BX] 
1cc6:0100: SUB BX,word ptr [BP + 0xe] 
1cc6:0103: MOV DL,byte ptr [BX + 0x339e] 
1cc6:0107: MOV DH,0x0 
1cc6:0109: CMP AX,DX 
1cc6:010b: JG 0x1000:cd87 
1cc6:010d: MOV BX,word ptr [BP + 0x6] 
1cc6:0110: MOV BX,word ptr ES:[BX] 
1cc6:0113: SUB BX,word ptr [BP + 0xe] 
1cc6:0116: MOV AL,byte ptr [BX + 0x339e] 
1cc6:011a: MOV AH,0x0 
1cc6:011c: ADD AX,word ptr [BP + 0x10] 
1cc6:011f: INC AX 
1cc6:0120: INC AX 
1cc6:0121: LES BX,[BP + 0xa] 
1cc6:0124: MOV word ptr ES:[BX],AX 
1cc6:0127: LES BX,[BP + 0xa] 
1cc6:012a: MOV AX,word ptr ES:[BX] 
1cc6:012d: SUB AX,word ptr [BP + 0x10] 
1cc6:0130: LES BX,[BP + 0x6] 
1cc6:0133: MOV BX,word ptr ES:[BX] 
1cc6:0136: ADD BX,word ptr [BP + 0xe] 
1cc6:0139: MOV DL,byte ptr [BX + 0x339e] 
1cc6:013d: MOV DH,0x0 
1cc6:013f: CMP AX,DX 
1cc6:0141: JG 0x1000:cdbd 
1cc6:0143: MOV BX,word ptr [BP + 0x6] 
1cc6:0146: MOV BX,word ptr ES:[BX] 
1cc6:0149: ADD BX,word ptr [BP + 0xe] 
1cc6:014c: MOV AL,byte ptr [BX + 0x339e] 
1cc6:0150: MOV AH,0x0 
1cc6:0152: ADD AX,word ptr [BP + 0x10] 
1cc6:0155: INC AX 
1cc6:0156: INC AX 
1cc6:0157: LES BX,[BP + 0xa] 
1cc6:015a: MOV word ptr ES:[BX],AX 
1cc6:015d: LES BX,[BP + 0xa] 
1cc6:0160: CMP word ptr ES:[BX],0xc7 
1cc6:0165: JLE 0x1000:cdcc 
1cc6:0167: MOV word ptr ES:[BX],0xc7 
1cc6:016c: MOV SP,BP 
1cc6:016e: POP BP 
1cc6:016f: RETF 
