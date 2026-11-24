18dd:1b35: PUSH BP 
18dd:1b36: MOV BP,SP 
18dd:1b38: SUB SP,0x1c 
18dd:1b3b: MOV word ptr [BP + -0x1a],DS 
18dd:1b3e: MOV word ptr [BP + -0x1c],0x2e54 
18dd:1b43: MOV BX,SS 
18dd:1b45: MOV ES,BX 
18dd:1b47: LEA BX,[BP + -0x18] 
18dd:1b4a: MOV word ptr [BP + -0xe],ES 
18dd:1b4d: MOV word ptr [BP + -0x10],BX 
18dd:1b50: MOV BX,SS 
18dd:1b52: MOV ES,BX 
18dd:1b54: LEA BX,[BP + -0xc] 
18dd:1b57: MOV word ptr [BP + -0x2],ES 
18dd:1b5a: MOV word ptr [BP + -0x4],BX 
18dd:1b5d: MOV AX,word ptr [BP + 0x6] 
18dd:1b60: LES BX,[BP + -0x10] 
18dd:1b63: MOV word ptr ES:[BX],AX 
18dd:1b66: ADD word ptr [BP + -0x10],0x2 
18dd:1b6a: MOV AX,word ptr [BP + 0x8] 
18dd:1b6d: MOV BX,word ptr [BP + -0x10] 
18dd:1b70: MOV word ptr ES:[BX],AX 
18dd:1b73: ADD word ptr [BP + -0x10],0x2 
18dd:1b77: MOV AX,word ptr [BP + 0xa] 
18dd:1b7a: MOV BX,word ptr [BP + -0x10] 
18dd:1b7d: MOV word ptr ES:[BX],AX 
18dd:1b80: ADD word ptr [BP + -0x10],0x2 
18dd:1b84: MOV AX,word ptr [BP + 0xc] 
18dd:1b87: MOV BX,word ptr [BP + -0x10] 
18dd:1b8a: MOV word ptr ES:[BX],AX 
18dd:1b8d: ADD word ptr [BP + -0x10],0x2 
18dd:1b91: LES BX,[BP + -0x1c] 
18dd:1b94: MOV AL,byte ptr ES:[BX + 0x15] 
18dd:1b98: MOV AH,0x0 
18dd:1b9a: MOV DX,word ptr ES:[BX] 
18dd:1b9d: SUB DX,AX 
18dd:1b9f: LES BX,[BP + -0x4] 
18dd:1ba2: MOV word ptr ES:[BX],DX 
18dd:1ba5: ADD word ptr [BP + -0x4],0x2 
18dd:1ba9: LES BX,[BP + -0x1c] 
18dd:1bac: MOV AX,word ptr ES:[BX + 0x2] 
18dd:1bb0: MOV DL,byte ptr ES:[BX + 0x16] 
18dd:1bb4: MOV DH,0x0 
18dd:1bb6: SUB AX,DX 
18dd:1bb8: LES BX,[BP + -0x4] 
18dd:1bbb: MOV word ptr ES:[BX],AX 
18dd:1bbe: ADD word ptr [BP + -0x4],0x2 
18dd:1bc2: LES BX,[BP + -0x1c] 
18dd:1bc5: MOV AL,byte ptr ES:[BX + 0x15] 
18dd:1bc9: MOV AH,0x0 
18dd:1bcb: ADD AX,word ptr ES:[BX] 
18dd:1bce: LES BX,[BP + -0x4] 
18dd:1bd1: MOV word ptr ES:[BX],AX 
18dd:1bd4: ADD word ptr [BP + -0x4],0x2 
18dd:1bd8: LES BX,[BP + -0x1c] 
18dd:1bdb: MOV AX,word ptr ES:[BX + 0x2] 
18dd:1bdf: LES BX,[BP + -0x4] 
18dd:1be2: MOV word ptr ES:[BX],AX 
18dd:1be5: ADD word ptr [BP + -0x4],0x2 
18dd:1be9: PUSH SS 
18dd:1bea: LEA AX,[BP + -0xc] 
18dd:1bed: PUSH AX 
18dd:1bee: PUSH SS 
18dd:1bef: LEA AX,[BP + -0x18] 
18dd:1bf2: PUSH AX 
18dd:1bf3: CALLF 0x2000:34ae 
18dd:1bf8: ADD SP,0x8 
18dd:1bfb: MOV AH,0x0 
18dd:1bfd: MOV SP,BP 
18dd:1bff: POP BP 
18dd:1c00: RETF 
