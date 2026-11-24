1cc6:0766: PUSH BP 
1cc6:0767: MOV BP,SP 
1cc6:0769: SUB SP,0x2 
1cc6:076c: MOV word ptr [BP + -0x2],0x0 
1cc6:0771: MOV AX,word ptr [BP + 0xc] 
1cc6:0774: MOV CL,0x8 
1cc6:0776: SHR AX,CL 
1cc6:0778: LES BX,[BP + 0x6] 
1cc6:077b: MOV byte ptr ES:[BX + 0x17],AL 
1cc6:077f: MOV AL,byte ptr [BP + 0xc] 
1cc6:0782: AND AL,0xff 
1cc6:0784: MOV byte ptr ES:[BX + 0x18],AL 
1cc6:0788: CMP word ptr [BP + 0xa],0x0 
1cc6:078c: JNZ 0x1000:d43b 
1cc6:078e: CMP byte ptr ES:[BX + 0x17],0x4 
1cc6:0793: JNZ 0x1000:d43b 
1cc6:0795: MOV AL,byte ptr ES:[BX + 0x18] 
1cc6:0799: MOV AH,0x0 
1cc6:079b: MOV BX,AX 
1cc6:079d: SHL BX,0x1 
1cc6:079f: SHL BX,0x1 
1cc6:07a1: SHL BX,0x1 
1cc6:07a3: ADD BX,0x3090 
1cc6:07a7: MOV AX,DS 
1cc6:07a9: MOV ES,AX 
1cc6:07ab: MOV AL,byte ptr ES:[BX + 0x2] 
1cc6:07af: CBW 
1cc6:07b0: PUSH AX 
1cc6:07b1: LES BX,[BP + 0x6] 
1cc6:07b4: MOV AL,byte ptr ES:[BX + 0x18] 
1cc6:07b8: MOV AH,0x0 
1cc6:07ba: MOV BX,AX 
1cc6:07bc: SHL BX,0x1 
1cc6:07be: SHL BX,0x1 
1cc6:07c0: SHL BX,0x1 
1cc6:07c2: ADD BX,0x3090 
1cc6:07c6: MOV AX,DS 
1cc6:07c8: MOV ES,AX 
1cc6:07ca: MOV AL,byte ptr ES:[BX + 0x1] 
1cc6:07ce: CBW 
1cc6:07cf: PUSH AX 
1cc6:07d0: CALLF 0x1000:7d70 
1cc6:07d5: ADD SP,0x4 
1cc6:07d8: MOV word ptr [BP + -0x2],AX 
1cc6:07db: CMP word ptr [BP + -0x2],0x0 
1cc6:07df: JNZ 0x1000:d460 
1cc6:07e1: XOR AX,AX 
1cc6:07e3: PUSH AX 
1cc6:07e4: PUSH word ptr [BP + 0x8] 
1cc6:07e7: PUSH word ptr [BP + 0x6] 
1cc6:07ea: CALLF 0x1000:79a7 
1cc6:07ef: ADD SP,0x6 
1cc6:07f2: PUSH word ptr [BP + 0x8] 
1cc6:07f5: PUSH word ptr [BP + 0x6] 
1cc6:07f8: CALLF 0x1000:7afd 
1cc6:07fd: ADD SP,0x4 
1cc6:0800: MOV AX,word ptr [BP + -0x2] 
1cc6:0803: MOV SP,BP 
1cc6:0805: POP BP 
1cc6:0806: RETF 
