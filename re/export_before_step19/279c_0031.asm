279c:0031: PUSH BP 
279c:0032: MOV BP,SP 
279c:0034: PUSH SI 
279c:0035: PUSH DI 
279c:0036: PUSH DS 
279c:0037: LDS SI,[BP + 0xe] 
279c:003a: PUSH word ptr [SI] 
279c:003c: PUSH word ptr [SI + 0x6] 
279c:003f: LDS SI,[BP + 0x6] 
279c:0042: MOV AX,word ptr [SI] 
279c:0044: MOV BX,word ptr [SI + 0x2] 
279c:0047: MOV CX,word ptr [SI + 0x4] 
279c:004a: MOV DX,word ptr [SI + 0x6] 
279c:004d: MOV DI,word ptr [SI + 0xa] 
279c:0050: MOV SI,word ptr [SI + 0x8] 
279c:0053: POP DS 
279c:0054: POP ES 
279c:0055: PUSH BP 
279c:0056: INT 0x21 
279c:0058: POP BP 
279c:0059: PUSHF 
279c:005a: PUSHF 
279c:005b: PUSH SI 
279c:005c: PUSH DS 
279c:005d: PUSH ES 
279c:005e: LDS SI,[BP + 0xe] 
279c:0061: POP word ptr [SI] 
279c:0063: POP word ptr [SI + 0x6] 
279c:0066: LDS SI,[BP + 0xa] 
279c:0069: POP word ptr [SI + 0x8] 
279c:006c: POP word ptr [SI + 0xe] 
279c:006f: POP word ptr [SI + 0xc] 
279c:0072: AND word ptr [SI + 0xc],0x1 
279c:0076: MOV word ptr [SI + 0xa],DI 
279c:0079: MOV word ptr [SI + 0x6],DX 
279c:007c: MOV word ptr [SI + 0x4],CX 
279c:007f: MOV word ptr [SI + 0x2],BX 
279c:0082: MOV word ptr [SI],AX 
279c:0084: POP DS 
279c:0085: JZ 0x2000:7a4f 
279c:0087: PUSH AX 
279c:0088: PUSH AX 
279c:0089: CALLF 0x2000:5a4a 
279c:008e: POP AX 
279c:008f: JMP 0x2000:7a51 
279c:0091: POP DI 
279c:0092: POP SI 
279c:0093: POP BP 
279c:0094: RETF 
