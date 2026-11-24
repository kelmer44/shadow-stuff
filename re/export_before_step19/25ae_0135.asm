25ae:0135: PUSH BP 
25ae:0136: MOV BP,SP 
25ae:0138: SUB SP,0x4 
25ae:013b: PUSH word ptr [BP + 0x8] 
25ae:013e: PUSH word ptr [BP + 0x6] 
25ae:0141: CALLF 0x2000:5ecf 
25ae:0146: POP CX 
25ae:0147: POP CX 
25ae:0148: MOV word ptr [BP + -0x2],DX 
25ae:014b: MOV word ptr [BP + -0x4],AX 
25ae:014e: CMP word ptr [BP + -0x2],-0x1 
25ae:0152: JNZ 0x2000:5c40 
25ae:0154: CMP word ptr [BP + -0x4],-0x1 
25ae:0158: JNZ 0x2000:5c40 
25ae:015a: XOR DX,DX 
25ae:015c: XOR AX,AX 
25ae:015e: JMP 0x2000:5c7f 
25ae:0160: MOV DX,word ptr [0x5af6] 
25ae:0164: MOV AX,[0x5af4] 
25ae:0167: LES BX,[BP + -0x4] 
25ae:016a: MOV word ptr ES:[BX + 0x6],DX 
25ae:016e: MOV word ptr ES:[BX + 0x4],AX 
25ae:0172: MOV DX,word ptr [BP + 0x8] 
25ae:0175: MOV AX,word ptr [BP + 0x6] 
25ae:0178: ADD AX,0x1 
25ae:017b: ADC DX,0x0 
25ae:017e: LES BX,[BP + -0x4] 
25ae:0181: MOV word ptr ES:[BX + 0x2],DX 
25ae:0185: MOV word ptr ES:[BX],AX 
25ae:0188: LES BX,[BP + -0x4] 
25ae:018b: MOV word ptr [0x5af6],ES 
25ae:018f: MOV word ptr [0x5af4],BX 
25ae:0193: MOV DX,word ptr [0x5af6] 
25ae:0197: MOV AX,[0x5af4] 
25ae:019a: ADD AX,0x8 
25ae:019d: JMP 0x2000:5c7f 
25ae:019f: MOV SP,BP 
25ae:01a1: POP BP 
25ae:01a2: RETF 
