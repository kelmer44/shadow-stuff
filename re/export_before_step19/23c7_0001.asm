23c7:0001: PUSH BP 
23c7:0002: MOV BP,SP 
23c7:0004: SUB SP,0x8 
23c7:0007: LES BX,[BP + 0xa] 
23c7:000a: MOV word ptr [BP + -0x6],ES 
23c7:000d: MOV word ptr [BP + -0x8],BX 
23c7:0010: LES BX,[BP + 0x6] 
23c7:0013: MOV word ptr [BP + -0x2],ES 
23c7:0016: MOV word ptr [BP + -0x4],BX 
23c7:0019: JMP 0x2000:3c8b 
23c7:001b: LES BX,[BP + -0x8] 
23c7:001e: INC word ptr [BP + -0x8] 
23c7:0021: MOV AL,byte ptr ES:[BX] 
23c7:0024: LES BX,[BP + -0x4] 
23c7:0027: INC word ptr [BP + -0x4] 
23c7:002a: MOV byte ptr ES:[BX],AL 
23c7:002d: OR AL,AL 
23c7:002f: JNZ 0x2000:3c8b 
23c7:0031: LES BX,[BP + 0x6] 
23c7:0034: MOV word ptr [BP + -0x2],ES 
23c7:0037: MOV word ptr [BP + -0x4],BX 
23c7:003a: JMP 0x2000:3cba 
23c7:003c: LES BX,[BP + -0x4] 
23c7:003f: INC word ptr [BP + -0x4] 
23c7:0042: CMP byte ptr ES:[BX],0x2e 
23c7:0046: JNZ 0x2000:3cba 
23c7:0048: JMP 0x2000:3ce4 
23c7:004a: LES BX,[BP + -0x4] 
23c7:004d: CMP byte ptr ES:[BX],0x0 
23c7:0051: JNZ 0x2000:3cac 
23c7:0053: LES BX,[BP + 0xe] 
23c7:0056: MOV word ptr [BP + -0x6],ES 
23c7:0059: MOV word ptr [BP + -0x8],BX 
23c7:005c: JMP 0x2000:3cce 
23c7:005e: LES BX,[BP + -0x8] 
23c7:0061: INC word ptr [BP + -0x8] 
23c7:0064: MOV AL,byte ptr ES:[BX] 
23c7:0067: LES BX,[BP + -0x4] 
23c7:006a: INC word ptr [BP + -0x4] 
23c7:006d: MOV byte ptr ES:[BX],AL 
23c7:0070: OR AL,AL 
23c7:0072: JNZ 0x2000:3cce 
23c7:0074: MOV SP,BP 
23c7:0076: POP BP 
23c7:0077: RETF 
