112a:17d6: PUSH BP 
112a:17d7: MOV BP,SP 
112a:17d9: SUB SP,0x1e 
112a:17dc: MOV word ptr [BP + -0x1e],0x0 
112a:17e1: MOV word ptr [BP + -0x1c],0x0 
112a:17e6: MOV word ptr [BP + -0xe],0x5 
112a:17eb: MOV word ptr [BP + -0xa],0x0 
112a:17f0: MOV byte ptr [BP + -0x3],0x1 
112a:17f4: MOV AX,[0x6fa] 
112a:17f7: MOV word ptr [BP + -0x1c],AX 
112a:17fa: MOV AX,[0x2e0e] 
112a:17fd: MOV BX,0x8 
112a:1800: CWD 
112a:1801: IDIV BX 
112a:1803: MOV word ptr [BP + -0x1a],AX 
112a:1806: MOV AX,[0x2e10] 
112a:1809: CWD 
112a:180a: IDIV BX 
112a:180c: MOV word ptr [BP + -0x18],AX 
112a:180f: MOV AX,0x2 
112a:1812: SUB AX,word ptr [0x2e18] 
112a:1816: MOV word ptr [BP + -0x16],AX 
112a:1819: MOV AX,[0x2e12] 
112a:181c: MOV word ptr [BP + -0x14],AX 
112a:181f: MOV AX,[0x5a0] 
112a:1822: MOV word ptr [BP + -0x12],AX 
112a:1825: MOV AX,[0x564] 
112a:1828: MOV word ptr [BP + -0x10],AX 
112a:182b: MOV AX,word ptr [BP + -0x12] 
112a:182e: MOV word ptr [BP + -0xc],AX 
112a:1831: INC word ptr [0x5dae] 
112a:1835: JMP 0x1000:3093 
112a:1838: MOV AX,0xffff 
112a:183b: PUSH AX 
112a:183c: MOV AX,0xd 
112a:183f: PUSH AX 
112a:1840: PUSH DS 
112a:1841: MOV AX,0x85c 
112a:1844: PUSH AX 
112a:1845: PUSH word ptr [0x5a16] 
112a:1849: PUSH word ptr [0x5a14] 
112a:184d: CALLF 0x1000:f95f 
112a:1852: ADD SP,0xc 
112a:1855: MOV word ptr [BP + -0x6],AX 
112a:1858: CMP AX,0xffff 
112a:185b: JZ 0x1000:2b00 
112a:185d: MOV word ptr [BP + -0x1c],AX 
112a:1860: CMP word ptr [BP + -0x1c],0x1e 
112a:1864: JL 0x1000:2b0a 
112a:1866: SUB word ptr [BP + -0x1c],0x1e 
112a:186a: MOV DX,0x2000 
112a:186d: XOR AX,AX 
112a:186f: PUSH DX 
112a:1870: PUSH AX 
112a:1871: MOV AX,word ptr [BP + -0x1a] 
112a:1874: SHL AX,0x1 
112a:1876: SHL AX,0x1 
112a:1878: SHL AX,0x1 
112a:187a: PUSH AX 
112a:187b: CALLF 0x2000:34f5 
112a:1880: ADD SP,0x6 
112a:1883: INC word ptr [BP + -0xa] 
112a:1886: CMP word ptr [BP + -0xa],0x20 
112a:188a: JNZ 0x1000:2b31 
112a:188c: MOV word ptr [BP + -0xa],0x0 
112a:1891: PUSH word ptr [BP + -0xa] 
112a:1894: PUSH word ptr [BP + -0x10] 
112a:1897: XOR AX,AX 
112a:1899: PUSH AX 
112a:189a: PUSH word ptr [BP + -0x14] 
112a:189d: PUSH word ptr [BP + -0x16] 
112a:18a0: PUSH word ptr [BP + -0x18] 
112a:18a3: PUSH word ptr [BP + -0x1a] 
112a:18a6: PUSH word ptr [BP + -0x1c] 
112a:18a9: PUSH CS 
112a:18aa: CALL 0x1000:27c7 
112a:18ad: ADD SP,0x10 
112a:18b0: CALLF 0x2000:5569 
112a:18b5: CMP word ptr [0x5a0c],0x0 
112a:18ba: JNZ 0x1000:2b6d 
112a:18bc: CMP byte ptr [0x5a06],0x0 
112a:18c1: JNZ 0x1000:2b6d 
112a:18c3: CMP byte ptr [0x5a04],0x0 
112a:18c8: JNZ 0x1000:2b6d 
112a:18ca: JMP 0x1000:2ad8 
112a:18cd: MOV word ptr [BP + -0x8],0x0 
112a:18d2: TEST word ptr [0x5a0c],0x1 
112a:18d8: JZ 0x1000:2b82 
112a:18da: MOV word ptr [BP + -0x8],0x1 
112a:18df: JMP 0x1000:2c7b 
112a:18e2: TEST word ptr [0x5a0c],0x2 
112a:18e8: JNZ 0x1000:2b8d 
112a:18ea: JMP 0x1000:2c7b 
112a:18ed: CMP word ptr [BP + -0x6],-0x1 
112a:18f1: JNZ 0x1000:2b96 
112a:18f3: JMP 0x1000:2c7b 
112a:18f6: MOV AX,[0x5a14] 
112a:18f9: MOV word ptr [BP + -0x2],AX 
112a:18fc: CMP AX,0x7f 
112a:18ff: JGE 0x1000:2ba6 
112a:1901: MOV word ptr [BP + -0x2],0x7f 
112a:1906: CMP word ptr [BP + -0x2],0xbd 
112a:190b: JLE 0x1000:2bb2 
112a:190d: MOV word ptr [BP + -0x2],0xbd 
112a:1912: MOV AX,word ptr [BP + -0x6] 
112a:1915: CMP AX,0x6 
112a:1918: JZ 0x1000:2bf5 
112a:191a: JG 0x1000:2bd7 
112a:191c: CMP AX,0x4 
112a:191f: JBE 0x1000:2bc4 
112a:1921: JMP 0x1000:2c7b 
112a:1924: MOV BX,AX 
112a:1926: SHL BX,0x1 
112a:1928: JMP word ptr CS:[BX + 0x192d] 
112a:1937: SUB AX,0x1e 
112a:193a: CMP AX,0x4 
112a:193d: JBE 0x1000:2be2 
112a:193f: JMP 0x1000:2c7b 
112a:1942: MOV BX,AX 
112a:1944: SHL BX,0x1 
112a:1946: JMP word ptr CS:[BX + 0x194b] 
112a:1955: MOV word ptr [BP + -0x8],0x1c 
112a:195a: JMP 0x1000:2c7b 
112a:195d: MOV byte ptr [BP + -0x3],0x0 
112a:1961: MOV AX,word ptr [BP + -0x2] 
112a:1964: ADD AX,0xff81 
112a:1967: MOV BX,0x4 
112a:196a: CWD 
112a:196b: IDIV BX 
112a:196d: MOV word ptr [BP + -0x1a],AX 
112a:1970: JMP 0x1000:2c7b 
112a:1972: MOV byte ptr [BP + -0x3],0x0 
112a:1976: MOV AX,word ptr [BP + -0x2] 
112a:1979: ADD AX,0xff81 
112a:197c: MOV BX,0x4 
112a:197f: CWD 
112a:1980: IDIV BX 
112a:1982: MOV word ptr [BP + -0x18],AX 
112a:1985: JMP 0x1000:2c7b 
112a:1987: INC byte ptr [0x568] 
112a:198b: CMP byte ptr [0x568],0x2 
112a:1990: JBE 0x1000:2c7b 
112a:1992: MOV byte ptr [0x568],0x0 
112a:1997: JMP 0x1000:2c7b 
112a:1999: MOV byte ptr [BP + -0x3],0x0 
112a:199d: MOV AX,word ptr [BP + -0x2] 
112a:19a0: ADD AX,0xff81 
112a:19a3: MOV BX,0x4 
112a:19a6: CWD 
112a:19a7: IDIV BX 
112a:19a9: MOV word ptr [BP + -0x14],AX 
112a:19ac: JMP 0x1000:2c7b 
112a:19ae: INC word ptr [BP + -0x10] 
112a:19b1: CMP word ptr [BP + -0x10],0x5 
112a:19b5: JNZ 0x1000:2c5c 
112a:19b7: MOV word ptr [BP + -0x10],0x0 
112a:19bc: MOV BX,word ptr [BP + -0x10] 
112a:19bf: CMP byte ptr [BX + 0x6f3],0x0 
112a:19c4: JZ 0x1000:2c4e 
112a:19c6: JMP 0x1000:2c7b 
112a:19c8: MOV word ptr [BP + -0x1a],0x8 
112a:19cd: JMP 0x1000:2c7b 
112a:19cf: MOV word ptr [BP + -0x18],0x8 
112a:19d4: JMP 0x1000:2c7b 
112a:19d6: MOV word ptr [BP + -0x14],0x8 
112a:19db: CMP word ptr [BP + -0x8],0x0 
112a:19df: JNZ 0x1000:2c89 
112a:19e1: MOV AL,[0x5a06] 
112a:19e4: MOV AH,0x0 
112a:19e6: MOV word ptr [BP + -0x8],AX 
112a:19e9: CMP word ptr [BP + -0x8],0x1c 
112a:19ed: JNZ 0x1000:2ca0 
112a:19ef: CMP word ptr [BP + -0x1c],0x5 
112a:19f3: JZ 0x1000:2c9b 
112a:19f5: CMP word ptr [BP + -0x1c],0x6 
112a:19f9: JNZ 0x1000:2ca0 
112a:19fb: MOV word ptr [BP + -0x1e],0x1 
112a:1a00: CMP word ptr [BP + -0x8],0x1 
112a:1a04: JNZ 0x1000:2cab 
112a:1a06: MOV word ptr [BP + -0x1e],0x2 
112a:1a0b: TEST byte ptr [0x5a04],0x2 
112a:1a10: JNZ 0x1000:2cb5 
112a:1a12: JMP 0x1000:2dfd 
112a:1a15: MOV AX,word ptr [BP + -0x1c] 
112a:1a18: CMP AX,word ptr [BP + -0xe] 
112a:1a1b: JL 0x1000:2cc0 
112a:1a1d: JMP 0x1000:2d83 
112a:1a20: MOV AX,word ptr [BP + -0x6] 
112a:1a23: CMP AX,word ptr [BP + -0x1c] 
112a:1a26: JZ 0x1000:2cd6 
112a:1a28: MOV AX,word ptr [BP + -0x1c] 
112a:1a2b: ADD AX,0x1e 
112a:1a2e: CMP AX,word ptr [BP + -0x6] 
112a:1a31: JZ 0x1000:2cd6 
112a:1a33: JMP 0x1000:2d7d 
112a:1a36: MOV AX,word ptr [BP + -0x1c] 
112a:1a39: INC AX 
112a:1a3a: MOV DX,0xa 
112a:1a3d: MUL DX 
112a:1a3f: MOV BX,AX 
112a:1a41: ADD BX,0x85c 
112a:1a45: MOV AX,DS 
112a:1a47: MOV ES,AX 
112a:1a49: MOV AX,word ptr ES:[BX + 0x2] 
112a:1a4d: PUSH AX 
112a:1a4e: MOV AX,word ptr [BP + -0x1c] 
112a:1a51: MOV DX,0xa 
112a:1a54: MUL DX 
112a:1a56: MOV BX,AX 
112a:1a58: ADD BX,0x85c 
112a:1a5c: MOV AX,DS 
112a:1a5e: MOV ES,AX 
112a:1a60: POP AX 
112a:1a61: SUB AX,word ptr ES:[BX + 0x2] 
112a:1a65: ADD word ptr [0x5a16],AX 
112a:1a69: MOV AX,word ptr [BP + -0x1c] 
112a:1a6c: INC AX 
112a:1a6d: MOV DX,0xa 
112a:1a70: MUL DX 
112a:1a72: MOV BX,AX 
112a:1a74: ADD BX,0x85c 
112a:1a78: MOV AX,DS 
112a:1a7a: MOV ES,AX 
112a:1a7c: MOV AX,word ptr ES:[BX + 0x4] 
112a:1a80: CMP AX,word ptr [0x5a14] 
112a:1a84: JGE 0x1000:2d40 
112a:1a86: MOV AX,word ptr [BP + -0x1c] 
112a:1a89: INC AX 
112a:1a8a: MOV DX,0xa 
112a:1a8d: MUL DX 
112a:1a8f: MOV BX,AX 
112a:1a91: ADD BX,0x85c 
112a:1a95: MOV AX,DS 
112a:1a97: MOV ES,AX 
112a:1a99: MOV AX,word ptr ES:[BX + 0x4] 
112a:1a9d: MOV [0x5a14],AX 
112a:1aa0: MOV AX,word ptr [BP + -0x1c] 
112a:1aa3: ADD AX,word ptr [BP + -0xe] 
112a:1aa6: INC AX 
112a:1aa7: INC AX 
112a:1aa8: MOV DX,0xa 
112a:1aab: MUL DX 
112a:1aad: MOV BX,AX 
112a:1aaf: ADD BX,0x85c 
112a:1ab3: MOV AX,DS 
112a:1ab5: MOV ES,AX 
112a:1ab7: MOV AX,word ptr ES:[BX] 
112a:1aba: CMP AX,word ptr [0x5a14] 
112a:1abe: JLE 0x1000:2d7d 
112a:1ac0: MOV AX,word ptr [BP + -0x1c] 
112a:1ac3: ADD AX,word ptr [BP + -0xe] 
112a:1ac6: INC AX 
112a:1ac7: INC AX 
112a:1ac8: MOV DX,0xa 
112a:1acb: MUL DX 
112a:1acd: MOV BX,AX 
112a:1acf: ADD BX,0x85c 
112a:1ad3: MOV AX,DS 
112a:1ad5: MOV ES,AX 
112a:1ad7: MOV AX,word ptr ES:[BX] 
112a:1ada: MOV [0x5a14],AX 
112a:1add: INC word ptr [BP + -0x1c] 
112a:1ae0: JMP 0x1000:2dfd 
112a:1ae3: MOV AX,word ptr [BP + -0x6] 
112a:1ae6: CMP AX,word ptr [BP + -0x1c] 
112a:1ae9: JZ 0x1000:2d96 
112a:1aeb: MOV AX,word ptr [BP + -0x1c] 
112a:1aee: ADD AX,0x1e 
112a:1af1: CMP AX,word ptr [BP + -0x6] 
112a:1af4: JNZ 0x1000:2df8 
112a:1af6: MOV AX,word ptr [BP + -0xe] 
112a:1af9: MOV DX,0xa 
112a:1afc: MUL DX 
112a:1afe: MOV BX,AX 
112a:1b00: ADD BX,0x85c 
112a:1b04: MOV AX,DS 
112a:1b06: MOV ES,AX 
112a:1b08: MOV AX,word ptr ES:[BX + 0x2] 
112a:1b0c: SUB AX,word ptr [0x85e] 
112a:1b10: SUB word ptr [0x5a16],AX 
112a:1b14: MOV AX,[0x5a14] 
112a:1b17: CMP AX,word ptr [0x860] 
112a:1b1b: JLE 0x1000:2dc3 
112a:1b1d: MOV AX,[0x860] 
112a:1b20: MOV [0x5a14],AX 
112a:1b23: MOV AX,word ptr [BP + -0xe] 
112a:1b26: INC AX 
112a:1b27: MOV DX,0xa 
112a:1b2a: MUL DX 
112a:1b2c: MOV BX,AX 
112a:1b2e: ADD BX,0x85c 
112a:1b32: MOV AX,DS 
112a:1b34: MOV ES,AX 
112a:1b36: MOV AX,word ptr ES:[BX] 
112a:1b39: CMP AX,word ptr [0x5a14] 
112a:1b3d: JLE 0x1000:2df8 
112a:1b3f: MOV AX,word ptr [BP + -0xe] 
112a:1b42: INC AX 
112a:1b43: MOV DX,0xa 
112a:1b46: MUL DX 
112a:1b48: MOV BX,AX 
112a:1b4a: ADD BX,0x85c 
112a:1b4e: MOV AX,DS 
112a:1b50: MOV ES,AX 
112a:1b52: MOV AX,word ptr ES:[BX] 
112a:1b55: MOV [0x5a14],AX 
112a:1b58: MOV word ptr [BP + -0x1c],0x0 
112a:1b5d: TEST byte ptr [0x5a04],0x1 
112a:1b62: JNZ 0x1000:2e07 
112a:1b64: JMP 0x1000:2f77 
112a:1b67: CMP word ptr [BP + -0x1c],0x0 
112a:1b6b: JG 0x1000:2e10 
112a:1b6d: JMP 0x1000:2ecf 
112a:1b70: MOV AX,word ptr [BP + -0x6] 
112a:1b73: CMP AX,word ptr [BP + -0x1c] 
112a:1b76: JZ 0x1000:2e26 
112a:1b78: MOV AX,word ptr [BP + -0x1c] 
112a:1b7b: ADD AX,0x1e 
112a:1b7e: CMP AX,word ptr [BP + -0x6] 
112a:1b81: JZ 0x1000:2e26 
112a:1b83: JMP 0x1000:2ec9 
112a:1b86: MOV AX,word ptr [BP + -0x1c] 
112a:1b89: MOV DX,0xa 
112a:1b8c: MUL DX 
112a:1b8e: MOV BX,AX 
112a:1b90: ADD BX,0x85c 
112a:1b94: MOV AX,DS 
112a:1b96: MOV ES,AX 
112a:1b98: MOV AX,word ptr ES:[BX + 0x2] 
112a:1b9c: PUSH AX 
112a:1b9d: MOV AX,word ptr [BP + -0x1c] 
112a:1ba0: DEC AX 
112a:1ba1: MOV DX,0xa 
112a:1ba4: MUL DX 
112a:1ba6: MOV BX,AX 
112a:1ba8: ADD BX,0x85c 
112a:1bac: MOV AX,DS 
112a:1bae: MOV ES,AX 
112a:1bb0: POP AX 
112a:1bb1: SUB AX,word ptr ES:[BX + 0x2] 
112a:1bb5: SUB word ptr [0x5a16],AX 
112a:1bb9: MOV AX,word ptr [BP + -0x1c] 
112a:1bbc: DEC AX 
112a:1bbd: MOV DX,0xa 
112a:1bc0: MUL DX 
112a:1bc2: MOV BX,AX 
112a:1bc4: ADD BX,0x85c 
112a:1bc8: MOV AX,DS 
112a:1bca: MOV ES,AX 
112a:1bcc: MOV AX,word ptr ES:[BX + 0x4] 
112a:1bd0: CMP AX,word ptr [0x5a14] 
112a:1bd4: JGE 0x1000:2e90 
112a:1bd6: MOV AX,word ptr [BP + -0x1c] 
112a:1bd9: DEC AX 
112a:1bda: MOV DX,0xa 
112a:1bdd: MUL DX 
112a:1bdf: MOV BX,AX 
112a:1be1: ADD BX,0x85c 
112a:1be5: MOV AX,DS 
112a:1be7: MOV ES,AX 
112a:1be9: MOV AX,word ptr ES:[BX + 0x4] 
112a:1bed: MOV [0x5a14],AX 
112a:1bf0: MOV AX,word ptr [BP + -0x1c] 
112a:1bf3: ADD AX,word ptr [BP + -0xe] 
112a:1bf6: MOV DX,0xa 
112a:1bf9: MUL DX 
112a:1bfb: MOV BX,AX 
112a:1bfd: ADD BX,0x85c 
112a:1c01: MOV AX,DS 
112a:1c03: MOV ES,AX 
112a:1c05: MOV AX,word ptr ES:[BX] 
112a:1c08: CMP AX,word ptr [0x5a14] 
112a:1c0c: JLE 0x1000:2ec9 
112a:1c0e: MOV AX,word ptr [BP + -0x1c] 
112a:1c11: ADD AX,word ptr [BP + -0xe] 
112a:1c14: MOV DX,0xa 
112a:1c17: MUL DX 
112a:1c19: MOV BX,AX 
112a:1c1b: ADD BX,0x85c 
112a:1c1f: MOV AX,DS 
112a:1c21: MOV ES,AX 
112a:1c23: MOV AX,word ptr ES:[BX] 
112a:1c26: MOV [0x5a14],AX 
112a:1c29: DEC word ptr [BP + -0x1c] 
112a:1c2c: JMP 0x1000:2f77 
112a:1c2f: MOV AX,word ptr [BP + -0x6] 
112a:1c32: CMP AX,word ptr [BP + -0x1c] 
112a:1c35: JZ 0x1000:2ee5 
112a:1c37: MOV AX,word ptr [BP + -0x1c] 
112a:1c3a: ADD AX,0x1e 
112a:1c3d: CMP AX,word ptr [BP + -0x6] 
112a:1c40: JZ 0x1000:2ee5 
112a:1c42: JMP 0x1000:2f71 
112a:1c45: MOV AX,word ptr [BP + -0xe] 
112a:1c48: MOV DX,0xa 
112a:1c4b: MUL DX 
112a:1c4d: MOV BX,AX 
112a:1c4f: ADD BX,0x85c 
112a:1c53: MOV AX,DS 
112a:1c55: MOV ES,AX 
112a:1c57: MOV AX,word ptr ES:[BX + 0x2] 
112a:1c5b: SUB AX,word ptr [0x85e] 
112a:1c5f: ADD word ptr [0x5a16],AX 
112a:1c63: MOV AX,word ptr [BP + -0xe] 
112a:1c66: MOV DX,0xa 
112a:1c69: MUL DX 
112a:1c6b: MOV BX,AX 
112a:1c6d: ADD BX,0x85c 
112a:1c71: MOV AX,DS 
112a:1c73: MOV ES,AX 
112a:1c75: MOV AX,word ptr ES:[BX + 0x4] 
112a:1c79: CMP AX,word ptr [0x5a14] 
112a:1c7d: JGE 0x1000:2f38 
112a:1c7f: MOV AX,word ptr [BP + -0xe] 
112a:1c82: MOV DX,0xa 
112a:1c85: MUL DX 
112a:1c87: MOV BX,AX 
112a:1c89: ADD BX,0x85c 
112a:1c8d: MOV AX,DS 
112a:1c8f: MOV ES,AX 
112a:1c91: MOV AX,word ptr ES:[BX + 0x4] 
112a:1c95: MOV [0x5a14],AX 
112a:1c98: MOV AX,word ptr [BP + -0xe] 
112a:1c9b: ADD AX,AX 
112a:1c9d: INC AX 
112a:1c9e: MOV DX,0xa 
112a:1ca1: MUL DX 
112a:1ca3: MOV BX,AX 
112a:1ca5: ADD BX,0x85c 
112a:1ca9: MOV AX,DS 
112a:1cab: MOV ES,AX 
112a:1cad: MOV AX,word ptr ES:[BX] 
112a:1cb0: CMP AX,word ptr [0x5a14] 
112a:1cb4: JLE 0x1000:2f71 
112a:1cb6: MOV AX,word ptr [BP + -0xe] 
112a:1cb9: ADD AX,AX 
112a:1cbb: INC AX 
112a:1cbc: MOV DX,0xa 
112a:1cbf: MUL DX 
112a:1cc1: MOV BX,AX 
112a:1cc3: ADD BX,0x85c 
112a:1cc7: MOV AX,DS 
112a:1cc9: MOV ES,AX 
112a:1ccb: MOV AX,word ptr ES:[BX] 
112a:1cce: MOV [0x5a14],AX 
112a:1cd1: MOV AX,word ptr [BP + -0xe] 
112a:1cd4: MOV word ptr [BP + -0x1c],AX 
112a:1cd7: TEST byte ptr [0x5a04],0x8 
112a:1cdc: JZ 0x1000:2f91 
112a:1cde: CMP word ptr [BP + -0x1c],0x0 
112a:1ce2: JNZ 0x1000:2f91 
112a:1ce4: CMP word ptr [BP + -0x1a],0xf 
112a:1ce8: JGE 0x1000:2f91 
112a:1cea: MOV byte ptr [BP + -0x3],0x0 
112a:1cee: INC word ptr [BP + -0x1a] 
112a:1cf1: TEST byte ptr [0x5a04],0x4 
112a:1cf6: JZ 0x1000:2fab 
112a:1cf8: CMP word ptr [BP + -0x1c],0x0 
112a:1cfc: JNZ 0x1000:2fab 
112a:1cfe: CMP word ptr [BP + -0x1a],0x0 
112a:1d02: JLE 0x1000:2fab 
112a:1d04: MOV byte ptr [BP + -0x3],0x0 
112a:1d08: DEC word ptr [BP + -0x1a] 
112a:1d0b: TEST byte ptr [0x5a04],0x8 
112a:1d10: JZ 0x1000:2fc5 
112a:1d12: CMP word ptr [BP + -0x1c],0x1 
112a:1d16: JNZ 0x1000:2fc5 
112a:1d18: CMP word ptr [BP + -0x18],0xf 
112a:1d1c: JGE 0x1000:2fc5 
112a:1d1e: MOV byte ptr [BP + -0x3],0x0 
112a:1d22: INC word ptr [BP + -0x18] 
112a:1d25: TEST byte ptr [0x5a04],0x4 
112a:1d2a: JZ 0x1000:2fdf 
112a:1d2c: CMP word ptr [BP + -0x1c],0x1 
112a:1d30: JNZ 0x1000:2fdf 
112a:1d32: CMP word ptr [BP + -0x18],0x0 
112a:1d36: JLE 0x1000:2fdf 
112a:1d38: MOV byte ptr [BP + -0x3],0x0 
112a:1d3c: DEC word ptr [BP + -0x18] 
112a:1d3f: CMP word ptr [BP + -0x1c],0x2 
112a:1d43: JNZ 0x1000:3003 
112a:1d45: TEST byte ptr [0x5a04],0x8 
112a:1d4a: JNZ 0x1000:2ff3 
112a:1d4c: TEST byte ptr [0x5a04],0x4 
112a:1d51: JZ 0x1000:3003 
112a:1d53: INC byte ptr [0x568] 
112a:1d57: CMP byte ptr [0x568],0x2 
112a:1d5c: JBE 0x1000:3003 
112a:1d5e: MOV byte ptr [0x568],0x0 
112a:1d63: TEST byte ptr [0x5a04],0x8 
112a:1d68: JZ 0x1000:301d 
112a:1d6a: CMP word ptr [BP + -0x1c],0x3 
112a:1d6e: JNZ 0x1000:301d 
112a:1d70: CMP word ptr [BP + -0x14],0xf 
112a:1d74: JGE 0x1000:301d 
112a:1d76: MOV byte ptr [BP + -0x3],0x0 
112a:1d7a: INC word ptr [BP + -0x14] 
112a:1d7d: TEST byte ptr [0x5a04],0x4 
112a:1d82: JZ 0x1000:3037 
112a:1d84: CMP word ptr [BP + -0x1c],0x3 
112a:1d88: JNZ 0x1000:3037 
112a:1d8a: CMP word ptr [BP + -0x14],0x0 
112a:1d8e: JLE 0x1000:3037 
112a:1d90: MOV byte ptr [BP + -0x3],0x0 
112a:1d94: DEC word ptr [BP + -0x14] 
112a:1d97: TEST byte ptr [0x5a04],0x8 
112a:1d9c: JZ 0x1000:3062 
112a:1d9e: CMP word ptr [BP + -0x1c],0x4 
112a:1da2: JNZ 0x1000:3062 
112a:1da4: CMP word ptr [BP + -0x10],0x4 
112a:1da8: JGE 0x1000:3062 
112a:1daa: INC word ptr [BP + -0x10] 
112a:1dad: CMP word ptr [BP + -0x10],0x5 
112a:1db1: JNZ 0x1000:3058 
112a:1db3: MOV word ptr [BP + -0x10],0x0 
112a:1db8: MOV BX,word ptr [BP + -0x10] 
112a:1dbb: CMP byte ptr [BX + 0x6f3],0x0 
112a:1dc0: JZ 0x1000:304a 
112a:1dc2: TEST byte ptr [0x5a04],0x4 
112a:1dc7: JZ 0x1000:308d 
112a:1dc9: CMP word ptr [BP + -0x1c],0x4 
112a:1dcd: JNZ 0x1000:308d 
112a:1dcf: CMP word ptr [BP + -0x10],0x0 
112a:1dd3: JLE 0x1000:308d 
112a:1dd5: CMP word ptr [BP + -0x10],0x0 
112a:1dd9: JNZ 0x1000:3080 
112a:1ddb: MOV word ptr [BP + -0x10],0x5 
112a:1de0: DEC word ptr [BP + -0x10] 
112a:1de3: MOV BX,word ptr [BP + -0x10] 
112a:1de6: CMP byte ptr [BX + 0x6f3],0x0 
112a:1deb: JZ 0x1000:3075 
112a:1ded: CMP byte ptr [BP + -0x3],0x1 
112a:1df1: JNZ 0x1000:3099 
112a:1df3: PUSH CS 
112a:1df4: CALL 0x1000:12a6 
112a:1df7: JMP 0x1000:309d 
112a:1df9: MOV byte ptr [BP + -0x3],0x1 
112a:1dfd: CMP word ptr [BP + -0x1e],0x0 
112a:1e01: JNZ 0x1000:30a6 
112a:1e03: JMP 0x1000:2ad8 
112a:1e06: PUSH CS 
112a:1e07: CALL 0x1000:12a6 
112a:1e0a: MOV AX,0x2 
112a:1e0d: SUB AX,word ptr [BP + -0x1e] 
112a:1e10: MOV word ptr [BP + -0x1e],AX 
112a:1e13: MOV AX,word ptr [BP + -0x1c] 
112a:1e16: MOV [0x6fa],AX 
112a:1e19: CMP word ptr [BP + -0x1e],0x0 
112a:1e1d: JNZ 0x1000:30cb 
112a:1e1f: MOV AX,0x9 
112a:1e22: PUSH AX 
112a:1e23: PUSH CS 
112a:1e24: CALL 0x1000:1809 
112a:1e27: INC SP 
112a:1e28: INC SP 
112a:1e29: JMP 0x1000:3133 
112a:1e2b: MOV AX,word ptr [BP + -0x1a] 
112a:1e2e: SHL AX,0x1 
112a:1e30: SHL AX,0x1 
112a:1e32: SHL AX,0x1 
112a:1e34: MOV [0x2e0e],AX 
112a:1e37: MOV AX,word ptr [BP + -0x18] 
112a:1e3a: SHL AX,0x1 
112a:1e3c: SHL AX,0x1 
112a:1e3e: SHL AX,0x1 
112a:1e40: MOV [0x2e10],AX 
112a:1e43: MOV AX,0x2 
112a:1e46: SUB AX,word ptr [BP + -0x16] 
112a:1e49: MOV [0x2e18],AX 
112a:1e4c: MOV AX,word ptr [BP + -0x14] 
112a:1e4f: MOV [0x2e12],AX 
112a:1e52: MOV AX,word ptr [BP + -0x12] 
112a:1e55: MOV [0x5a0],AX 
112a:1e58: MOV AX,word ptr [BP + -0x10] 
112a:1e5b: MOV [0x564],AX 
112a:1e5e: PUSH CS 
112a:1e5f: CALL 0x1000:15c9 
112a:1e62: MOV DX,0x2000 
112a:1e65: XOR AX,AX 
112a:1e67: PUSH DX 
112a:1e68: PUSH AX 
112a:1e69: PUSH word ptr [0x2e0e] 
112a:1e6d: CALLF 0x2000:34f5 
112a:1e72: ADD SP,0x6 
112a:1e75: MOV AX,word ptr [BP + -0x12] 
112a:1e78: CMP AX,word ptr [BP + -0xc] 
112a:1e7b: JZ 0x1000:312e 
112a:1e7d: MOV AX,0x9 
112a:1e80: PUSH AX 
112a:1e81: PUSH CS 
112a:1e82: CALL 0x1000:1809 
112a:1e85: INC SP 
112a:1e86: INC SP 
112a:1e87: MOV word ptr [BP + -0x1e],0x0 
112a:1e8c: JMP 0x1000:3133 
112a:1e8e: CALLF 0x1000:c887 
112a:1e93: DEC word ptr [0x5dae] 
112a:1e97: MOV AX,word ptr [BP + -0x1e] 
112a:1e9a: MOV SP,BP 
112a:1e9c: POP BP 
112a:1e9d: RETF 
