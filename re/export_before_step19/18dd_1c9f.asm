18dd:1c9f: PUSH BP 
18dd:1ca0: MOV BP,SP 
18dd:1ca2: SUB SP,0x2 
18dd:1ca5: PUSH CS 
18dd:1ca6: CALL 0x1000:904f 
18dd:1ca9: PUSH CS 
18dd:1caa: CALL 0x1000:8ffa 
18dd:1cad: MOV byte ptr [BP + -0x1],AL 
18dd:1cb0: CMP byte ptr [BP + -0x1],0x0 
18dd:1cb4: JNZ 0x1000:aaa1 
18dd:1cb6: MOV word ptr [0x6098],0x0 
18dd:1cbc: MOV word ptr [0x2e28],0xf 
18dd:1cc2: PUSH DS 
18dd:1cc3: MOV AX,0x2e54 
18dd:1cc6: PUSH AX 
18dd:1cc7: CALLF 0x1000:7ae2 
18dd:1ccc: ADD SP,0x4 
18dd:1ccf: JMP 0x1000:aab2 
18dd:1cd1: MOV AL,byte ptr [BP + -0x1] 
18dd:1cd4: MOV AH,0x0 
18dd:1cd6: MOV BX,AX 
18dd:1cd8: SHL BX,0x1 
18dd:1cda: MOV AX,word ptr [BX + 0x4570] 
18dd:1cde: OR word ptr [0x2e28],AX 
18dd:1ce2: MOV SP,BP 
18dd:1ce4: POP BP 
18dd:1ce5: RETF 
