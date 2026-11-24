1f04:01d4: CALLF 0x1000:fb8c 
1f04:01d9: MOV AL,0x0 
1f04:01db: MOV [0x3d2a],AL 
1f04:01de: MOV AH,0x0 
1f04:01e0: MOV [0x427e],AX 
1f04:01e3: CMP byte ptr [0x568],0x2 
1f04:01e8: JNZ 0x1000:f239 
1f04:01ea: CMP word ptr [0x3d62],0x0 
1f04:01ef: JNZ 0x1000:f239 
1f04:01f1: XOR AX,AX 
1f04:01f3: MOV [0x3d50],AX 
1f04:01f6: MOV [0x60c4],AX 
1f04:01f9: MOV byte ptr [0x4626],0x0 
1f04:01fe: MOV byte ptr [0x608a],0x0 
1f04:0203: RETF 
