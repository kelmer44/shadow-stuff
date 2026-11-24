1b34:0563: PUSH BP 
1b34:0564: MOV BP,SP 
1b34:0566: SUB SP,0x8 
1b34:0569: MOV AX,word ptr [BP + 0xa] 
1b34:056c: SUB AX,word ptr [BP + 0x6] 
1b34:056f: ADD AX,0x8 
1b34:0572: MOV BX,0x8 
1b34:0575: CWD 
1b34:0576: IDIV BX 
1b34:0578: SHL AX,0x1 
1b34:057a: SHL AX,0x1 
1b34:057c: SHL AX,0x1 
1b34:057e: MOV DX,word ptr [BP + 0xa] 
1b34:0581: SUB DX,word ptr [BP + 0x6] 
1b34:0584: SUB AX,DX 
1b34:0586: MOV word ptr [BP + -0x8],AX 
1b34:0589: MOV AX,word ptr [BP + 0xc] 
1b34:058c: SUB AX,word ptr [BP + 0x8] 
1b34:058f: ADD AX,BX 
1b34:0591: CWD 
1b34:0592: IDIV BX 
1b34:0594: SHL AX,0x1 
1b34:0596: SHL AX,0x1 
1b34:0598: SHL AX,0x1 
1b34:059a: MOV DX,word ptr [BP + 0xc] 
1b34:059d: SUB DX,word ptr [BP + 0x8] 
1b34:05a0: SUB AX,DX 
1b34:05a2: MOV word ptr [BP + -0x6],AX 
1b34:05a5: MOV AX,word ptr [BP + -0x8] 
1b34:05a8: ADD word ptr [BP + 0xa],AX 
1b34:05ab: MOV AX,word ptr [BP + -0x6] 
1b34:05ae: ADD word ptr [BP + 0xc],AX 
1b34:05b1: CMP word ptr [BP + 0x6],0x0 
1b34:05b5: JGE 0x1000:b902 
1b34:05b7: MOV AX,word ptr [BP + 0x6] 
1b34:05ba: SUB word ptr [BP + 0xa],AX 
1b34:05bd: MOV word ptr [BP + 0x6],0x0 
1b34:05c2: CMP word ptr [BP + 0xa],0x13f 
1b34:05c7: JLE 0x1000:b917 
1b34:05c9: MOV AX,word ptr [BP + 0xa] 
1b34:05cc: ADD AX,0xfec1 
1b34:05cf: SUB word ptr [BP + 0x6],AX 
1b34:05d2: MOV word ptr [BP + 0xa],0x13f 
1b34:05d7: CMP word ptr [BP + 0x8],0x0 
1b34:05db: JGE 0x1000:b934 
1b34:05dd: MOV AX,word ptr [BP + 0xc] 
1b34:05e0: SUB AX,word ptr [BP + 0x8] 
1b34:05e3: MOV word ptr [BP + -0x6],AX 
1b34:05e6: MOV word ptr [BP + 0x8],0x0 
1b34:05eb: MOV AX,word ptr [BP + 0x8] 
1b34:05ee: ADD AX,word ptr [BP + -0x6] 
1b34:05f1: MOV word ptr [BP + 0xc],AX 
1b34:05f4: CMP word ptr [BP + 0xc],0xc7 
1b34:05f9: JLE 0x1000:b952 
1b34:05fb: MOV AX,word ptr [BP + 0xc] 
1b34:05fe: SUB AX,word ptr [BP + 0x8] 
1b34:0601: MOV word ptr [BP + -0x6],AX 
1b34:0604: MOV word ptr [BP + 0xc],0xc7 
1b34:0609: MOV AX,word ptr [BP + 0xc] 
1b34:060c: SUB AX,word ptr [BP + -0x6] 
1b34:060f: MOV word ptr [BP + 0x8],AX 
1b34:0612: MOV AX,word ptr [BP + 0x8] 
1b34:0615: ADD AX,0x8 
1b34:0618: MOV word ptr [BP + -0x2],AX 
1b34:061b: JMP 0x1000:b995 
1b34:061d: MOV AX,word ptr [BP + 0x6] 
1b34:0620: ADD AX,0x8 
1b34:0623: MOV word ptr [BP + -0x4],AX 
1b34:0626: JMP 0x1000:b986 
1b34:0628: PUSH word ptr [0x5e98] 
1b34:062c: PUSH word ptr [0x5e96] 
1b34:0630: PUSH word ptr [BP + -0x2] 
1b34:0633: PUSH word ptr [BP + -0x4] 
1b34:0636: MOV AX,0x8 
1b34:0639: PUSH AX 
1b34:063a: CALLF 0x2000:0c43 
1b34:063f: ADD SP,0xa 
1b34:0642: ADD word ptr [BP + -0x4],0x8 
1b34:0646: MOV AX,word ptr [BP + 0xa] 
1b34:0649: ADD AX,0xfff8 
1b34:064c: CMP AX,word ptr [BP + -0x4] 
1b34:064f: JG 0x1000:b968 
1b34:0651: ADD word ptr [BP + -0x2],0x8 
1b34:0655: MOV AX,word ptr [BP + 0xc] 
1b34:0658: ADD AX,0xfff8 
1b34:065b: CMP AX,word ptr [BP + -0x2] 
1b34:065e: JGE 0x1000:b95d 
1b34:0660: MOV AX,word ptr [BP + 0x6] 
1b34:0663: ADD AX,0x8 
1b34:0666: MOV word ptr [BP + -0x4],AX 
1b34:0669: JMP 0x1000:b9e7 
1b34:066b: PUSH word ptr [0x5e98] 
1b34:066f: PUSH word ptr [0x5e96] 
1b34:0673: MOV AX,word ptr [BP + 0x8] 
1b34:0676: ADD AX,0x8 
1b34:0679: PUSH AX 
1b34:067a: PUSH word ptr [BP + -0x4] 
1b34:067d: MOV AX,0x3 
1b34:0680: PUSH AX 
1b34:0681: CALLF 0x2000:0c43 
1b34:0686: ADD SP,0xa 
1b34:0689: PUSH word ptr [0x5e98] 
1b34:068d: PUSH word ptr [0x5e96] 
1b34:0691: PUSH word ptr [BP + 0xc] 
1b34:0694: PUSH word ptr [BP + -0x4] 
1b34:0697: MOV AX,0x4 
1b34:069a: PUSH AX 
1b34:069b: CALLF 0x2000:0c43 
1b34:06a0: ADD SP,0xa 
1b34:06a3: ADD word ptr [BP + -0x4],0x8 
1b34:06a7: MOV AX,word ptr [BP + 0xa] 
1b34:06aa: ADD AX,0xfff8 
1b34:06ad: CMP AX,word ptr [BP + -0x4] 
1b34:06b0: JG 0x1000:b9ab 
1b34:06b2: MOV AX,word ptr [BP + 0x8] 
1b34:06b5: ADD AX,0x10 
1b34:06b8: MOV word ptr [BP + -0x2],AX 
1b34:06bb: JMP 0x1000:ba39 
1b34:06bd: PUSH word ptr [0x5e98] 
1b34:06c1: PUSH word ptr [0x5e96] 
1b34:06c5: PUSH word ptr [BP + -0x2] 
1b34:06c8: PUSH word ptr [BP + 0x6] 
1b34:06cb: MOV AX,0x1 
1b34:06ce: PUSH AX 
1b34:06cf: CALLF 0x2000:0c43 
1b34:06d4: ADD SP,0xa 
1b34:06d7: PUSH word ptr [0x5e98] 
1b34:06db: PUSH word ptr [0x5e96] 
1b34:06df: PUSH word ptr [BP + -0x2] 
1b34:06e2: MOV AX,word ptr [BP + 0xa] 
1b34:06e5: ADD AX,0xfff0 
1b34:06e8: PUSH AX 
1b34:06e9: MOV AX,0x6 
1b34:06ec: PUSH AX 
1b34:06ed: CALLF 0x2000:0c43 
1b34:06f2: ADD SP,0xa 
1b34:06f5: ADD word ptr [BP + -0x2],0x8 
1b34:06f9: MOV AX,word ptr [BP + -0x2] 
1b34:06fc: CMP AX,word ptr [BP + 0xc] 
1b34:06ff: JL 0x1000:b9fd 
1b34:0701: PUSH word ptr [0x5e98] 
1b34:0705: PUSH word ptr [0x5e96] 
1b34:0709: MOV AX,word ptr [BP + 0x8] 
1b34:070c: ADD AX,0x8 
1b34:070f: PUSH AX 
1b34:0710: PUSH word ptr [BP + 0x6] 
1b34:0713: XOR AX,AX 
1b34:0715: PUSH AX 
1b34:0716: CALLF 0x2000:0c43 
1b34:071b: ADD SP,0xa 
1b34:071e: PUSH word ptr [0x5e98] 
1b34:0722: PUSH word ptr [0x5e96] 
1b34:0726: MOV AX,word ptr [BP + 0x8] 
1b34:0729: ADD AX,0x8 
1b34:072c: PUSH AX 
1b34:072d: MOV AX,word ptr [BP + 0xa] 
1b34:0730: ADD AX,0xfff0 
1b34:0733: PUSH AX 
1b34:0734: MOV AX,0x5 
1b34:0737: PUSH AX 
1b34:0738: CALLF 0x2000:0c43 
1b34:073d: ADD SP,0xa 
1b34:0740: PUSH word ptr [0x5e98] 
1b34:0744: PUSH word ptr [0x5e96] 
1b34:0748: PUSH word ptr [BP + 0xc] 
1b34:074b: PUSH word ptr [BP + 0x6] 
1b34:074e: MOV AX,0x2 
1b34:0751: PUSH AX 
1b34:0752: CALLF 0x2000:0c43 
1b34:0757: ADD SP,0xa 
1b34:075a: PUSH word ptr [0x5e98] 
1b34:075e: PUSH word ptr [0x5e96] 
1b34:0762: PUSH word ptr [BP + 0xc] 
1b34:0765: MOV AX,word ptr [BP + 0xa] 
1b34:0768: ADD AX,0xfff0 
1b34:076b: PUSH AX 
1b34:076c: MOV AX,0x7 
1b34:076f: PUSH AX 
1b34:0770: CALLF 0x2000:0c43 
1b34:0775: ADD SP,0xa 
1b34:0778: MOV SP,BP 
1b34:077a: POP BP 
1b34:077b: RETF 
