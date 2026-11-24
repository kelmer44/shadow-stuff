168f:1d68: PUSH BP 
168f:1d69: MOV BP,SP 
168f:1d6b: LES BX,[BP + 0x8] 
168f:1d6e: MOV AL,byte ptr ES:[BX + 0x17] 
168f:1d72: MOV AH,0x0 
168f:1d74: CMP AX,0x1 
168f:1d77: JZ 0x1000:8675 
168f:1d79: CMP AX,0x2 
168f:1d7c: JZ 0x1000:8675 
168f:1d7e: CMP AX,0x6 
168f:1d81: JZ 0x1000:8686 
168f:1d83: JMP 0x1000:86c2 
168f:1d85: PUSH word ptr [BP + 0xa] 
168f:1d88: PUSH word ptr [BP + 0x8] 
168f:1d8b: PUSH word ptr [BP + 0x6] 
168f:1d8e: PUSH CS 
168f:1d8f: CALL 0x1000:84e0 
168f:1d92: MOV SP,BP 
168f:1d94: JMP 0x1000:86d1 
168f:1d96: LES BX,[BP + 0x8] 
168f:1d99: CMP byte ptr ES:[BX + 0x19],0x6 
168f:1d9e: JNZ 0x1000:86c2 
168f:1da0: CMP byte ptr ES:[BX + 0x18],0x0 
168f:1da5: JNZ 0x1000:86c2 
168f:1da7: MOV byte ptr ES:[BX + 0x19],0x0 
168f:1dac: PUSH word ptr [BP + 0xa] 
168f:1daf: PUSH BX 
168f:1db0: PUSH CS 
168f:1db1: CALL 0x1000:7ae2 
168f:1db4: MOV SP,BP 
168f:1db6: LES BX,[BP + 0x8] 
168f:1db9: CMP byte ptr ES:[BX + 0xa],0x1 
168f:1dbe: JNZ 0x1000:86d1 
168f:1dc0: PUSH word ptr ES:[BX + 0x1a] 
168f:1dc4: PUSH DS 
168f:1dc5: MOV AX,0x2e54 
168f:1dc8: PUSH AX 
168f:1dc9: CALLF 0x1000:db85 
168f:1dce: MOV SP,BP 
168f:1dd0: JMP 0x1000:86d1 
168f:1dd2: PUSH word ptr [BP + 0xa] 
168f:1dd5: PUSH word ptr [BP + 0x8] 
168f:1dd8: PUSH word ptr [BP + 0x6] 
168f:1ddb: PUSH CS 
168f:1ddc: CALL 0x1000:85af 
168f:1ddf: MOV SP,BP 
168f:1de1: POP BP 
168f:1de2: RETF 
