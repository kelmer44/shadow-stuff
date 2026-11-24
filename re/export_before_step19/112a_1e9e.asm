112a:1e9e: PUSH BP 
112a:1e9f: MOV BP,SP 
112a:1ea1: SUB SP,0x8 
112a:1ea4: MOV word ptr [BP + -0x8],0x0 
112a:1ea9: MOV word ptr [BP + -0x6],0x0 
112a:1eae: PUSH CS 
112a:1eaf: CALL 0x1000:12bc 
112a:1eb2: MOV AX,[0x6fc] 
112a:1eb5: MOV word ptr [BP + -0x8],AX 
112a:1eb8: INC word ptr [0x5dae] 
112a:1ebc: MOV DX,0x40 
112a:1ebf: XOR AX,AX 
112a:1ec1: PUSH DX 
112a:1ec2: PUSH AX 
112a:1ec3: CALLF 0x1000:07c1 
112a:1ec8: ADD SP,0x4 
112a:1ecb: CMP word ptr [0x5dae],0x1 
112a:1ed0: JNZ 0x1000:318a 
112a:1ed2: PUSH word ptr [0x5e84] 
112a:1ed6: PUSH word ptr [0x5e82] 
112a:1eda: PUSH word ptr [0x59f6] 
112a:1ede: PUSH word ptr [0x59f4] 
112a:1ee2: CALLF 0x2000:4cbe 
112a:1ee7: ADD SP,0x8 
112a:1eea: XOR AX,AX 
112a:1eec: PUSH AX 
112a:1eed: PUSH AX 
112a:1eee: CALLF 0x1000:07c1 
112a:1ef3: ADD SP,0x4 
112a:1ef6: JMP 0x1000:33e4 
112a:1ef9: MOV AX,0xffff 
112a:1efc: PUSH AX 
112a:1efd: MOV AX,0x4 
112a:1f00: PUSH AX 
112a:1f01: PUSH DS 
112a:1f02: MOV AX,0x744 
112a:1f05: PUSH AX 
112a:1f06: PUSH word ptr [0x5a16] 
112a:1f0a: PUSH word ptr [0x5a14] 
112a:1f0e: CALLF 0x1000:f95f 
112a:1f13: ADD SP,0xc 
112a:1f16: MOV word ptr [BP + -0x2],AX 
112a:1f19: CMP AX,0xffff 
112a:1f1c: JZ 0x1000:31c1 
112a:1f1e: MOV word ptr [BP + -0x8],AX 
112a:1f21: PUSH word ptr [BP + -0x8] 
112a:1f24: PUSH CS 
112a:1f25: CALL 0x1000:1715 
112a:1f28: INC SP 
112a:1f29: INC SP 
112a:1f2a: CALLF 0x2000:5569 
112a:1f2f: CMP word ptr [0x5a0c],0x0 
112a:1f34: JNZ 0x1000:31e4 
112a:1f36: CMP byte ptr [0x5a06],0x0 
112a:1f3b: JNZ 0x1000:31e4 
112a:1f3d: CMP byte ptr [0x5a04],0x0 
112a:1f42: JZ 0x1000:3199 
112a:1f44: MOV word ptr [BP + -0x4],0x0 
112a:1f49: TEST word ptr [0x5a0c],0x1 
112a:1f4f: JZ 0x1000:31f8 
112a:1f51: MOV word ptr [BP + -0x4],0x1 
112a:1f56: JMP 0x1000:3239 
112a:1f58: TEST word ptr [0x5a0c],0x2 
112a:1f5e: JZ 0x1000:3239 
112a:1f60: CMP word ptr [BP + -0x2],-0x1 
112a:1f64: JZ 0x1000:3239 
112a:1f66: MOV AX,word ptr [BP + -0x2] 
112a:1f69: CMP AX,0x3 
112a:1f6c: JA 0x1000:3239 
112a:1f6e: MOV BX,AX 
112a:1f70: SHL BX,0x1 
112a:1f72: JMP word ptr CS:[BX + 0x1f77] 
112a:1f7f: MOV word ptr [BP + -0x4],0x1f 
112a:1f84: JMP 0x1000:3239 
112a:1f86: MOV word ptr [BP + -0x4],0x26 
112a:1f8b: JMP 0x1000:3239 
112a:1f8d: MOV word ptr [BP + -0x4],0x14 
112a:1f92: JMP 0x1000:3239 
112a:1f94: MOV word ptr [BP + -0x4],0x2d 
112a:1f99: TEST byte ptr [0x5a04],0x2 
112a:1f9e: JZ 0x1000:32b1 
112a:1fa0: CMP word ptr [BP + -0x8],0x3 
112a:1fa4: JGE 0x1000:3286 
112a:1fa6: MOV AX,word ptr [BP + -0x2] 
112a:1fa9: CMP AX,word ptr [BP + -0x8] 
112a:1fac: JNZ 0x1000:3281 
112a:1fae: MOV AX,word ptr [BP + -0x8] 
112a:1fb1: INC AX 
112a:1fb2: MOV DX,0xa 
112a:1fb5: MUL DX 
112a:1fb7: MOV BX,AX 
112a:1fb9: ADD BX,0x744 
112a:1fbd: MOV AX,DS 
112a:1fbf: MOV ES,AX 
112a:1fc1: MOV AX,word ptr ES:[BX + 0x2] 
112a:1fc5: PUSH AX 
112a:1fc6: MOV AX,word ptr [BP + -0x8] 
112a:1fc9: MOV DX,0xa 
112a:1fcc: MUL DX 
112a:1fce: MOV BX,AX 
112a:1fd0: ADD BX,0x744 
112a:1fd4: MOV AX,DS 
112a:1fd6: MOV ES,AX 
112a:1fd8: POP AX 
112a:1fd9: SUB AX,word ptr ES:[BX + 0x2] 
112a:1fdd: ADD word ptr [0x5a16],AX 
112a:1fe1: INC word ptr [BP + -0x8] 
112a:1fe4: JMP 0x1000:32b1 
112a:1fe6: MOV AX,word ptr [BP + -0x2] 
112a:1fe9: CMP AX,word ptr [BP + -0x8] 
112a:1fec: JNZ 0x1000:32ac 
112a:1fee: MOV AX,word ptr [BP + -0x8] 
112a:1ff1: MOV DX,0xa 
112a:1ff4: MUL DX 
112a:1ff6: MOV BX,AX 
112a:1ff8: ADD BX,0x744 
112a:1ffc: MOV AX,DS 
112a:1ffe: MOV ES,AX 
112a:2000: MOV AX,word ptr ES:[BX + 0x2] 
112a:2004: SUB AX,word ptr [0x746] 
112a:2008: SUB word ptr [0x5a16],AX 
112a:200c: MOV word ptr [BP + -0x8],0x0 
112a:2011: TEST byte ptr [0x5a04],0x1 
112a:2016: JZ 0x1000:3316 
112a:2018: CMP word ptr [BP + -0x8],0x0 
112a:201c: JLE 0x1000:32fe 
112a:201e: MOV AX,word ptr [BP + -0x2] 
112a:2021: CMP AX,word ptr [BP + -0x8] 
112a:2024: JNZ 0x1000:32f9 
112a:2026: MOV AX,word ptr [BP + -0x8] 
112a:2029: MOV DX,0xa 
112a:202c: MUL DX 
112a:202e: MOV BX,AX 
112a:2030: ADD BX,0x744 
112a:2034: MOV AX,DS 
112a:2036: MOV ES,AX 
112a:2038: MOV AX,word ptr ES:[BX + 0x2] 
112a:203c: PUSH AX 
112a:203d: MOV AX,word ptr [BP + -0x8] 
112a:2040: DEC AX 
112a:2041: MOV DX,0xa 
112a:2044: MUL DX 
112a:2046: MOV BX,AX 
112a:2048: ADD BX,0x744 
112a:204c: MOV AX,DS 
112a:204e: MOV ES,AX 
112a:2050: POP AX 
112a:2051: SUB AX,word ptr ES:[BX + 0x2] 
112a:2055: SUB word ptr [0x5a16],AX 
112a:2059: DEC word ptr [BP + -0x8] 
112a:205c: JMP 0x1000:3316 
112a:205e: MOV AX,word ptr [BP + -0x2] 
112a:2061: CMP AX,word ptr [BP + -0x8] 
112a:2064: JNZ 0x1000:3311 
112a:2066: MOV AX,[0x764] 
112a:2069: SUB AX,word ptr [0x746] 
112a:206d: ADD word ptr [0x5a16],AX 
112a:2071: MOV word ptr [BP + -0x8],0x3 
112a:2076: CMP word ptr [BP + -0x4],0x0 
112a:207a: JNZ 0x1000:3324 
112a:207c: MOV AL,[0x5a06] 
112a:207f: MOV AH,0x0 
112a:2081: MOV word ptr [BP + -0x4],AX 
112a:2084: MOV AX,word ptr [BP + -0x4] 
112a:2087: CMP AX,0x1f 
112a:208a: JZ 0x1000:334d 
112a:208c: JG 0x1000:3340 
112a:208e: CMP AX,0x1 
112a:2091: JZ 0x1000:33a1 
112a:2093: CMP AX,0x14 
112a:2096: JZ 0x1000:3377 
112a:2098: CMP AX,0x1c 
112a:209b: JZ 0x1000:33a8 
112a:209d: JMP 0x1000:33e4 
112a:20a0: CMP AX,0x26 
112a:20a3: JZ 0x1000:3362 
112a:20a5: CMP AX,0x2d 
112a:20a8: JZ 0x1000:338c 
112a:20aa: JMP 0x1000:33e4 
112a:20ad: MOV word ptr [BP + -0x8],0x0 
112a:20b2: PUSH word ptr [BP + -0x8] 
112a:20b5: PUSH CS 
112a:20b6: CALL 0x1000:1715 
112a:20b9: INC SP 
112a:20ba: INC SP 
112a:20bb: CALLF 0x2000:5569 
112a:20c0: JMP 0x1000:33c1 
112a:20c2: MOV word ptr [BP + -0x8],0x1 
112a:20c7: PUSH word ptr [BP + -0x8] 
112a:20ca: PUSH CS 
112a:20cb: CALL 0x1000:1715 
112a:20ce: INC SP 
112a:20cf: INC SP 
112a:20d0: CALLF 0x2000:5569 
112a:20d5: JMP 0x1000:33ca 
112a:20d7: MOV word ptr [BP + -0x8],0x2 
112a:20dc: PUSH word ptr [BP + -0x8] 
112a:20df: PUSH CS 
112a:20e0: CALL 0x1000:1715 
112a:20e3: INC SP 
112a:20e4: INC SP 
112a:20e5: CALLF 0x2000:5569 
112a:20ea: JMP 0x1000:33d3 
112a:20ec: MOV word ptr [BP + -0x8],0x3 
112a:20f1: PUSH word ptr [BP + -0x8] 
112a:20f4: PUSH CS 
112a:20f5: CALL 0x1000:1715 
112a:20f8: INC SP 
112a:20f9: INC SP 
112a:20fa: CALLF 0x2000:5569 
112a:20ff: JMP 0x1000:33dc 
112a:2101: MOV word ptr [BP + -0x6],0x2 
112a:2106: JMP 0x1000:33e4 
112a:2108: MOV AX,word ptr [BP + -0x8] 
112a:210b: CMP AX,0x3 
112a:210e: JA 0x1000:33e4 
112a:2110: MOV BX,AX 
112a:2112: SHL BX,0x1 
112a:2114: JMP word ptr CS:[BX + 0x2119] 
112a:2121: PUSH CS 
112a:2122: CALL 0x1000:1f4c 
112a:2125: MOV word ptr [BP + -0x6],AX 
112a:2128: JMP 0x1000:33e4 
112a:212a: PUSH CS 
112a:212b: CALL 0x1000:233f 
112a:212e: MOV word ptr [BP + -0x6],AX 
112a:2131: JMP 0x1000:33e4 
112a:2133: PUSH CS 
112a:2134: CALL 0x1000:2a76 
112a:2137: MOV word ptr [BP + -0x6],AX 
112a:213a: JMP 0x1000:33e4 
112a:213c: CALLF 0x1000:dd34 
112a:2141: MOV word ptr [BP + -0x6],AX 
112a:2144: PUSH CS 
112a:2145: CALL 0x1000:12a6 
112a:2148: CMP word ptr [BP + -0x6],0x0 
112a:214c: JNZ 0x1000:33f1 
112a:214e: JMP 0x1000:3199 
112a:2151: PUSH CS 
112a:2152: CALL 0x1000:12a6 
112a:2155: MOV AX,word ptr [BP + -0x8] 
112a:2158: MOV [0x6fc],AX 
112a:215b: MOV AX,0x2 
112a:215e: SUB AX,word ptr [BP + -0x6] 
112a:2161: MOV word ptr [BP + -0x6],AX 
112a:2164: OR AX,AX 
112a:2166: JNZ 0x1000:3414 
112a:2168: MOV AX,0x6 
112a:216b: PUSH AX 
112a:216c: PUSH CS 
112a:216d: CALL 0x1000:1809 
112a:2170: INC SP 
112a:2171: INC SP 
112a:2172: JMP 0x1000:3419 
112a:2174: CALLF 0x1000:c887 
112a:2179: DEC word ptr [0x5dae] 
112a:217d: MOV AX,word ptr [BP + -0x6] 
112a:2180: MOV SP,BP 
112a:2182: POP BP 
112a:2183: RETF 
