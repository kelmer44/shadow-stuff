112a:37bf: PUSH CS 
112a:37c0: CALL 0x1000:12bc 
112a:37c3: CMP word ptr [0x3d50],0x0 
112a:37c8: JZ 0x1000:4a6d 
112a:37ca: JMP 0x1000:4b12 
112a:37cd: CMP word ptr [0x2e28],0x0 
112a:37d2: JZ 0x1000:4a77 
112a:37d4: JMP 0x1000:4b12 
112a:37d7: CMP word ptr [0x3d54],0x0 
112a:37dc: JZ 0x1000:4a81 
112a:37de: JMP 0x1000:4b12 
112a:37e1: CMP byte ptr [0x4626],0x0 
112a:37e6: JZ 0x1000:4a8b 
112a:37e8: JMP 0x1000:4b12 
112a:37eb: MOV BX,word ptr [0x4270] 
112a:37ef: SHL BX,0x1 
112a:37f1: CMP word ptr [BX + 0x3b2a],0x1 
112a:37f6: JNZ 0x1000:4a9b 
112a:37f8: JMP 0x1000:4b12 
112a:37fb: MOV BX,word ptr [0x4272] 
112a:37ff: SHL BX,0x1 
112a:3801: CMP word ptr [BX + 0x3b2a],0x1 
112a:3806: JNZ 0x1000:4aab 
112a:3808: JMP 0x1000:4b12 
112a:380b: MOV BX,word ptr [0x4272] 
112a:380f: SHL BX,0x1 
112a:3811: CMP word ptr [BX + 0x3b2a],0x2 
112a:3816: JZ 0x1000:4b12 
112a:3818: CMP word ptr [0x2df2],0x0 
112a:381d: JNZ 0x1000:4af3 
112a:381f: CMP word ptr [0x2df8],0x0 
112a:3824: JL 0x1000:4acd 
112a:3826: CMP word ptr [0x2df8],0x16 
112a:382b: JLE 0x1000:4ae9 
112a:382d: CMP word ptr [0x2df8],0x1e 
112a:3832: JL 0x1000:4adb 
112a:3834: CMP word ptr [0x2df8],0x34 
112a:3839: JLE 0x1000:4ae9 
112a:383b: CMP word ptr [0x2df8],0x3c 
112a:3840: JL 0x1000:4af3 
112a:3842: CMP word ptr [0x2df8],0x52 
112a:3847: JG 0x1000:4af3 
112a:3849: PUSH CS 
112a:384a: CALL 0x1000:4582 
112a:384d: MOV word ptr [0x392a],0x1 
112a:3853: CMP word ptr [0x2df2],0x6 
112a:3858: JNZ 0x1000:4b12 
112a:385a: CMP word ptr [0x2df8],0x0 
112a:385f: JL 0x1000:4b12 
112a:3861: CMP word ptr [0x2df8],0x16 
112a:3866: JG 0x1000:4b12 
112a:3868: PUSH CS 
112a:3869: CALL 0x1000:4582 
112a:386c: MOV word ptr [0x392a],0x1 
112a:3872: RETF 
