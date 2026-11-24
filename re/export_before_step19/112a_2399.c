
void __cdecl16far FUN_112a_2399(int param_1)

{
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  FUN_112a_001c();
  if (param_1 == 0) {
    for (uStack_6 = 0x31; 0x26 < uStack_6; uStack_6 = uStack_6 + -1) {
      FUN_207c_0483(0x1e,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
      FUN_207c_0483(uStack_6,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
      FUN_2546_0109();
      for (uStack_4 = 0; uStack_4 < 0x32; uStack_4 = uStack_4 + 1) {
      }
    }
  }
  else {
    for (uStack_6 = 0x26; uStack_6 < 0x31; uStack_6 = uStack_6 + 1) {
      FUN_207c_0483(0x1e,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
      FUN_207c_0483(uStack_6,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
      FUN_2546_0109();
      for (uStack_4 = 0; uStack_4 < 0x32; uStack_4 = uStack_4 + 1) {
      }
    }
  }
  FUN_112a_001c();
  return;
}

