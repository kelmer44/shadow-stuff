1b34:159a: CALLF 0x2000:5559 
1b34:159f: PUSH CS 
1b34:15a0: CALL 0x1000:c887 
1b34:15a3: PUSH CS 
1b34:15a4: CALL 0x1000:c8a4 
1b34:15a7: PUSH word ptr [0x59f2] 
1b34:15ab: PUSH word ptr [0x59f0] 
1b34:15af: PUSH word ptr [0x5e84] 
1b34:15b3: PUSH word ptr [0x5e82] 
1b34:15b7: CALLF 0x2000:4cbe 
1b34:15bc: ADD SP,0x8 
1b34:15bf: PUSH CS 
1b34:15c0: CALL 0x1000:c844 
1b34:15c3: PUSH word ptr [0x5e84] 
1b34:15c7: PUSH word ptr [0x5e82] 
1b34:15cb: PUSH word ptr [0x59f2] 
1b34:15cf: PUSH word ptr [0x59f0] 
1b34:15d3: CALLF 0x2000:4cbe 
1b34:15d8: ADD SP,0x8 
1b34:15db: CMP word ptr [0x2e22],0x0 
1b34:15e0: JZ 0x1000:c927 
1b34:15e2: CALLF 0x2000:0239 
1b34:15e7: CMP word ptr [0x3d30],0x0 
1b34:15ec: JNZ 0x1000:c933 
1b34:15ee: CALLF 0x1000:706e 
1b34:15f3: RETF 
