112a:32e2: PUSH BP 
112a:32e3: MOV BP,SP 
112a:32e5: SUB SP,0x1c6 
112a:32e9: MOV word ptr [BP + 0xfe3a],0x0 
112a:32ef: PUSH SS 
112a:32f0: LEA AX,[BP + 0xff12] 
112a:32f4: PUSH AX 
112a:32f5: PUSH DS 
112a:32f6: MOV AX,0x8f4 
112a:32f9: PUSH AX 
112a:32fa: MOV CX,0x5c 
112a:32fd: CALLF 0x1000:0550 
112a:3302: PUSH SS 
112a:3303: LEA AX,[BP + 0xff6e] 
112a:3307: PUSH AX 
112a:3308: PUSH DS 
112a:3309: MOV AX,0x950 
112a:330c: PUSH AX 
112a:330d: MOV CX,0x50 
112a:3310: CALLF 0x1000:0550 
112a:3315: PUSH SS 
112a:3316: LEA AX,[BP + -0x42] 
112a:3319: PUSH AX 
112a:331a: PUSH DS 
112a:331b: MOV AX,0x9a0 
112a:331e: PUSH AX 
112a:331f: MOV CX,0x28 
112a:3322: CALLF 0x1000:0550 
112a:3327: MOV word ptr [BP + -0xe],0x0 
112a:332c: MOV word ptr [BP + -0x10],0x0 
112a:3331: MOV word ptr [BP + -0xc],0x40 
112a:3336: MOV word ptr [BP + -0xa],0x10d 
112a:333b: MOV word ptr [BP + -0x8],0x41 
112a:3340: MOV word ptr [BP + -0x6],0xbb 
112a:3345: MOV word ptr [BP + -0x4],0x8 
112a:334a: MOV word ptr [BP + -0x2],0x8 
112a:334f: XOR AX,AX 
112a:3351: PUSH AX 
112a:3352: PUSH AX 
112a:3353: MOV AX,0x1 
112a:3356: PUSH AX 
112a:3357: CALLF 0x2000:2c3b 
112a:335c: ADD SP,0x6 
112a:335f: XOR AX,AX 
112a:3361: PUSH AX 
112a:3362: PUSH AX 
112a:3363: CALLF 0x1000:07c1 
112a:3368: ADD SP,0x4 
112a:336b: PUSH CS 
112a:336c: CALL 0x1000:12a6 
112a:336f: MOV BX,word ptr [0x4266] 
112a:3373: SHL BX,0x1 
112a:3375: MOV AX,word ptr [BX + 0x3b2a] 
112a:3379: MOV word ptr [BP + -0x1a],AX 
112a:337c: MOV BX,word ptr [0x4268] 
112a:3380: SHL BX,0x1 
112a:3382: MOV AX,word ptr [BX + 0x3b2a] 
112a:3386: MOV word ptr [BP + -0x18],AX 
112a:3389: MOV BX,word ptr [0x426a] 
112a:338d: SHL BX,0x1 
112a:338f: MOV AX,word ptr [BX + 0x3b2a] 
112a:3393: MOV word ptr [BP + -0x16],AX 
112a:3396: MOV word ptr [BP + 0xfe42],0x0 
112a:339c: JMP 0x1000:4667 
112a:339e: PUSH SS 
112a:339f: MOV AX,word ptr [BP + 0xfe42] 
112a:33a3: MOV DX,0x14 
112a:33a6: MUL DX 
112a:33a8: LEA DX,[BP + 0xfe4a] 
112a:33ac: ADD AX,DX 
112a:33ae: PUSH AX 
112a:33af: MOV AX,word ptr [BP + 0xfe42] 
112a:33b3: ADD AX,0x28 
112a:33b6: PUSH AX 
112a:33b7: MOV AX,0x2 
112a:33ba: PUSH AX 
112a:33bb: CALLF 0x1000:7387 
112a:33c0: ADD SP,0x8 
112a:33c3: INC word ptr [BP + 0xfe42] 
112a:33c7: CMP word ptr [BP + 0xfe42],0xa 
112a:33cc: JL 0x1000:463e 
112a:33ce: MOV word ptr [BP + 0xfe3c],0xa0 
112a:33d4: MOV word ptr [BP + 0xfe3e],0xa0 
112a:33da: MOV DX,0x40 
112a:33dd: XOR AX,AX 
112a:33df: PUSH DX 
112a:33e0: PUSH AX 
112a:33e1: CALLF 0x1000:07c1 
112a:33e6: ADD SP,0x4 
112a:33e9: MOV AX,[0x2df8] 
112a:33ec: MOV word ptr [BP + -0x12],AX 
112a:33ef: JMP 0x1000:4695 
112a:33f1: SUB word ptr [BP + -0x12],0x1e 
112a:33f5: CMP word ptr [BP + -0x12],0x1e 
112a:33f9: JGE 0x1000:4691 
112a:33fb: MOV BX,word ptr [BP + -0x12] 
112a:33fe: SHL BX,0x1 
112a:3400: SHL BX,0x1 
112a:3402: LEA AX,[BP + 0xff12] 
112a:3406: ADD BX,AX 
112a:3408: MOV AX,SS 
112a:340a: MOV ES,AX 
112a:340c: MOV AX,word ptr ES:[BX] 
112a:340f: MOV word ptr [BP + 0xfe3c],AX 
112a:3413: MOV [0x5a14],AX 
112a:3416: MOV BX,word ptr [BP + -0x12] 
112a:3419: SHL BX,0x1 
112a:341b: SHL BX,0x1 
112a:341d: LEA AX,[BP + 0xff12] 
112a:3421: ADD BX,AX 
112a:3423: MOV AX,SS 
112a:3425: MOV ES,AX 
112a:3427: MOV AX,word ptr ES:[BX + 0x2] 
112a:342b: MOV word ptr [BP + 0xfe3e],AX 
112a:342f: MOV [0x5a16],AX 
112a:3432: PUSH word ptr [0x59f2] 
112a:3436: PUSH word ptr [0x59f0] 
112a:343a: PUSH word ptr [0x59f6] 
112a:343e: PUSH word ptr [0x59f4] 
112a:3442: CALLF 0x2000:4cbe 
112a:3447: ADD SP,0x8 
112a:344a: JMP 0x1000:4a3e 
112a:344d: MOV AX,[0x5a14] 
112a:3450: CMP AX,word ptr [BP + -0xc] 
112a:3453: JLE 0x1000:4700 
112a:3455: CMP AX,word ptr [BP + -0xa] 
112a:3458: JGE 0x1000:4700 
112a:345a: MOV word ptr [BP + 0xfe3c],AX 
112a:345e: JMP 0x1000:471a 
112a:3460: MOV AX,[0x5a14] 
112a:3463: CMP AX,word ptr [BP + -0xa] 
112a:3466: JGE 0x1000:4712 
112a:3468: MOV AX,word ptr [BP + -0xc] 
112a:346b: INC AX 
112a:346c: MOV word ptr [BP + 0xfe3c],AX 
112a:3470: JMP 0x1000:471a 
112a:3472: MOV AX,word ptr [BP + -0xa] 
112a:3475: DEC AX 
112a:3476: MOV word ptr [BP + 0xfe3c],AX 
112a:347a: MOV AX,[0x5a16] 
112a:347d: CMP AX,word ptr [BP + -0x6] 
112a:3480: JGE 0x1000:472d 
112a:3482: CMP AX,word ptr [BP + -0x8] 
112a:3485: JLE 0x1000:472d 
112a:3487: MOV word ptr [BP + 0xfe3e],AX 
112a:348b: JMP 0x1000:4747 
112a:348d: MOV AX,[0x5a16] 
112a:3490: CMP AX,word ptr [BP + -0x6] 
112a:3493: JGE 0x1000:473f 
112a:3495: MOV AX,word ptr [BP + -0x8] 
112a:3498: INC AX 
112a:3499: MOV word ptr [BP + 0xfe3e],AX 
112a:349d: JMP 0x1000:4747 
112a:349f: MOV AX,word ptr [BP + -0x6] 
112a:34a2: DEC AX 
112a:34a3: MOV word ptr [BP + 0xfe3e],AX 
112a:34a7: MOV AL,[0x5a04] 
112a:34aa: MOV AH,0x0 
112a:34ac: MOV word ptr [BP + -0x14],AX 
112a:34af: TEST AX,0x8 
112a:34b2: JZ 0x1000:4773 
112a:34b4: MOV AX,word ptr [BP + -0x4] 
112a:34b7: ADD word ptr [BP + 0xfe3c],AX 
112a:34bb: MOV AX,word ptr [BP + 0xfe3c] 
112a:34bf: CMP AX,word ptr [BP + -0xa] 
112a:34c2: JC 0x1000:476c 
112a:34c4: MOV AX,word ptr [BP + -0xa] 
112a:34c7: DEC AX 
112a:34c8: MOV word ptr [BP + 0xfe3c],AX 
112a:34cc: MOV AX,word ptr [BP + 0xfe3c] 
112a:34d0: MOV [0x5a14],AX 
112a:34d3: TEST word ptr [BP + -0x14],0x4 
112a:34d8: JZ 0x1000:4799 
112a:34da: MOV AX,word ptr [BP + -0x4] 
112a:34dd: SUB word ptr [BP + 0xfe3c],AX 
112a:34e1: MOV AX,word ptr [BP + 0xfe3c] 
112a:34e5: CMP AX,word ptr [BP + -0xc] 
112a:34e8: JA 0x1000:4792 
112a:34ea: MOV AX,word ptr [BP + -0xc] 
112a:34ed: INC AX 
112a:34ee: MOV word ptr [BP + 0xfe3c],AX 
112a:34f2: MOV AX,word ptr [BP + 0xfe3c] 
112a:34f6: MOV [0x5a14],AX 
112a:34f9: TEST word ptr [BP + -0x14],0x1 
112a:34fe: JZ 0x1000:47bf 
112a:3500: MOV AX,word ptr [BP + -0x2] 
112a:3503: SUB word ptr [BP + 0xfe3e],AX 
112a:3507: MOV AX,word ptr [BP + 0xfe3e] 
112a:350b: CMP AX,word ptr [BP + -0x8] 
112a:350e: JA 0x1000:47b8 
112a:3510: MOV AX,word ptr [BP + -0x8] 
112a:3513: INC AX 
112a:3514: MOV word ptr [BP + 0xfe3e],AX 
112a:3518: MOV AX,word ptr [BP + 0xfe3e] 
112a:351c: MOV [0x5a16],AX 
112a:351f: TEST word ptr [BP + -0x14],0x2 
112a:3524: JZ 0x1000:47e5 
112a:3526: MOV AX,word ptr [BP + -0x2] 
112a:3529: ADD word ptr [BP + 0xfe3e],AX 
112a:352d: MOV AX,word ptr [BP + 0xfe3e] 
112a:3531: CMP AX,word ptr [BP + -0x6] 
112a:3534: JC 0x1000:47de 
112a:3536: MOV AX,word ptr [BP + -0x6] 
112a:3539: DEC AX 
112a:353a: MOV word ptr [BP + 0xfe3e],AX 
112a:353e: MOV AX,word ptr [BP + 0xfe3e] 
112a:3542: MOV [0x5a16],AX 
112a:3545: PUSH word ptr [0x5db6] 
112a:3549: PUSH word ptr [0x5db4] 
112a:354d: XOR AX,AX 
112a:354f: PUSH AX 
112a:3550: PUSH AX 
112a:3551: MOV AX,0x32 
112a:3554: PUSH AX 
112a:3555: CALLF 0x2000:0c43 
112a:355a: ADD SP,0xa 
112a:355d: CMP byte ptr [0x5a06],0x1 
112a:3562: JZ 0x1000:480c 
112a:3564: TEST word ptr [0x5a0c],0x1 
112a:356a: JZ 0x1000:4812 
112a:356c: MOV word ptr [BP + 0xfe3a],0x1 
112a:3572: MOV word ptr [BP + 0xfe46],0x0 
112a:3578: MOV word ptr [BP + 0xfe42],0x0 
112a:357e: JMP 0x1000:4a0c 
112a:3581: MOV word ptr [BP + 0xfe48],0x1 
112a:3587: MOV word ptr [BP + 0xfe44],0x0 
112a:358d: JMP 0x1000:483d 
112a:358f: MOV AX,word ptr [BP + 0xfe48] 
112a:3593: SHL AX,0x1 
112a:3595: MOV word ptr [BP + 0xfe48],AX 
112a:3599: INC word ptr [BP + 0xfe44] 
112a:359d: MOV AX,word ptr [BP + 0xfe44] 
112a:35a1: CMP AX,word ptr [BP + 0xfe42] 
112a:35a5: JL 0x1000:482f 
112a:35a7: MOV BX,word ptr [BP + 0xfe42] 
112a:35ab: SHL BX,0x1 
112a:35ad: SHL BX,0x1 
112a:35af: SHL BX,0x1 
112a:35b1: LEA AX,[BP + 0xff6e] 
112a:35b5: ADD BX,AX 
112a:35b7: MOV AX,SS 
112a:35b9: MOV ES,AX 
112a:35bb: MOV AX,word ptr ES:[BX] 
112a:35be: CMP AX,word ptr [BP + 0xfe3c] 
112a:35c2: JL 0x1000:4867 
112a:35c4: JMP 0x1000:4a08 
112a:35c7: MOV BX,word ptr [BP + 0xfe42] 
112a:35cb: SHL BX,0x1 
112a:35cd: SHL BX,0x1 
112a:35cf: SHL BX,0x1 
112a:35d1: LEA AX,[BP + 0xff6e] 
112a:35d5: ADD BX,AX 
112a:35d7: MOV AX,SS 
112a:35d9: MOV ES,AX 
112a:35db: MOV AX,word ptr ES:[BX + 0x4] 
112a:35df: CMP AX,word ptr [BP + 0xfe3c] 
112a:35e3: JG 0x1000:4888 
112a:35e5: JMP 0x1000:4a08 
112a:35e8: MOV BX,word ptr [BP + 0xfe42] 
112a:35ec: SHL BX,0x1 
112a:35ee: SHL BX,0x1 
112a:35f0: SHL BX,0x1 
112a:35f2: LEA AX,[BP + 0xff6e] 
112a:35f6: ADD BX,AX 
112a:35f8: MOV AX,SS 
112a:35fa: MOV ES,AX 
112a:35fc: MOV AX,word ptr ES:[BX + 0x2] 
112a:3600: CMP AX,word ptr [BP + 0xfe3e] 
112a:3604: JL 0x1000:48a9 
112a:3606: JMP 0x1000:4a08 
112a:3609: MOV BX,word ptr [BP + 0xfe42] 
112a:360d: SHL BX,0x1 
112a:360f: SHL BX,0x1 
112a:3611: SHL BX,0x1 
112a:3613: LEA AX,[BP + 0xff6e] 
112a:3617: ADD BX,AX 
112a:3619: MOV AX,SS 
112a:361b: MOV ES,AX 
112a:361d: MOV AX,word ptr ES:[BX + 0x6] 
112a:3621: CMP AX,word ptr [BP + 0xfe3e] 
112a:3625: JG 0x1000:48ca 
112a:3627: JMP 0x1000:4a08 
112a:362a: MOV AX,word ptr [BP + 0xfe48] 
112a:362e: TEST word ptr [BP + -0x1a],AX 
112a:3631: JNZ 0x1000:48d6 
112a:3633: JMP 0x1000:4a08 
112a:3636: MOV word ptr [BP + 0xfe40],0x0 
112a:363c: MOV AX,word ptr [BP + 0xfe42] 
112a:3640: MOV DX,0x14 
112a:3643: MUL DX 
112a:3645: LEA DX,[BP + 0xfe4a] 
112a:3649: ADD AX,DX 
112a:364b: MOV DX,SS 
112a:364d: INC AX 
112a:364e: PUSH DX 
112a:364f: PUSH AX 
112a:3650: CALLF 0x2000:541e 
112a:3655: ADD SP,0x4 
112a:3658: ADD AX,word ptr [BP + 0xfe3c] 
112a:365c: ADD AX,0xfffe 
112a:365f: CMP AX,0x11b 
112a:3662: JC 0x1000:492b 
112a:3664: MOV AX,word ptr [BP + 0xfe42] 
112a:3668: MOV DX,0x14 
112a:366b: MUL DX 
112a:366d: LEA DX,[BP + 0xfe4a] 
112a:3671: ADD AX,DX 
112a:3673: MOV DX,SS 
112a:3675: INC AX 
112a:3676: PUSH DX 
112a:3677: PUSH AX 
112a:3678: CALLF 0x2000:541e 
112a:367d: ADD SP,0x4 
112a:3680: ADD AX,word ptr [BP + 0xfe3c] 
112a:3684: ADD AX,0xfee3 
112a:3687: MOV word ptr [BP + 0xfe40],AX 
112a:368b: MOV AX,0x78 
112a:368e: PUSH AX 
112a:368f: MOV AX,0x77 
112a:3692: PUSH AX 
112a:3693: MOV AX,word ptr [BP + 0xfe42] 
112a:3697: MOV DX,0x14 
112a:369a: MUL DX 
112a:369c: LEA DX,[BP + 0xfe4a] 
112a:36a0: ADD AX,DX 
112a:36a2: MOV DX,SS 
112a:36a4: INC AX 
112a:36a5: PUSH DX 
112a:36a6: PUSH AX 
112a:36a7: MOV AX,word ptr [BP + 0xfe3e] 
112a:36ab: ADD AX,0xfffa 
112a:36ae: PUSH AX 
112a:36af: MOV AX,word ptr [BP + 0xfe3c] 
112a:36b3: ADD AX,0xfffe 
112a:36b6: SUB AX,word ptr [BP + 0xfe40] 
112a:36ba: PUSH AX 
112a:36bb: PUSH CS 
112a:36bc: CALL 0x1000:445e 
112a:36bf: ADD SP,0xc 
112a:36c2: OR word ptr [BP + 0xfe46],0x1 
112a:36c8: CMP byte ptr [0x5a06],0x1c 
112a:36cd: JZ 0x1000:497a 
112a:36cf: TEST word ptr [0x5a0c],0x2 
112a:36d5: JNZ 0x1000:497a 
112a:36d7: JMP 0x1000:4a08 
112a:36da: MOV BX,word ptr [BP + 0xfe42] 
112a:36de: SHL BX,0x1 
112a:36e0: SHL BX,0x1 
112a:36e2: LEA AX,[BP + -0x42] 
112a:36e5: ADD BX,AX 
112a:36e7: MOV AX,word ptr SS:[BX] 
112a:36ea: MOV [0x2df4],AX 
112a:36ed: MOV BX,word ptr [BP + 0xfe42] 
112a:36f1: SHL BX,0x1 
112a:36f3: INC BX 
112a:36f4: SHL BX,0x1 
112a:36f6: LEA AX,[BP + -0x42] 
112a:36f9: ADD BX,AX 
112a:36fb: MOV AX,word ptr SS:[BX] 
112a:36fe: MOV [0x2dfa],AX 
112a:3701: CMP word ptr [BP + -0x18],0x1 
112a:3705: JNZ 0x1000:49ae 
112a:3707: ADD word ptr [0x2df4],0x6 
112a:370c: JMP 0x1000:49c1 
112a:370e: CMP word ptr [BP + -0x16],0x2 
112a:3712: JL 0x1000:49c1 
112a:3714: MOV AX,word ptr [BP + -0x16] 
112a:3717: DEC AX 
112a:3718: MOV DX,0x1e 
112a:371b: MUL DX 
112a:371d: ADD word ptr [0x2dfa],AX 
112a:3721: CMP word ptr [BP + -0x12],0x7 
112a:3725: JZ 0x1000:49cd 
112a:3727: CMP word ptr [BP + -0x12],0x8 
112a:372b: JNZ 0x1000:4a02 
112a:372d: MOV BX,word ptr [0x426c] 
112a:3731: SHL BX,0x1 
112a:3733: CMP word ptr [BX + 0x3b2a],0x2 
112a:3738: JNZ 0x1000:4a02 
112a:373a: MOV BX,word ptr [0x426e] 
112a:373e: SHL BX,0x1 
112a:3740: CMP word ptr [BX + 0x3b2a],0x0 
112a:3745: JNZ 0x1000:4a02 
112a:3747: CMP word ptr [BP + 0xfe42],0x6 
112a:374c: JZ 0x1000:4a02 
112a:374e: CMP word ptr [BP + 0xfe42],0x7 
112a:3753: JZ 0x1000:4a02 
112a:3755: CMP word ptr [BP + 0xfe42],0x4 
112a:375a: JZ 0x1000:4a02 
112a:375c: MOV word ptr [0x2dfa],0x24 
112a:3762: MOV word ptr [BP + 0xfe3a],0x2 
112a:3768: INC word ptr [BP + 0xfe42] 
112a:376c: CMP word ptr [BP + 0xfe42],0xa 
112a:3771: JGE 0x1000:4a16 
112a:3773: JMP 0x1000:4821 
112a:3776: CMP word ptr [BP + 0xfe46],0x0 
112a:377b: JNZ 0x1000:4a39 
112a:377d: PUSH word ptr [0x5db6] 
112a:3781: PUSH word ptr [0x5db4] 
112a:3785: PUSH word ptr [BP + 0xfe3e] 
112a:3789: PUSH word ptr [BP + 0xfe3c] 
112a:378d: MOV AX,0x33 
112a:3790: PUSH AX 
112a:3791: CALLF 0x2000:0c43 
112a:3796: ADD SP,0xa 
112a:3799: CALLF 0x2000:5569 
112a:379e: CMP word ptr [BP + 0xfe3a],0x0 
112a:37a3: JNZ 0x1000:4a48 
112a:37a5: JMP 0x1000:46ed 
112a:37a8: PUSH CS 
112a:37a9: CALL 0x1000:12a6 
112a:37ac: XOR AX,AX 
112a:37ae: PUSH AX 
112a:37af: PUSH AX 
112a:37b0: CALLF 0x1000:07c1 
112a:37b5: ADD SP,0x4 
112a:37b8: MOV AX,0x1 
112a:37bb: MOV SP,BP 
112a:37bd: POP BP 
112a:37be: RETF 
