1f04:0047: PUSH BP 
1f04:0048: MOV BP,SP 
1f04:004a: ADD word ptr [BP + 0xa],0x2 
1f04:004e: ADC word ptr [BP + 0xc],0x0 
1f04:0052: LES BX,[BP + 0x6] 
1f04:0055: MOV byte ptr ES:[BX],0x0 
1f04:0059: MOV AL,byte ptr [BP + 0xa] 
1f04:005c: AND AL,0xff 
1f04:005e: MOV byte ptr ES:[BX + 0x1b],AL 
1f04:0062: MOV DX,word ptr [BP + 0xc] 
1f04:0065: MOV AX,word ptr [BP + 0xa] 
1f04:0068: AND AX,0xff00 
1f04:006b: AND DX,0x0 
1f04:006f: MOV CL,0x8 
1f04:0071: CALLF 0x1000:0531 
1f04:0076: LES BX,[BP + 0x6] 
1f04:0079: MOV byte ptr ES:[BX + 0x1c],AL 
1f04:007d: MOV DX,word ptr [BP + 0xc] 
1f04:0080: MOV AX,word ptr [BP + 0xa] 
1f04:0083: AND AX,0x0 
1f04:0086: AND DX,0xff 
1f04:008a: MOV byte ptr ES:[BX + 0x1d],DL 
1f04:008e: MOV AX,0x20 
1f04:0091: PUSH AX 
1f04:0092: PUSH word ptr [BP + 0x8] 
1f04:0095: PUSH BX 
1f04:0096: PUSH word ptr [0x5e94] 
1f04:009a: PUSH word ptr [0x5e92] 
1f04:009e: CALLF 0x2000:6934 
1f04:00a3: MOV SP,BP 
1f04:00a5: POP BP 
1f04:00a6: RETF 
