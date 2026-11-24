27c4:6f91: INC CX 
27c4:6f92: INC DX 
27c4:6f93: DEC SP 
27c4:6f94: INC BP 
27c4:6f95: PUSH SP 
27c4:6f96: POP CX 
27c4:6f97: PUSH AX 
27c4:6f98: INC BP 
27c4:6f99: INC SI 
27c4:6f9a: DEC SP 
27c4:6f9b: INC DI 
27c4:6f9c: DEC BX 
27c4:6f9d: INC BP 
27c4:6f9e: POP CX 
27c4:6f9f: ADC AX,word ptr [DI] 
27c4:6fa1: XOR AL,0x1 
27c4:6fa3: AND AL,byte ptr DS:[DI + 0xb00] 
27c4:6fa8: PUSH SP 
27c4:6fa9: INC CX 
27c4:6faa: INC DX 
27c4:6fab: INC BX 
27c4:6fac: DEC DI 
27c4:6fad: DEC SI 
27c4:6fae: PUSH SI 
27c4:6faf: INC BX 
27c4:6fb0: DEC SP 
27c4:6fb1: DEC CX 
27c4:6fb2: INC BX 
27c4:6fb3: SBB AL,byte ptr [DI] 
27c4:6fb5: PUSH CS 
27c4:6fb6: ADD word ptr [0x8522],DI 
27c4:6fba: ADD byte ptr [BP + SI],DL 
27c4:6fbc: INC BP 
27c4:6fbd: DEC SI 
27c4:6fbe: INC SP 
27c4:6fbf: PUSH SP 
27c4:6fc0: INC CX 
27c4:6fc1: INC DX 
27c4:6fc2: DEC SP 
27c4:6fc3: INC BP 
27c4:6fc4: PUSH SP 
27c4:6fc5: POP CX 
27c4:6fc6: PUSH AX 
27c4:6fc7: INC BP 
27c4:6fc8: INC SI 
27c4:6fc9: DEC SP 
27c4:6fca: INC DI 
27c4:6fcb: DEC BX 
27c4:6fcc: INC BP 
27c4:6fcd: POP CX 
27c4:6fce: SBB AX,0xd401 
27c4:6fd1: ADD word ptr [BX + SI],AX 
27c4:6fd3: ADD byte ptr [BP + 0x0],BL 
27c4:6fd7: ADD byte ptr [BP + 0x0],BL 
27c4:6fdb: ADD byte ptr [SI],AL 
27c4:6fdd: PUSH CS 
27c4:6fde: POP DI 
27c4:6fdf: DEC CX 
27c4:6fe0: OUTSB DX,SI 
27c4:6fe1: JZ 0x2000:ec88 
27c4:6fe3: JC 0x2000:ec84 
27c4:6fe5: INC BX 
27c4:6fe6: INSB ES:DI,DX 
27c4:6fe7: POPA 
27c4:6fe8: JBE 0x2000:ec93 
27c4:6fea: JC 0x2000:ec3e 
27c4:6fed: OR SI,DI 
27c4:6fef: ADD word ptr [BX + SI],AX 
27c4:6ff1: OR AL,0x50 
27c4:6ff3: INC CX 
27c4:6ff4: PUSH BX 
27c4:6ff5: PUSH BX 
27c4:6ff6: INC BP 
27c4:6ff7: POP DI 
27c4:6ff8: PUSH CX 
27c4:6ff9: PUSH DI 
27c4:6ffa: INC BP 
27c4:6ffb: PUSH DX 
27c4:6ffc: PUSH SP 
27c4:6ffd: POP CX 
27c4:6ffe: OR AL,0xb 
27c4:7000: AAS 
27c4:7001: ADD AL,byte ptr [BX + SI] 
27c4:7003: POP ES 
27c4:7004: DEC SI 
27c4:7005: DEC DI 
27c4:7006: PUSH DX 
27c4:7007: INC BP 
27c4:7008: PUSH BX 
27c4:7009: INC BP 
27c4:700a: PUSH SP 
27c4:700b: OR AL,0xb 
27c4:700d: INC DX 
27c4:700e: ADD AL,byte ptr [BX + SI] 
27c4:7010: POP ES 
27c4:7011: INC BX 
27c4:7012: DEC SP 
27c4:7013: PUSH DX 
27c4:7014: POP DI 
27c4:7015: DEC BX 
27c4:7016: INC BP 
27c4:7017: POP CX 
27c4:7018: UD2 
27c4:7044: INC SP 
27c4:7045: INC BP 
27c4:7046: INC DX 
27c4:7047: PUSH BP 
27c4:7048: INC DI 
27c4:7049: XOR AL,byte ptr [BX + DI] 
27c4:704b: ADD BL,byte ptr [BX + DI] 
27c4:704d: ADD word ptr [BP + DI + 0x2],SI 
27c4:7050: ADD byte ptr [BX + SI],AL 
27c4:7052: ADC AX,0x0 
27c4:7055: ADD byte ptr [DI],DL 
27c4:7057: ADD byte ptr [BX + SI],AL 
27c4:7059: ADD byte ptr [BX + SI],AL 
27c4:705b: OR BL,byte ptr [BX + 0x46] 
27c4:705e: OUTSW DX,SI 
27c4:705f: OUTSB DX,SI 
27c4:7060: ARPL word ptr [BP + DI + 0x68],DX 
27c4:7063: IMUL SP,word ptr [BP + 0x74],0xb0d 
27c4:7068: ADD word ptr [BP + SI],0x800 
27c4:706c: INC BX 
27c4:706d: DEC SP 
27c4:706e: PUSH DX 
27c4:706f: POP DI 
27c4:7070: DEC BX 
27c4:7071: INC BP 
27c4:7072: POP CX 
27c4:7073: PUSH BX 
27c4:7074: ADD word ptr [BP + SI],AX 
27c4:7076: SBB word ptr [BX + DI],AX 
27c4:7078: MOV byte ptr [BP + SI],AL 
27c4:707a: ADD byte ptr [BX + SI],AL 
27c4:707c: ADC AL,0x0 
27c4:707e: ADD byte ptr [BX + SI],AL 
27c4:7080: ADC AL,0x0 
27c4:7082: ADD byte ptr [BX + SI],AL 
27c4:7084: ADD byte ptr [BP + SI],CL 
27c4:7086: POP DI 
27c4:7087: INC SI 
27c4:7088: OUTSW DX,SI 
27c4:7089: OUTSB DX,SI 
27c4:708a: ARPL word ptr [BP + DI + 0x6c],AX 
27c4:708d: IMUL SP,word ptr [BP + DI + 0x6b],0xb0d 
27c4:7092: XCHG AX,BP 
27c4:7093: ADD AL,byte ptr [BX + SI] 
27c4:7095: OR byte ptr [BP + DI + 0x4c],AL 
27c4:7098: PUSH DX 
27c4:7099: POP DI 
27c4:709a: DEC BX 
27c4:709b: INC BP 
27c4:709c: POP CX 
27c4:709d: PUSH BX 
27c4:709e: ADD word ptr [BP + SI],AX 
27c4:70a0: SBB byte ptr [BX + DI],AL 
27c4:70a2: PUSHF 
27c4:70a3: ADD AL,byte ptr [BX + SI] 
27c4:70a5: ADD byte ptr [BX],DH 
27c4:70a7: ADD byte ptr [BX + SI],AL 
27c4:70a9: ADD byte ptr [BX],DH 
27c4:70ab: ADD byte ptr [BX + SI],AL 
27c4:70ad: ADD byte ptr [BX + SI],AL 
27c4:70af: OR word ptr [BX + 0x46],BX 
27c4:70b2: OUTSW DX,SI 
27c4:70b3: OUTSB DX,SI 
27c4:70b4: ARPL word ptr [BP + SI + 0x6f],CX 
27c4:70b7: JNS 0x2000:ed3d 
27c4:70b9: ADC word ptr [BP + DI],CX 
27c4:70bb: CMPSW ES:DI,SI 
27c4:70bc: ADD AL,byte ptr [BX + SI] 
27c4:70be: OR AL,0x47 
27c4:70c0: INC BP 
27c4:70c1: PUSH DX 
27c4:70c2: INC SP 
27c4:70c3: DEC CX 
27c4:70c4: PUSH DX 
27c4:70c5: INC BP 
27c4:70c6: INC BX 
27c4:70c7: PUSH SP 
27c4:70c8: DEC CX 
27c4:70c9: DEC DI 
27c4:70ca: DEC SI 
27c4:70cb: OR AX,0xc80b 
27c4:70ce: ADD AL,byte ptr [BX + SI] 
27c4:70d0: OR byte ptr [BP + DI + 0x4c],AL 
27c4:70d3: PUSH DX 
27c4:70d4: POP DI 
27c4:70d5: DEC BX 
27c4:70d6: INC BP 
27c4:70d7: POP CX 
27c4:70d8: DEC DX 
27c4:70d9: ADD word ptr [BP + SI],AX 
27c4:70db: PUSH SS 
27c4:70dc: ADD BX,DX 
27c4:70de: ADD AL,byte ptr [BX + SI] 
27c4:70e0: ADD byte ptr [BP + SI],CH 
27c4:70e2: ADD byte ptr [BX + SI],AL 
27c4:70e4: ADD byte ptr [BP + SI],CH 
27c4:70e6: ADD byte ptr [BX + SI],AL 
27c4:70e8: ADD byte ptr [SI],AL 
27c4:70ea: POP ES 
27c4:70eb: POP DI 
27c4:70ec: INC CX 
27c4:70ed: DEC BX 
27c4:70f0: JNS 0x2000:ed42 
27c4:70f3: ADD AL,0x6 
27c4:70f5: ADD CH,AL 
27c4:70f7: ADD byte ptr [BX + DI],CL 
27c4:70f9: PUSH AX 
27c4:70fa: PUSH SP 
27c4:70fb: PUSH DX 
27c4:70fc: INC SP 
27c4:70fd: INC BP 
27c4:70fe: INC SI 
27c4:70ff: DEC BX 
27c4:7100: INC BP 
27c4:7101: POP CX 
27c4:7102: OR word ptr [BP + DI],CX 
27c4:7104: CALL 0x2000:ed49 
27c4:7107: ADD AL,0x4e 
