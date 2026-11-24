18dd:218b: PUSH BP 
18dd:218c: MOV BP,SP 
18dd:218e: SUB SP,0x4 
18dd:2191: LES BX,[0x5e86] 
18dd:2195: MOV AL,byte ptr ES:[BX + 0x8] 
18dd:2199: CBW 
18dd:219a: PUSH AX 
18dd:219b: PUSH CS 
18dd:219c: CALL 0x1000:8e7c 
18dd:219f: INC SP 
18dd:21a0: INC SP 
18dd:21a1: MOV word ptr [BP + -0x2],DX 
18dd:21a4: MOV word ptr [BP + -0x4],AX 
18dd:21a7: LES BX,[BP + -0x4] 
18dd:21aa: MOV AX,word ptr ES:[BX + 0xe] 
18dd:21ae: MOV DX,word ptr ES:[BX + 0x12] 
18dd:21b2: DEC DX 
18dd:21b3: CMP AX,DX 
18dd:21b5: JNZ 0x1000:af92 
18dd:21b7: LES BX,[0x5e86] 
18dd:21bb: AND byte ptr ES:[BX + 0x9],0xfb 
18dd:21c0: JMP 0x1000:af98 
18dd:21c2: MOV word ptr [0x60c6],0x1 
18dd:21c8: MOV SP,BP 
18dd:21ca: POP BP 
18dd:21cb: RETF 
