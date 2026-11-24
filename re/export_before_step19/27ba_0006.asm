27ba:0006: PUSH BP 
27ba:0007: MOV BP,SP 
27ba:0009: PUSH SI 
27ba:000a: PUSH word ptr [BP + 0xc] 
27ba:000d: PUSH word ptr [BP + 0xa] 
27ba:0010: CALLF 0x2000:68be 
27ba:0015: POP CX 
27ba:0016: POP CX 
27ba:0017: MOV SI,AX 
27ba:0019: MOV AX,SI 
27ba:001b: INC AX 
27ba:001c: PUSH AX 
27ba:001d: PUSH word ptr [BP + 0xc] 
27ba:0020: PUSH word ptr [BP + 0xa] 
27ba:0023: PUSH word ptr [BP + 0x8] 
27ba:0026: PUSH word ptr [BP + 0x6] 
27ba:0029: CALLF 0x2000:6934 
27ba:002e: ADD SP,0xa 
27ba:0031: MOV DX,word ptr [BP + 0x8] 
27ba:0034: MOV AX,word ptr [BP + 0x6] 
27ba:0037: ADD AX,SI 
27ba:0039: JMP 0x2000:7bdb 
27ba:003b: POP SI 
27ba:003c: POP BP 
27ba:003d: RETF 
