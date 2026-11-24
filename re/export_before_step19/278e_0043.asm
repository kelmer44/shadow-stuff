278e:0043: PUSH BP 
278e:0044: MOV BP,SP 
278e:0046: SUB SP,0xe 
278e:0049: PUSH SI 
278e:004a: PUSH DI 
278e:004b: PUSH DS 
278e:004c: LEA CX,[BP + -0xa] 
278e:004f: MOV word ptr [BP + -0xe],CX 
278e:0052: MOV word ptr [BP + -0xc],SS 
278e:0055: MOV byte ptr [BP + -0xa],0x55 
278e:0059: MOV byte ptr [BP + -0x9],0xcd 
278e:005d: MOV AX,word ptr [BP + 0x6] 
278e:0060: MOV byte ptr [BP + -0x8],AL 
278e:0063: MOV word ptr [BP + -0x7],0xcb5d 
278e:0068: CMP AL,0x25 
278e:006a: JC 0x2000:7961 
278e:006c: CMP AL,0x26 
278e:006e: JA 0x2000:7961 
278e:0070: MOV byte ptr [BP + -0x7],0x36 
278e:0074: MOV word ptr [BP + -0x6],0x68f 
278e:0079: MOV word ptr [BP + -0x4],CX 
278e:007c: MOV word ptr [BP + -0x2],0xcb5d 
278e:0081: LDS SI,[BP + 0x10] 
278e:0084: PUSH word ptr [SI] 
278e:0086: PUSH word ptr [SI + 0x6] 
278e:0089: LDS SI,[BP + 0x8] 
278e:008c: MOV AX,word ptr [SI] 
278e:008e: MOV BX,word ptr [SI + 0x2] 
278e:0091: MOV CX,word ptr [SI + 0x4] 
278e:0094: MOV DX,word ptr [SI + 0x6] 
278e:0097: MOV DI,word ptr [SI + 0xa] 
278e:009a: MOV SI,word ptr [SI + 0x8] 
278e:009d: POP DS 
278e:009e: POP ES 
278e:009f: CALLF [BP + -0xe] 
278e:00a2: PUSHF 
278e:00a3: PUSHF 
278e:00a4: PUSH SI 
278e:00a5: PUSH DS 
278e:00a6: PUSH ES 
278e:00a7: LDS SI,[BP + 0x10] 
278e:00aa: POP word ptr [SI] 
278e:00ac: POP word ptr [SI + 0x6] 
278e:00af: LDS SI,[BP + 0xc] 
278e:00b2: POP word ptr [SI + 0x8] 
278e:00b5: POP word ptr [SI + 0xe] 
278e:00b8: POP word ptr [SI + 0xc] 
278e:00bb: AND word ptr [SI + 0xc],0x1 
278e:00bf: MOV word ptr [SI + 0xa],DI 
278e:00c2: MOV word ptr [SI + 0x6],DX 
278e:00c5: MOV word ptr [SI + 0x4],CX 
278e:00c8: MOV word ptr [SI + 0x2],BX 
278e:00cb: MOV word ptr [SI],AX 
278e:00cd: POP DS 
278e:00ce: JZ 0x2000:79b8 
278e:00d0: PUSH AX 
278e:00d1: PUSH AX 
278e:00d2: CALLF 0x2000:5a4a 
278e:00d7: POP AX 
278e:00d8: JMP 0x2000:79ba 
278e:00da: POP DI 
278e:00db: POP SI 
278e:00dc: MOV SP,BP 
278e:00de: POP BP 
278e:00df: RETF 
