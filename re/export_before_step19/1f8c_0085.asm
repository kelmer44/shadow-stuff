1f8c:0085: PUSH BP 
1f8c:0086: MOV BP,SP 
1f8c:0088: SUB SP,0x2 
1f8c:008b: LES BX,[BP + 0x6] 
1f8c:008e: ADD BX,word ptr [0x62a6] 
1f8c:0092: MOV AL,byte ptr ES:[BX] 
1f8c:0095: MOV byte ptr [BP + -0x1],AL 
1f8c:0098: MOV AL,byte ptr [BP + -0x1] 
1f8c:009b: MOV SP,BP 
1f8c:009d: POP BP 
1f8c:009e: RETF 
