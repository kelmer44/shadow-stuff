18dd:1a5e: PUSH BP 
18dd:1a5f: MOV BP,SP 
18dd:1a61: SUB SP,0x6 
18dd:1a64: PUSH CS 
18dd:1a65: CALL 0x1000:904f 
18dd:1a68: MOV AL,[0x3542] 
18dd:1a6b: MOV AH,0x0 
18dd:1a6d: MOV word ptr [BP + -0x6],AX 
18dd:1a70: MOV BX,AX 
18dd:1a72: SHL BX,0x1 
18dd:1a74: SHL BX,0x1 
18dd:1a76: ADD BX,0x3544 
18dd:1a7a: MOV AX,DS 
18dd:1a7c: MOV ES,AX 
18dd:1a7e: MOV word ptr [BP + -0x2],ES 
18dd:1a81: MOV word ptr [BP + -0x4],BX 
18dd:1a84: PUSH CS 
18dd:1a85: CALL 0x1000:8ffa 
18dd:1a88: LES BX,[BP + -0x4] 
18dd:1a8b: MOV byte ptr ES:[BX],AL 
18dd:1a8e: INC word ptr [BP + -0x4] 
18dd:1a91: PUSH CS 
18dd:1a92: CALL 0x1000:8ffa 
18dd:1a95: LES BX,[BP + -0x4] 
18dd:1a98: MOV byte ptr ES:[BX],AL 
18dd:1a9b: INC word ptr [BP + -0x4] 
18dd:1a9e: PUSH CS 
18dd:1a9f: CALL 0x1000:8ffa 
18dd:1aa2: LES BX,[BP + -0x4] 
18dd:1aa5: MOV byte ptr ES:[BX],AL 
18dd:1aa8: INC word ptr [BP + -0x4] 
18dd:1aab: PUSH CS 
18dd:1aac: CALL 0x1000:8ffa 
18dd:1aaf: LES BX,[BP + -0x4] 
18dd:1ab2: MOV byte ptr ES:[BX],AL 
18dd:1ab5: INC word ptr [BP + -0x4] 
18dd:1ab8: MOV AL,byte ptr [BP + -0x6] 
18dd:1abb: INC AL 
18dd:1abd: MOV [0x3542],AL 
18dd:1ac0: MOV SP,BP 
18dd:1ac2: POP BP 
18dd:1ac3: RETF 
