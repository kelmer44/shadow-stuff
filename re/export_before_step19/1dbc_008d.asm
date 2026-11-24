1dbc:008d: PUSH BP 
1dbc:008e: MOV BP,SP 
1dbc:0090: MOV AX,0x97 
1dbc:0093: PUSH AX 
1dbc:0094: PUSH word ptr [BP + 0x8] 
1dbc:0097: PUSH word ptr [BP + 0xa] 
1dbc:009a: PUSH word ptr [BP + 0x8] 
1dbc:009d: PUSH word ptr [BP + 0x6] 
1dbc:00a0: CALLF 0x2000:4d5a 
1dbc:00a5: MOV SP,BP 
1dbc:00a7: MOV AX,0x97 
1dbc:00aa: PUSH AX 
1dbc:00ab: PUSH word ptr [BP + 0xc] 
1dbc:00ae: PUSH word ptr [BP + 0xa] 
1dbc:00b1: PUSH word ptr [BP + 0x8] 
1dbc:00b4: PUSH word ptr [BP + 0xa] 
1dbc:00b7: CALLF 0x2000:4d5a 
1dbc:00bc: MOV SP,BP 
1dbc:00be: MOV AX,0x97 
1dbc:00c1: PUSH AX 
1dbc:00c2: PUSH word ptr [BP + 0xc] 
1dbc:00c5: PUSH word ptr [BP + 0x6] 
1dbc:00c8: PUSH word ptr [BP + 0x8] 
1dbc:00cb: PUSH word ptr [BP + 0x6] 
1dbc:00ce: CALLF 0x2000:4d5a 
1dbc:00d3: MOV SP,BP 
1dbc:00d5: MOV AX,0x9f 
1dbc:00d8: PUSH AX 
1dbc:00d9: MOV AX,word ptr [BP + 0x8] 
1dbc:00dc: INC AX 
1dbc:00dd: PUSH AX 
1dbc:00de: MOV AX,word ptr [BP + 0xa] 
1dbc:00e1: ADD AX,0xfffe 
1dbc:00e4: PUSH AX 
1dbc:00e5: MOV AX,word ptr [BP + 0x8] 
1dbc:00e8: INC AX 
1dbc:00e9: PUSH AX 
1dbc:00ea: MOV AX,word ptr [BP + 0x6] 
1dbc:00ed: INC AX 
1dbc:00ee: PUSH AX 
1dbc:00ef: CALLF 0x2000:4d5a 
1dbc:00f4: MOV SP,BP 
1dbc:00f6: MOV AX,0x9a 
1dbc:00f9: PUSH AX 
1dbc:00fa: MOV AX,word ptr [BP + 0xc] 
1dbc:00fd: DEC AX 
1dbc:00fe: PUSH AX 
1dbc:00ff: MOV AX,word ptr [BP + 0xa] 
1dbc:0102: DEC AX 
1dbc:0103: PUSH AX 
1dbc:0104: MOV AX,word ptr [BP + 0x8] 
1dbc:0107: INC AX 
1dbc:0108: PUSH AX 
1dbc:0109: MOV AX,word ptr [BP + 0xa] 
1dbc:010c: DEC AX 
1dbc:010d: PUSH AX 
1dbc:010e: CALLF 0x2000:4d5a 
1dbc:0113: MOV SP,BP 
1dbc:0115: MOV AX,0x9e 
1dbc:0118: PUSH AX 
1dbc:0119: MOV AX,word ptr [BP + 0xc] 
1dbc:011c: DEC AX 
1dbc:011d: PUSH AX 
1dbc:011e: MOV AX,word ptr [BP + 0x6] 
1dbc:0121: INC AX 
1dbc:0122: PUSH AX 
1dbc:0123: MOV AX,word ptr [BP + 0x8] 
1dbc:0126: INC AX 
1dbc:0127: INC AX 
1dbc:0128: PUSH AX 
1dbc:0129: MOV AX,word ptr [BP + 0x6] 
1dbc:012c: INC AX 
1dbc:012d: PUSH AX 
1dbc:012e: CALLF 0x2000:4d5a 
1dbc:0133: MOV SP,BP 
1dbc:0135: MOV AX,0x99 
1dbc:0138: PUSH AX 
1dbc:0139: PUSH word ptr [BP + 0xc] 
1dbc:013c: MOV AX,word ptr [BP + 0xa] 
1dbc:013f: DEC AX 
1dbc:0140: PUSH AX 
1dbc:0141: PUSH word ptr [BP + 0xc] 
1dbc:0144: MOV AX,word ptr [BP + 0x6] 
1dbc:0147: INC AX 
1dbc:0148: PUSH AX 
1dbc:0149: CALLF 0x2000:4d5a 
1dbc:014e: MOV SP,BP 
1dbc:0150: PUSH word ptr [BP + 0xe] 
1dbc:0153: MOV AX,word ptr [BP + 0xc] 
1dbc:0156: DEC AX 
1dbc:0157: PUSH AX 
1dbc:0158: MOV AX,word ptr [BP + 0xa] 
1dbc:015b: ADD AX,0xfffe 
1dbc:015e: PUSH AX 
1dbc:015f: MOV AX,word ptr [BP + 0x8] 
1dbc:0162: INC AX 
1dbc:0163: INC AX 
1dbc:0164: PUSH AX 
1dbc:0165: MOV AX,word ptr [BP + 0x6] 
1dbc:0168: INC AX 
1dbc:0169: INC AX 
1dbc:016a: PUSH AX 
1dbc:016b: CALLF 0x2000:501a 
1dbc:0170: MOV SP,BP 
1dbc:0172: POP BP 
1dbc:0173: RETF 
