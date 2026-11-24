18dd:1ac4: PUSH BP 
18dd:1ac5: MOV BP,SP 
18dd:1ac7: SUB SP,0xc 
18dd:1aca: PUSH CS 
18dd:1acb: CALL 0x1000:904f 
18dd:1ace: MOV AL,[0x3542] 
18dd:1ad1: MOV AH,0x0 
18dd:1ad3: MOV word ptr [BP + -0xa],AX 
18dd:1ad6: MOV BX,AX 
18dd:1ad8: SHL BX,0x1 
18dd:1ada: SHL BX,0x1 
18dd:1adc: ADD BX,0x3544 
18dd:1ae0: MOV AX,DS 
18dd:1ae2: MOV ES,AX 
18dd:1ae4: MOV word ptr [BP + -0x2],ES 
18dd:1ae7: MOV word ptr [BP + -0x4],BX 
18dd:1aea: PUSH CS 
18dd:1aeb: CALL 0x1000:8ffa 
18dd:1aee: MOV AH,0x0 
18dd:1af0: MOV word ptr [BP + -0x8],AX 
18dd:1af3: PUSH CS 
18dd:1af4: CALL 0x1000:8ffa 
18dd:1af7: MOV AH,0x0 
18dd:1af9: MOV word ptr [BP + -0x6],AX 
18dd:1afc: MOV word ptr [BP + -0xc],0x0 
18dd:1b01: JMP 0x1000:a8f9 
18dd:1b03: SUB word ptr [BP + -0x4],0x4 
18dd:1b07: LES BX,[BP + -0x4] 
18dd:1b0a: MOV AL,byte ptr ES:[BX] 
18dd:1b0d: MOV AH,0x0 
18dd:1b0f: CMP AX,word ptr [BP + -0x8] 
18dd:1b12: JNZ 0x1000:a8f6 
18dd:1b14: MOV AL,byte ptr ES:[BX + 0x1] 
18dd:1b18: MOV AH,0x0 
18dd:1b1a: CMP AX,word ptr [BP + -0x6] 
18dd:1b1d: JNZ 0x1000:a8f6 
18dd:1b1f: MOV AL,byte ptr ES:[BX] 
18dd:1b22: MOV byte ptr ES:[BX + 0x2],AL 
18dd:1b26: INC word ptr [BP + -0xc] 
18dd:1b29: MOV AX,word ptr [BP + -0xc] 
18dd:1b2c: CMP AX,word ptr [BP + -0xa] 
18dd:1b2f: JL 0x1000:a8d3 
18dd:1b31: MOV SP,BP 
18dd:1b33: POP BP 
18dd:1b34: RETF 
