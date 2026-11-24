168f:1438: PUSH BP 
168f:1439: MOV BP,SP 
168f:143b: SUB SP,0x6 
168f:143e: MOV word ptr [BP + -0x4],DS 
168f:1441: MOV word ptr [BP + -0x6],0x2e54 
168f:1446: MOV word ptr [BP + -0x2],0x0 
168f:144b: JMP 0x1000:7d59 
168f:144d: LES BX,[BP + -0x6] 
168f:1450: CMP word ptr ES:[BX + 0x1a],0x0 
168f:1455: JZ 0x1000:7d52 
168f:1457: PUSH word ptr [BP + -0x4] 
168f:145a: PUSH BX 
168f:145b: PUSH CS 
168f:145c: CALL 0x1000:7afd 
168f:145f: ADD SP,0x4 
168f:1462: ADD word ptr [BP + -0x6],0x34 
168f:1466: INC word ptr [BP + -0x2] 
168f:1469: CMP word ptr [BP + -0x2],0xa 
168f:146d: JL 0x1000:7d3d 
168f:146f: PUSH word ptr [BP + -0x4] 
168f:1472: PUSH word ptr [BP + -0x6] 
168f:1475: PUSH CS 
168f:1476: CALL 0x1000:7be1 
168f:1479: ADD SP,0x4 
168f:147c: MOV SP,BP 
168f:147e: POP BP 
168f:147f: RETF 
