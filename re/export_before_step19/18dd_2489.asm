18dd:2489: PUSH BP 
18dd:248a: MOV BP,SP 
18dd:248c: MOV AX,word ptr [BP + 0x6] 
18dd:248f: MOV [0x5eea],AX 
18dd:2492: MOV DX,0x16 
18dd:2495: MUL DX 
18dd:2497: MOV BX,AX 
18dd:2499: ADD BX,0x3110 
18dd:249d: MOV AX,DS 
18dd:249f: MOV ES,AX 
18dd:24a1: MOV word ptr [0x5e88],ES 
18dd:24a5: MOV word ptr [0x5e86],BX 
18dd:24a9: MOV word ptr [0x60c6],0x0 
18dd:24af: TEST byte ptr ES:[BX + 0x9],0x20 
18dd:24b4: JZ 0x1000:b289 
18dd:24b6: JMP 0x1000:b31b 
18dd:24b9: TEST byte ptr ES:[BX + 0x9],0x8 
18dd:24be: JZ 0x1000:b296 
18dd:24c0: PUSH CS 
18dd:24c1: CALL 0x1000:ae98 
18dd:24c4: MOV SP,BP 
18dd:24c6: LES BX,[0x5e86] 
18dd:24ca: TEST byte ptr ES:[BX + 0x9],0x2 
18dd:24cf: JZ 0x1000:b2a7 
18dd:24d1: PUSH CS 
18dd:24d2: CALL 0x1000:b009 
18dd:24d5: MOV SP,BP 
18dd:24d7: LES BX,[0x5e86] 
18dd:24db: TEST byte ptr ES:[BX + 0x9],0x1 
18dd:24e0: JZ 0x1000:b2b8 
18dd:24e2: PUSH CS 
18dd:24e3: CALL 0x1000:af9c 
18dd:24e6: MOV SP,BP 
18dd:24e8: LES BX,[0x5e86] 
18dd:24ec: TEST byte ptr ES:[BX + 0x9],0x4 
18dd:24f1: JZ 0x1000:b2c9 
18dd:24f3: PUSH CS 
18dd:24f4: CALL 0x1000:af5b 
18dd:24f7: MOV SP,BP 
18dd:24f9: LES BX,[0x5e86] 
18dd:24fd: TEST byte ptr ES:[BX + 0x9],0x10 
18dd:2502: JZ 0x1000:b2da 
18dd:2504: PUSH CS 
18dd:2505: CALL 0x1000:b0c5 
18dd:2508: MOV SP,BP 
18dd:250a: LES BX,[0x5e86] 
18dd:250e: TEST byte ptr ES:[BX + 0x9],0x40 
18dd:2513: JZ 0x1000:b314 
18dd:2515: PUSH CS 
18dd:2516: CALL 0x1000:b031 
18dd:2519: MOV SP,BP 
18dd:251b: JMP 0x1000:b314 
18dd:251d: LES BX,[0x5e86] 
18dd:2521: LES BX,ES:[BX + 0x4] 
18dd:2525: CMP byte ptr ES:[BX],0x67 
18dd:2529: JA 0x1000:b314 
18dd:252b: LES BX,[0x5e86] 
18dd:252f: LES BX,ES:[BX + 0x4] 
18dd:2533: MOV AL,byte ptr ES:[BX] 
18dd:2536: MOV AH,0x0 
18dd:2538: MOV BX,AX 
18dd:253a: SHL BX,0x1 
18dd:253c: SHL BX,0x1 
18dd:253e: CALLF [BX + 0x43b8] 
18dd:2542: MOV SP,BP 
18dd:2544: CMP word ptr [0x60c6],0x0 
18dd:2549: JZ 0x1000:b2ed 
18dd:254b: POP BP 
18dd:254c: RETF 
