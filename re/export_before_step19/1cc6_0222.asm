1cc6:0222: PUSH BP 
1cc6:0223: MOV BP,SP 
1cc6:0225: LES BX,[BP + 0x6] 
1cc6:0228: TEST word ptr ES:[BX + 0x22],0x3 
1cc6:022e: JZ 0x1000:ceae 
1cc6:0230: TEST word ptr ES:[BX + 0x22],0x4 
1cc6:0236: JNZ 0x1000:ceae 
1cc6:0238: MOV AX,word ptr ES:[BX + 0x24] 
1cc6:023c: MOV word ptr ES:[BX + 0x28],AX 
1cc6:0240: MOV AX,word ptr ES:[BX + 0x26] 
1cc6:0244: MOV word ptr ES:[BX + 0x2a],AX 
1cc6:0248: OR word ptr ES:[BX + 0x22],0x4 
1cc6:024e: POP BP 
1cc6:024f: RETF 
