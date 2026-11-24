18dd:0bbe: PUSH BP 
18dd:0bbf: MOV BP,SP 
18dd:0bc1: SUB SP,0x6 
18dd:0bc4: PUSH CS 
18dd:0bc5: CALL 0x1000:904f 
18dd:0bc8: PUSH CS 
18dd:0bc9: CALL 0x1000:8ffa 
18dd:0bcc: MOV AH,0x0 
18dd:0bce: MOV DX,0x34 
18dd:0bd1: MUL DX 
18dd:0bd3: MOV BX,AX 
18dd:0bd5: ADD BX,0x2e54 
18dd:0bd9: MOV AX,DS 
18dd:0bdb: MOV ES,AX 
18dd:0bdd: MOV word ptr [BP + -0x2],ES 
18dd:0be0: MOV word ptr [BP + -0x4],BX 
18dd:0be3: MOV AX,word ptr ES:[BX] 
18dd:0be6: MOV [0x2e1e],AX 
18dd:0be9: MOV AX,word ptr ES:[BX + 0x2] 
18dd:0bed: MOV [0x2e20],AX 
18dd:0bf0: MOV AX,[0x3d46] 
18dd:0bf3: MOV word ptr [BP + -0x6],AX 
18dd:0bf6: PUSH CS 
18dd:0bf7: CALL 0x1000:8ffa 
18dd:0bfa: MOV AH,0x0 
18dd:0bfc: MOV [0x3d46],AX 
18dd:0bff: CMP word ptr [BP + -0x6],0x0 
18dd:0c03: JZ 0x1000:99df 
18dd:0c05: OR AX,AX 
18dd:0c07: JNZ 0x1000:99df 
18dd:0c09: MOV word ptr [0x3d38],0x1 
18dd:0c0f: MOV SP,BP 
18dd:0c11: POP BP 
18dd:0c12: RETF 
