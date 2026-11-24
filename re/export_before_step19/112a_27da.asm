112a:27da: PUSH BP 
112a:27db: MOV BP,SP 
112a:27dd: SUB SP,0x14 
112a:27e0: MOV word ptr [BP + -0x14],0x4a 
112a:27e5: MOV word ptr [BP + -0x12],0x40 
112a:27ea: MOV word ptr [BP + -0x10],0xc 
112a:27ef: MOV word ptr [BP + -0x6],0xa 
112a:27f4: PUSH word ptr [0x5db6] 
112a:27f8: PUSH word ptr [0x5db4] 
112a:27fc: XOR AX,AX 
112a:27fe: PUSH AX 
112a:27ff: PUSH AX 
112a:2800: MOV AX,0x10 
112a:2803: PUSH AX 
112a:2804: CALLF 0x2000:0c43 
112a:2809: ADD SP,0xa 
112a:280c: CMP word ptr [BP + 0xc],0x0 
112a:2810: JLE 0x1000:3aca 
112a:2812: PUSH word ptr [0x5db6] 
112a:2816: PUSH word ptr [0x5db4] 
112a:281a: XOR AX,AX 
112a:281c: PUSH AX 
112a:281d: PUSH AX 
112a:281e: MOV AX,0x34 
112a:2821: PUSH AX 
112a:2822: CALLF 0x2000:0c43 
112a:2827: ADD SP,0xa 
112a:282a: MOV AX,word ptr [BP + 0xc] 
112a:282d: ADD AX,word ptr [BP + -0x6] 
112a:2830: CMP AX,word ptr [BP + 0x6] 
112a:2833: JGE 0x1000:3aed 
112a:2835: PUSH word ptr [0x5db6] 
112a:2839: PUSH word ptr [0x5db4] 
112a:283d: XOR AX,AX 
112a:283f: PUSH AX 
112a:2840: PUSH AX 
112a:2841: MOV AX,0x35 
112a:2844: PUSH AX 
112a:2845: CALLF 0x2000:0c43 
112a:284a: ADD SP,0xa 
112a:284d: MOV word ptr [BP + -0xe],0x0 
112a:2852: JMP 0x1000:3bd2 
112a:2855: PUSH word ptr [0x60ca] 
112a:2859: PUSH word ptr [0x60c8] 
112a:285d: MOV AX,word ptr [BP + -0xe] 
112a:2860: ADD AX,word ptr [BP + 0xc] 
112a:2863: SHL AX,0x1 
112a:2865: SHL AX,0x1 
112a:2867: LES BX,[BP + 0x8] 
112a:286a: ADD BX,AX 
112a:286c: PUSH word ptr ES:[BX + 0x2] 
112a:2870: CALLF 0x1000:aad3 
112a:2875: ADD SP,0x6 
112a:2878: MOV word ptr [BP + -0x2],DX 
112a:287b: MOV word ptr [BP + -0x4],AX 
112a:287e: MOV AX,word ptr [BP + -0x14] 
112a:2881: ADD AX,0x15 
112a:2884: MOV word ptr [BP + -0xc],AX 
112a:2887: MOV AX,word ptr [BP + -0xe] 
112a:288a: MUL word ptr [BP + -0x10] 
112a:288d: ADD AX,word ptr [BP + -0x12] 
112a:2890: INC AX 
112a:2891: MOV word ptr [BP + -0xa],AX 
112a:2894: MOV AX,0x78 
112a:2897: PUSH AX 
112a:2898: CALLF 0x1000:b664 
112a:289d: INC SP 
112a:289e: INC SP 
112a:289f: PUSH word ptr [BP + -0x2] 
112a:28a2: PUSH word ptr [BP + -0x4] 
112a:28a5: PUSH word ptr [0x59f2] 
112a:28a9: PUSH word ptr [0x59f0] 
112a:28ad: MOV AX,word ptr [BP + -0xa] 
112a:28b0: INC AX 
112a:28b1: PUSH AX 
112a:28b2: MOV AX,word ptr [BP + -0xc] 
112a:28b5: INC AX 
112a:28b6: PUSH AX 
112a:28b7: CALLF 0x2000:52a4 
112a:28bc: ADD SP,0xc 
112a:28bf: MOV AX,0x77 
112a:28c2: PUSH AX 
112a:28c3: CALLF 0x1000:b664 
112a:28c8: INC SP 
112a:28c9: INC SP 
112a:28ca: PUSH word ptr [BP + -0x2] 
112a:28cd: PUSH word ptr [BP + -0x4] 
112a:28d0: PUSH word ptr [0x59f2] 
112a:28d4: PUSH word ptr [0x59f0] 
112a:28d8: PUSH word ptr [BP + -0xa] 
112a:28db: PUSH word ptr [BP + -0xc] 
112a:28de: CALLF 0x2000:52a4 
112a:28e3: ADD SP,0xc 
112a:28e6: MOV AX,word ptr [BP + -0x14] 
112a:28e9: MOV word ptr [BP + -0xc],AX 
112a:28ec: MOV AX,word ptr [BP + -0xe] 
112a:28ef: MUL word ptr [BP + -0x10] 
112a:28f2: ADD AX,word ptr [BP + -0x12] 
112a:28f5: ADD AX,0xfffd 
112a:28f8: MOV word ptr [BP + -0xa],AX 
112a:28fb: MOV AX,word ptr [BP + -0xe] 
112a:28fe: ADD AX,word ptr [BP + 0xc] 
112a:2901: SHL AX,0x1 
112a:2903: SHL AX,0x1 
112a:2905: LES BX,[BP + 0x8] 
112a:2908: ADD BX,AX 
112a:290a: MOV AX,word ptr ES:[BX + 0x2] 
112a:290e: MOV word ptr [BP + -0x8],AX 
112a:2911: PUSH word ptr [0x5dac] 
112a:2915: PUSH word ptr [0x5daa] 
112a:2919: MOV AL,byte ptr [BP + 0x10] 
112a:291c: MOV AH,0x0 
112a:291e: PUSH AX 
112a:291f: PUSH word ptr [BP + -0xa] 
112a:2922: PUSH word ptr [BP + -0xc] 
112a:2925: PUSH word ptr [BP + -0x8] 
112a:2928: PUSH CS 
112a:2929: CALL 0x1000:1641 
112a:292c: ADD SP,0xc 
112a:292f: INC word ptr [BP + -0xe] 
112a:2932: MOV AX,word ptr [BP + -0xe] 
112a:2935: CMP AX,word ptr [BP + -0x6] 
112a:2938: JGE 0x1000:3be5 
112a:293a: ADD AX,word ptr [BP + 0xc] 
112a:293d: CMP AX,word ptr [BP + 0x6] 
112a:2940: JGE 0x1000:3be5 
112a:2942: JMP 0x1000:3af5 
112a:2945: CMP word ptr [BP + 0x6],0x0 
112a:2949: JZ 0x1000:3c34 
112a:294b: MOV AX,word ptr [BP + -0x14] 
112a:294e: ADD AX,0x10 
112a:2951: MOV word ptr [BP + -0xc],AX 
112a:2954: MOV AX,word ptr [BP + 0xe] 
112a:2957: SUB AX,word ptr [BP + 0xc] 
112a:295a: MUL word ptr [BP + -0x10] 
112a:295d: ADD AX,word ptr [BP + -0x12] 
112a:2960: DEC AX 
112a:2961: MOV word ptr [BP + -0xa],AX 
112a:2964: MOV AL,[0x6f2] 
112a:2967: MOV AH,0x0 
112a:2969: PUSH AX 
112a:296a: MOV AX,word ptr [BP + -0xa] 
112a:296d: ADD AX,word ptr [BP + -0x10] 
112a:2970: DEC AX 
112a:2971: PUSH AX 
112a:2972: MOV AX,0xfd 
112a:2975: PUSH AX 
112a:2976: PUSH word ptr [BP + -0xa] 
112a:2979: PUSH word ptr [BP + -0xc] 
112a:297c: CALLF 0x2000:524e 
112a:2981: ADD SP,0xa 
112a:2984: INC byte ptr [0x6f2] 
112a:2988: CMP byte ptr [0x6f2],0x60 
112a:298d: JC 0x1000:3c34 
112a:298f: MOV byte ptr [0x6f2],0x50 
112a:2994: MOV SP,BP 
112a:2996: POP BP 
112a:2997: RETF 
