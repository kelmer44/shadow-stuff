14ce:0524: PUSH BP 
14ce:0525: MOV BP,SP 
14ce:0527: SUB SP,0xa 
14ce:052a: MOV word ptr [BP + -0xa],0x0 
14ce:052f: MOV DX,0x40 
14ce:0532: XOR AX,AX 
14ce:0534: PUSH DX 
14ce:0535: PUSH AX 
14ce:0536: CALLF 0x1000:07c1 
14ce:053b: ADD SP,0x4 
14ce:053e: MOV AX,0x48 
14ce:0541: PUSH AX 
14ce:0542: PUSH DS 
14ce:0543: MOV AX,0xa34 
14ce:0546: PUSH AX 
14ce:0547: PUSH DS 
14ce:0548: MOV AX,0x9ec 
14ce:054b: PUSH AX 
14ce:054c: CALLF 0x2000:699f 
14ce:0551: ADD SP,0xa 
14ce:0554: MOV AX,0x18 
14ce:0557: PUSH AX 
14ce:0558: PUSH DS 
14ce:0559: MOV AX,0xb4e 
14ce:055c: PUSH AX 
14ce:055d: CALLF 0x1000:ecda 
14ce:0562: ADD SP,0x6 
14ce:0565: MOV word ptr [0x5df4],DX 
14ce:0569: MOV [0x5df2],AX 
14ce:056c: CALLF 0x1000:fb8c 
14ce:0571: MOV AX,0x3 
14ce:0574: PUSH AX 
14ce:0575: MOV AX,0x2 
14ce:0578: PUSH AX 
14ce:0579: MOV AX,0x1 
14ce:057c: PUSH AX 
14ce:057d: XOR AX,AX 
14ce:057f: PUSH AX 
14ce:0580: CALLF 0x1000:f04b 
14ce:0585: ADD SP,0x8 
14ce:0588: PUSH word ptr [0x5e80] 
14ce:058c: PUSH word ptr [0x5e7e] 
14ce:0590: MOV AX,0x4b 
14ce:0593: PUSH AX 
14ce:0594: PUSH DS 
14ce:0595: MOV AX,0xb56 
14ce:0598: PUSH AX 
14ce:0599: CALLF 0x2000:436c 
14ce:059e: ADD SP,0xa 
14ce:05a1: MOV word ptr [0x420c],0x4b 
14ce:05a7: XOR AX,AX 
14ce:05a9: MOV [0x5dec],AX 
14ce:05ac: MOV [0x5dea],AX 
14ce:05af: JMP 0x1000:5761 
14ce:05b2: MOV AX,[0x5a14] 
14ce:05b5: MOV [0x5dee],AX 
14ce:05b8: MOV AX,[0x5a16] 
14ce:05bb: MOV [0x5df0],AX 
14ce:05be: CMP word ptr [0x5a14],0x67 
14ce:05c3: JGE 0x1000:52ae 
14ce:05c5: MOV AX,0x67 
14ce:05c8: MOV [0x5a14],AX 
14ce:05cb: MOV [0x5dee],AX 
14ce:05ce: CMP word ptr [0x5a14],0xe7 
14ce:05d4: JLE 0x1000:52bf 
14ce:05d6: MOV AX,0xe7 
14ce:05d9: MOV [0x5a14],AX 
14ce:05dc: MOV [0x5dee],AX 
14ce:05df: CMP word ptr [0x5a16],0x2c 
14ce:05e4: JGE 0x1000:52cf 
14ce:05e6: MOV AX,0x2c 
14ce:05e9: MOV [0x5a16],AX 
14ce:05ec: MOV [0x5df0],AX 
14ce:05ef: CMP word ptr [0x5a16],0xab 
14ce:05f5: JLE 0x1000:52e0 
14ce:05f7: MOV AX,0xab 
14ce:05fa: MOV [0x5a16],AX 
14ce:05fd: MOV [0x5df0],AX 
14ce:0600: MOV AX,0xffff 
14ce:0603: PUSH AX 
14ce:0604: MOV AX,0x15 
14ce:0607: PUSH AX 
14ce:0608: PUSH DS 
14ce:0609: MOV AX,0xa7c 
14ce:060c: PUSH AX 
14ce:060d: PUSH word ptr [0x5df0] 
14ce:0611: PUSH word ptr [0x5dee] 
14ce:0615: CALLF 0x1000:f95f 
14ce:061a: ADD SP,0xc 
14ce:061d: MOV word ptr [BP + -0x4],AX 
14ce:0620: OR AX,AX 
14ce:0622: JGE 0x1000:5307 
14ce:0624: JMP 0x1000:5434 
14ce:0627: CMP AX,0x14 
14ce:062a: JBE 0x1000:530f 
14ce:062c: JMP 0x1000:542c 
14ce:062f: MOV BX,AX 
14ce:0631: SHL BX,0x1 
14ce:0633: JMP word ptr CS:[BX + 0x638] 
14ce:0662: MOV word ptr [0x5dea],0x1 
14ce:0668: JMP 0x1000:53ed 
14ce:066b: MOV word ptr [0x5dea],0x2 
14ce:0671: JMP 0x1000:53ed 
14ce:0674: MOV word ptr [0x5dea],0x3 
14ce:067a: JMP 0x1000:53ed 
14ce:067d: MOV word ptr [0x5dea],0x4 
14ce:0683: JMP 0x1000:53ed 
14ce:0686: MOV word ptr [0x5dea],0x5 
14ce:068c: JMP 0x1000:53ac 
14ce:068e: MOV word ptr [0x5dea],0x5 
14ce:0694: JMP 0x1000:53bb 
14ce:0696: MOV word ptr [0x5dea],0x5 
14ce:069c: JMP 0x1000:53c9 
14ce:069e: MOV word ptr [0x5dea],0x5 
14ce:06a4: JMP 0x1000:53d7 
14ce:06a6: MOV word ptr [0x5dea],0x1 
14ce:06ac: JMP 0x1000:5403 
14ce:06ae: MOV word ptr [0x5dea],0x2 
14ce:06b4: JMP 0x1000:5403 
14ce:06b6: MOV word ptr [0x5dea],0x3 
14ce:06bc: JMP 0x1000:5403 
14ce:06be: MOV word ptr [0x5dea],0x4 
14ce:06c4: JMP 0x1000:5403 
14ce:06c6: MOV word ptr [0x5dea],0x0 
14ce:06cc: MOV word ptr [0x5dec],0x1 
14ce:06d2: JMP 0x1000:5434 
14ce:06d5: MOV word ptr [0x5dea],0x0 
14ce:06db: MOV word ptr [0x5dec],0x2 
14ce:06e1: JMP 0x1000:5434 
14ce:06e3: MOV word ptr [0x5dea],0x0 
14ce:06e9: MOV word ptr [0x5dec],0x3 
14ce:06ef: JMP 0x1000:5434 
14ce:06f1: MOV word ptr [0x5dea],0x0 
14ce:06f7: MOV word ptr [0x5dec],0x4 
14ce:06fd: JMP 0x1000:5434 
14ce:06ff: MOV word ptr [0x5dea],0x0 
14ce:0705: JMP 0x1000:53ed 
14ce:0707: MOV word ptr [0x5dea],0x5 
14ce:070d: MOV word ptr [0x5dec],0x0 
14ce:0713: JMP 0x1000:5434 
14ce:0715: MOV word ptr [0x5dea],0x5 
14ce:071b: JMP 0x1000:5403 
14ce:071d: MOV word ptr [0x5dea],0x0 
14ce:0723: MOV word ptr [0x5dec],0x5 
14ce:0729: JMP 0x1000:5434 
14ce:072b: MOV AX,[0x5dee] 
14ce:072e: ADD AX,0xff89 
14ce:0731: MOV BX,0x18 
14ce:0734: XOR DX,DX 
14ce:0736: DIV BX 
14ce:0738: INC AX 
14ce:0739: MOV [0x5dea],AX 
14ce:073c: MOV AX,[0x5df0] 
14ce:073f: ADD AX,0xffc4 
14ce:0742: XOR DX,DX 
14ce:0744: DIV BX 
14ce:0746: INC AX 
14ce:0747: MOV [0x5dec],AX 
14ce:074a: JMP 0x1000:5434 
14ce:074c: XOR AX,AX 
14ce:074e: MOV [0x5dec],AX 
14ce:0751: MOV [0x5dea],AX 
14ce:0754: PUSH CS 
14ce:0755: CALL 0x1000:5195 
14ce:0758: CALLF 0x2000:5569 
14ce:075d: CMP word ptr [0x5a0c],0x0 
14ce:0762: JNZ 0x1000:5455 
14ce:0764: CMP byte ptr [0x5a06],0x0 
14ce:0769: JNZ 0x1000:5455 
14ce:076b: CMP byte ptr [0x5a04],0x0 
14ce:0770: JNZ 0x1000:5455 
14ce:0772: JMP 0x1000:5292 
14ce:0775: PUSH CS 
14ce:0776: CALL 0x1000:512a 
14ce:0779: OR AX,AX 
14ce:077b: JZ 0x1000:5462 
14ce:077d: MOV word ptr [BP + -0xa],0x2 
14ce:0782: MOV word ptr [BP + -0x6],0x0 
14ce:0787: TEST word ptr [0x5a0c],0x1 
14ce:078d: JZ 0x1000:5476 
14ce:078f: MOV word ptr [BP + -0x6],0x1 
14ce:0794: JMP 0x1000:548f 
14ce:0796: TEST word ptr [0x5a0c],0x2 
14ce:079c: JZ 0x1000:548f 
14ce:079e: CMP word ptr [BP + -0x4],0x0 
14ce:07a2: JL 0x1000:548f 
14ce:07a4: CMP word ptr [BP + -0x4],0x10 
14ce:07a8: JGE 0x1000:548f 
14ce:07aa: MOV word ptr [BP + -0x6],0x1c 
14ce:07af: CMP word ptr [BP + -0x6],0x0 
14ce:07b3: JNZ 0x1000:549d 
14ce:07b5: MOV AL,[0x5a06] 
14ce:07b8: MOV AH,0x0 
14ce:07ba: MOV word ptr [BP + -0x6],AX 
14ce:07bd: MOV AL,[0x5a04] 
14ce:07c0: MOV AH,0x0 
14ce:07c2: MOV word ptr [BP + -0x8],AX 
14ce:07c5: MOV byte ptr [BP + -0x1],0x0 
14ce:07c9: TEST AX,0x1 
14ce:07cc: JZ 0x1000:54bd 
14ce:07ce: CMP word ptr [0x5dec],0x0 
14ce:07d3: JLE 0x1000:54bd 
14ce:07d5: MOV byte ptr [BP + -0x1],0x1 
14ce:07d9: DEC word ptr [0x5dec] 
14ce:07dd: TEST word ptr [BP + -0x8],0x2 
14ce:07e2: JZ 0x1000:54d3 
14ce:07e4: CMP word ptr [0x5dec],0x5 
14ce:07e9: JGE 0x1000:54d3 
14ce:07eb: MOV byte ptr [BP + -0x1],0x1 
14ce:07ef: INC word ptr [0x5dec] 
14ce:07f3: TEST word ptr [BP + -0x8],0x4 
14ce:07f8: JZ 0x1000:54e9 
14ce:07fa: CMP word ptr [0x5dea],0x0 
14ce:07ff: JLE 0x1000:54e9 
14ce:0801: MOV byte ptr [BP + -0x1],0x1 
14ce:0805: DEC word ptr [0x5dea] 
14ce:0809: TEST word ptr [BP + -0x8],0x8 
14ce:080e: JZ 0x1000:54ff 
14ce:0810: CMP word ptr [0x5dea],0x5 
14ce:0815: JGE 0x1000:54ff 
14ce:0817: MOV byte ptr [BP + -0x1],0x1 
14ce:081b: INC word ptr [0x5dea] 
14ce:081f: CMP byte ptr [BP + -0x1],0x1 
14ce:0823: JZ 0x1000:5508 
14ce:0825: JMP 0x1000:565a 
14ce:0828: MOV word ptr [BP + -0x4],0x14 
14ce:082d: CMP word ptr [0x5dea],0x0 
14ce:0832: JNZ 0x1000:5520 
14ce:0834: CMP word ptr [0x5dec],0x0 
14ce:0839: JNZ 0x1000:5520 
14ce:083b: MOV word ptr [BP + -0x4],0x10 
14ce:0840: CMP word ptr [0x5dea],0x5 
14ce:0845: JNZ 0x1000:5533 
14ce:0847: CMP word ptr [0x5dec],0x0 
14ce:084c: JNZ 0x1000:5533 
14ce:084e: MOV word ptr [BP + -0x4],0x11 
14ce:0853: CMP word ptr [0x5dea],0x5 
14ce:0858: JNZ 0x1000:5546 
14ce:085a: CMP word ptr [0x5dec],0x5 
14ce:085f: JNZ 0x1000:5546 
14ce:0861: MOV word ptr [BP + -0x4],0x12 
14ce:0866: CMP word ptr [0x5dea],0x0 
14ce:086b: JNZ 0x1000:5559 
14ce:086d: CMP word ptr [0x5dec],0x5 
14ce:0872: JNZ 0x1000:5559 
14ce:0874: MOV word ptr [BP + -0x4],0x13 
14ce:0879: CMP word ptr [0x5dea],0x0 
14ce:087e: JLE 0x1000:5575 
14ce:0880: CMP word ptr [0x5dea],0x5 
14ce:0885: JGE 0x1000:5575 
14ce:0887: CMP word ptr [0x5dec],0x0 
14ce:088c: JNZ 0x1000:5575 
14ce:088e: MOV AX,[0x5dea] 
14ce:0891: DEC AX 
14ce:0892: MOV word ptr [BP + -0x4],AX 
14ce:0895: CMP word ptr [0x5dea],0x0 
14ce:089a: JLE 0x1000:5593 
14ce:089c: CMP word ptr [0x5dea],0x5 
14ce:08a1: JGE 0x1000:5593 
14ce:08a3: CMP word ptr [0x5dec],0x5 
14ce:08a8: JNZ 0x1000:5593 
14ce:08aa: MOV AX,[0x5dea] 
14ce:08ad: ADD AX,0x7 
14ce:08b0: MOV word ptr [BP + -0x4],AX 
14ce:08b3: CMP word ptr [0x5dec],0x0 
14ce:08b8: JLE 0x1000:55b1 
14ce:08ba: CMP word ptr [0x5dec],0x5 
14ce:08bf: JGE 0x1000:55b1 
14ce:08c1: CMP word ptr [0x5dea],0x0 
14ce:08c6: JNZ 0x1000:55b1 
14ce:08c8: MOV AX,[0x5dec] 
14ce:08cb: ADD AX,0xb 
14ce:08ce: MOV word ptr [BP + -0x4],AX 
14ce:08d1: CMP word ptr [0x5dec],0x0 
14ce:08d6: JLE 0x1000:55cf 
14ce:08d8: CMP word ptr [0x5dec],0x5 
14ce:08dd: JGE 0x1000:55cf 
14ce:08df: CMP word ptr [0x5dea],0x5 
14ce:08e4: JNZ 0x1000:55cf 
14ce:08e6: MOV AX,[0x5dec] 
14ce:08e9: ADD AX,0x3 
14ce:08ec: MOV word ptr [BP + -0x4],AX 
14ce:08ef: CMP word ptr [BP + -0x4],0x14 
14ce:08f3: JZ 0x1000:563c 
14ce:08f5: MOV AX,word ptr [BP + -0x4] 
14ce:08f8: MOV DX,0xa 
14ce:08fb: MUL DX 
14ce:08fd: MOV BX,AX 
14ce:08ff: ADD BX,0xa7c 
14ce:0903: MOV AX,DS 
14ce:0905: MOV ES,AX 
14ce:0907: MOV AX,word ptr ES:[BX] 
14ce:090a: PUSH AX 
14ce:090b: MOV AX,word ptr [BP + -0x4] 
14ce:090e: MOV DX,0xa 
14ce:0911: MUL DX 
14ce:0913: MOV BX,AX 
14ce:0915: ADD BX,0xa7c 
14ce:0919: MOV AX,DS 
14ce:091b: MOV ES,AX 
14ce:091d: POP AX 
14ce:091e: ADD AX,word ptr ES:[BX + 0x4] 
14ce:0922: SAR AX,0x1 
14ce:0924: MOV [0x5a14],AX 
14ce:0927: MOV AX,word ptr [BP + -0x4] 
14ce:092a: MOV DX,0xa 
14ce:092d: MUL DX 
14ce:092f: MOV BX,AX 
14ce:0931: ADD BX,0xa7c 
14ce:0935: MOV AX,DS 
14ce:0937: MOV ES,AX 
14ce:0939: MOV AX,word ptr ES:[BX + 0x2] 
14ce:093d: PUSH AX 
14ce:093e: MOV AX,word ptr [BP + -0x4] 
14ce:0941: MOV DX,0xa 
14ce:0944: MUL DX 
14ce:0946: MOV BX,AX 
14ce:0948: ADD BX,0xa7c 
14ce:094c: MOV AX,DS 
14ce:094e: MOV ES,AX 
14ce:0950: POP AX 
14ce:0951: ADD AX,word ptr ES:[BX + 0x6] 
14ce:0955: SAR AX,0x1 
14ce:0957: MOV [0x5a16],AX 
14ce:095a: JMP 0x1000:565a 
14ce:095c: MOV AX,[0x5dea] 
14ce:095f: DEC AX 
14ce:0960: MOV DX,0x18 
14ce:0963: MUL DX 
14ce:0965: ADD AX,0x82 
14ce:0968: MOV [0x5a14],AX 
14ce:096b: MOV AX,[0x5dec] 
14ce:096e: DEC AX 
14ce:096f: MOV DX,0x18 
14ce:0972: MUL DX 
14ce:0974: ADD AX,0x47 
14ce:0977: MOV [0x5a16],AX 
14ce:097a: CMP word ptr [BP + -0x6],0x1 
14ce:097e: JNZ 0x1000:5665 
14ce:0980: MOV word ptr [BP + -0xa],0x1 
14ce:0985: CMP word ptr [BP + -0x6],0x1c 
14ce:0989: JZ 0x1000:566e 
14ce:098b: JMP 0x1000:575c 
14ce:098e: CMP word ptr [0x5dea],0x0 
14ce:0993: JNZ 0x1000:56a9 
14ce:0995: CMP word ptr [0x5dec],0x1 
14ce:099a: JL 0x1000:56a9 
14ce:099c: CMP word ptr [0x5dec],0x4 
14ce:09a1: JG 0x1000:56a9 
14ce:09a3: CMP word ptr [0x2e10],0x0 
14ce:09a8: JZ 0x1000:569a 
14ce:09aa: PUSH word ptr [0x5e80] 
14ce:09ae: PUSH word ptr [0x5e7e] 
14ce:09b2: CALLF 0x1000:fb46 
14ce:09b7: ADD SP,0x4 
14ce:09ba: MOV AX,0xffff 
14ce:09bd: PUSH AX 
14ce:09be: PUSH word ptr [0x5dec] 
14ce:09c2: PUSH CS 
14ce:09c3: CALL 0x1000:4f75 
14ce:09c6: ADD SP,0x4 
14ce:09c9: CMP word ptr [0x5dea],0x5 
14ce:09ce: JNZ 0x1000:56e4 
14ce:09d0: CMP word ptr [0x5dec],0x1 
14ce:09d5: JL 0x1000:56e4 
14ce:09d7: CMP word ptr [0x5dec],0x4 
14ce:09dc: JG 0x1000:56e4 
14ce:09de: CMP word ptr [0x2e10],0x0 
14ce:09e3: JZ 0x1000:56d5 
14ce:09e5: PUSH word ptr [0x5e80] 
14ce:09e9: PUSH word ptr [0x5e7e] 
14ce:09ed: CALLF 0x1000:fb46 
14ce:09f2: ADD SP,0x4 
14ce:09f5: MOV AX,0x1 
14ce:09f8: PUSH AX 
14ce:09f9: PUSH word ptr [0x5dec] 
14ce:09fd: PUSH CS 
14ce:09fe: CALL 0x1000:4f75 
14ce:0a01: ADD SP,0x4 
14ce:0a04: CMP word ptr [0x5dec],0x0 
14ce:0a09: JNZ 0x1000:571f 
14ce:0a0b: CMP word ptr [0x5dea],0x1 
14ce:0a10: JL 0x1000:571f 
14ce:0a12: CMP word ptr [0x5dea],0x4 
14ce:0a17: JG 0x1000:571f 
14ce:0a19: CMP word ptr [0x2e10],0x0 
14ce:0a1e: JZ 0x1000:5710 
14ce:0a20: PUSH word ptr [0x5e80] 
14ce:0a24: PUSH word ptr [0x5e7e] 
14ce:0a28: CALLF 0x1000:fb46 
14ce:0a2d: ADD SP,0x4 
14ce:0a30: MOV AX,0xffff 
14ce:0a33: PUSH AX 
14ce:0a34: PUSH word ptr [0x5dea] 
14ce:0a38: PUSH CS 
14ce:0a39: CALL 0x1000:4d52 
14ce:0a3c: ADD SP,0x4 
14ce:0a3f: CMP word ptr [0x5dec],0x5 
14ce:0a44: JNZ 0x1000:5761 
14ce:0a46: CMP word ptr [0x5dea],0x1 
14ce:0a4b: JL 0x1000:5761 
14ce:0a4d: CMP word ptr [0x5dea],0x4 
14ce:0a52: JG 0x1000:5761 
14ce:0a54: CMP word ptr [0x2e10],0x0 
14ce:0a59: JZ 0x1000:574b 
14ce:0a5b: PUSH word ptr [0x5e80] 
14ce:0a5f: PUSH word ptr [0x5e7e] 
14ce:0a63: CALLF 0x1000:fb46 
14ce:0a68: ADD SP,0x4 
14ce:0a6b: MOV AX,0x1 
14ce:0a6e: PUSH AX 
14ce:0a6f: PUSH word ptr [0x5dea] 
14ce:0a73: PUSH CS 
14ce:0a74: CALL 0x1000:4d52 
14ce:0a77: ADD SP,0x4 
14ce:0a7a: JMP 0x1000:5761 
14ce:0a7c: CALLF 0x1000:12a6 
14ce:0a81: CMP word ptr [BP + -0xa],0x0 
14ce:0a85: JNZ 0x1000:576a 
14ce:0a87: JMP 0x1000:5292 
14ce:0a8a: PUSH word ptr [0x5df4] 
14ce:0a8e: PUSH word ptr [0x5df2] 
14ce:0a92: CALLF 0x2000:3957 
14ce:0a97: ADD SP,0x4 
14ce:0a9a: XOR AX,AX 
14ce:0a9c: PUSH AX 
14ce:0a9d: PUSH AX 
14ce:0a9e: CALLF 0x1000:07c1 
14ce:0aa3: ADD SP,0x4 
14ce:0aa6: CMP word ptr [BP + -0xa],0x2 
14ce:0aaa: JNZ 0x1000:5791 
14ce:0aac: MOV AX,0x2 
14ce:0aaf: JMP 0x1000:5793 
14ce:0ab1: XOR AX,AX 
14ce:0ab3: MOV SP,BP 
14ce:0ab5: POP BP 
14ce:0ab6: RETF 
