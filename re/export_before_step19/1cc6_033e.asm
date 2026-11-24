1cc6:033e: PUSH BP 
1cc6:033f: MOV BP,SP 
1cc6:0341: SUB SP,0xe 
1cc6:0344: MOV word ptr [BP + -0xe],0x0 
1cc6:0349: LES BX,[BP + 0x6] 
1cc6:034c: MOV AX,word ptr ES:[BX] 
1cc6:034f: MOV word ptr [BP + -0xc],AX 
1cc6:0352: MOV AX,word ptr ES:[BX + 0x2] 
1cc6:0356: MOV word ptr [BP + -0xa],AX 
1cc6:0359: MOV AX,word ptr ES:[BX + 0x4] 
1cc6:035d: MOV word ptr [BP + -0x8],AX 
1cc6:0360: MOV AX,word ptr ES:[BX + 0x6] 
1cc6:0364: MOV word ptr [BP + -0x6],AX 
1cc6:0367: CMP word ptr [BP + -0xc],0x0 
1cc6:036b: JGE 0x1000:cfd2 
1cc6:036d: MOV word ptr [BP + -0xc],0x0 
1cc6:0372: CMP word ptr [BP + -0x8],0x13f 
1cc6:0377: JLE 0x1000:cfde 
1cc6:0379: MOV word ptr [BP + -0x8],0x13f 
1cc6:037e: MOV BX,word ptr [BP + -0xc] 
1cc6:0381: MOV AL,byte ptr [BX + 0x339e] 
1cc6:0385: MOV AH,0x0 
1cc6:0387: MOV word ptr [BP + -0x4],AX 
1cc6:038a: MOV BX,word ptr [BP + -0x8] 
1cc6:038d: MOV AL,byte ptr [BX + 0x339e] 
1cc6:0391: MOV AH,0x0 
1cc6:0393: MOV word ptr [BP + -0x2],AX 
1cc6:0396: MOV AX,word ptr [BP + 0xa] 
1cc6:0399: CMP AX,0x1 
1cc6:039c: JZ 0x1000:d030 
1cc6:039e: CMP AX,0x2 
1cc6:03a1: JZ 0x1000:d00a 
1cc6:03a3: CMP AX,0x4 
1cc6:03a6: JZ 0x1000:d020 
1cc6:03a8: JMP 0x1000:d03d 
1cc6:03aa: MOV AX,word ptr [BP + -0x2] 
1cc6:03ad: CMP AX,word ptr [BP + -0xa] 
1cc6:03b0: JGE 0x1000:d019 
1cc6:03b2: CMP word ptr [BP + -0x8],0x13f 
1cc6:03b7: JNZ 0x1000:d03d 
1cc6:03b9: MOV word ptr [BP + -0xe],0x1 
1cc6:03be: JMP 0x1000:d03d 
1cc6:03c0: MOV AX,word ptr [BP + -0x4] 
1cc6:03c3: CMP AX,word ptr [BP + -0xa] 
1cc6:03c6: JGE 0x1000:d019 
1cc6:03c8: CMP word ptr [BP + -0xc],0x0 
1cc6:03cc: JNZ 0x1000:d03d 
1cc6:03ce: JMP 0x1000:d019 
1cc6:03d0: MOV AX,word ptr [BP + -0xa] 
1cc6:03d3: CMP AX,word ptr [BP + -0x4] 
1cc6:03d6: JLE 0x1000:d019 
1cc6:03d8: CMP AX,word ptr [BP + -0x2] 
1cc6:03db: JLE 0x1000:d019 
1cc6:03dd: CMP word ptr [BP + -0x6],0xc7 
1cc6:03e2: JLE 0x1000:d049 
1cc6:03e4: MOV word ptr [BP + -0xe],0x2 
1cc6:03e9: MOV AX,word ptr [BP + -0xe] 
1cc6:03ec: MOV CL,0x8 
1cc6:03ee: SHL AX,CL 
1cc6:03f0: MOV SP,BP 
1cc6:03f2: POP BP 
1cc6:03f3: RETF 
