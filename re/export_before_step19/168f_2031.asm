168f:2031: PUSH BP 
168f:2032: MOV BP,SP 
168f:2034: SUB SP,0x8 
168f:2037: SUB word ptr [BP + 0x8],0xe 
168f:203b: MOV AX,word ptr [BP + 0xa] 
168f:203e: SUB AX,word ptr [BP + 0x6] 
168f:2041: MOV word ptr [BP + -0x8],AX 
168f:2044: MOV AX,word ptr [BP + 0xc] 
168f:2047: SUB AX,word ptr [BP + 0x8] 
168f:204a: MOV word ptr [BP + -0x6],AX 
168f:204d: MOV AX,word ptr [BP + 0x6] 
168f:2050: XOR DX,DX 
168f:2052: MOV BX,word ptr [BP + 0xa] 
168f:2055: XOR CX,CX 
168f:2057: SUB AX,BX 
168f:2059: SBB DX,CX 
168f:205b: PUSH DX 
168f:205c: PUSH AX 
168f:205d: CALLF 0x2000:7afa 
168f:2062: ADD SP,0x4 
168f:2065: MOV word ptr [BP + -0x4],AX 
168f:2068: MOV AX,word ptr [BP + 0x8] 
168f:206b: XOR DX,DX 
168f:206d: MOV BX,word ptr [BP + 0xc] 
168f:2070: XOR CX,CX 
168f:2072: SUB AX,BX 
168f:2074: SBB DX,CX 
168f:2076: PUSH DX 
168f:2077: PUSH AX 
168f:2078: CALLF 0x2000:7afa 
168f:207d: ADD SP,0x4 
168f:2080: MOV word ptr [BP + -0x2],AX 
168f:2083: CMP word ptr [BP + -0x8],0x0 
168f:2087: JNZ 0x1000:8982 
168f:2089: CMP word ptr [BP + -0x6],0x0 
168f:208d: JNZ 0x1000:8982 
168f:208f: JMP 0x1000:89ea 
168f:2092: CMP word ptr [BP + -0x6],0x0 
168f:2096: JLE 0x1000:899b 
168f:2098: MOV AX,word ptr [BP + -0x6] 
168f:209b: CMP AX,word ptr [BP + -0x4] 
168f:209e: JBE 0x1000:899b 
168f:20a0: CMP word ptr [BP + -0x2],0x2 
168f:20a4: JBE 0x1000:899b 
168f:20a6: MOV AX,0x3 
168f:20a9: JMP 0x1000:89ec 
168f:20ab: CMP word ptr [BP + -0x6],0x0 
168f:20af: JGE 0x1000:89b6 
168f:20b1: MOV AX,word ptr [BP + -0x6] 
168f:20b4: NEG AX 
168f:20b6: CMP AX,word ptr [BP + -0x4] 
168f:20b9: JLE 0x1000:89b6 
168f:20bb: CMP word ptr [BP + -0x2],0x2 
168f:20bf: JBE 0x1000:89b6 
168f:20c1: MOV AX,0x1 
168f:20c4: JMP 0x1000:89ec 
168f:20c6: CMP word ptr [BP + -0x8],0x0 
168f:20ca: JLE 0x1000:89cf 
168f:20cc: MOV AX,word ptr [BP + -0x8] 
168f:20cf: CMP AX,word ptr [BP + -0x2] 
168f:20d2: JBE 0x1000:89cf 
168f:20d4: CMP word ptr [BP + -0x4],0x2 
168f:20d8: JBE 0x1000:89cf 
168f:20da: MOV AX,0x2 
168f:20dd: JMP 0x1000:89ec 
168f:20df: CMP word ptr [BP + -0x8],0x0 
168f:20e3: JGE 0x1000:89ea 
168f:20e5: MOV AX,word ptr [BP + -0x8] 
168f:20e8: NEG AX 
168f:20ea: CMP AX,word ptr [BP + -0x2] 
168f:20ed: JLE 0x1000:89ea 
168f:20ef: CMP word ptr [BP + -0x4],0x2 
168f:20f3: JBE 0x1000:89ea 
168f:20f5: MOV AX,0x4 
168f:20f8: JMP 0x1000:89ec 
168f:20fa: XOR AX,AX 
168f:20fc: MOV SP,BP 
168f:20fe: POP BP 
168f:20ff: RETF 
