18dd:0532: PUSH BP 
18dd:0533: MOV BP,SP 
18dd:0535: SUB SP,0x8 
18dd:0538: PUSH CS 
18dd:0539: CALL 0x1000:904f 
18dd:053c: PUSH CS 
18dd:053d: CALL 0x1000:9154 
18dd:0540: MOV word ptr [BP + -0x8],AX 
18dd:0543: PUSH CS 
18dd:0544: CALL 0x1000:91e8 
18dd:0547: MOV word ptr [BP + -0x6],AX 
18dd:054a: PUSH word ptr [BP + -0x8] 
18dd:054d: PUSH CS 
18dd:054e: CALL 0x1000:90f3 
18dd:0551: INC SP 
18dd:0552: INC SP 
18dd:0553: MOV word ptr [BP + -0x2],DX 
18dd:0556: MOV word ptr [BP + -0x4],AX 
18dd:0559: MOV AX,word ptr [BP + -0x6] 
18dd:055c: LES BX,[BP + -0x4] 
18dd:055f: AND word ptr ES:[BX],AX 
18dd:0562: MOV SP,BP 
18dd:0564: POP BP 
18dd:0565: RETF 
