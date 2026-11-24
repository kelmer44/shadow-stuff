
void __cdecl16far FUN_1b34_0563(int param_1,int param_2,int param_3,int param_4)

{
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  param_3 = (((param_3 - param_1) + 8) / 8) * 8 + param_1;
  param_4 = (((param_4 - param_2) + 8) / 8) * 8 + param_2;
  if (param_1 < 0) {
    param_3 = param_3 - param_1;
    param_1 = 0;
  }
  if (0x13f < param_3) {
    param_1 = param_1 - (param_3 + -0x13f);
    param_3 = 0x13f;
  }
  if (param_2 < 0) {
    param_4 = param_4 - param_2;
    param_2 = 0;
  }
  uStack_4 = param_2;
  if (199 < param_4) {
    param_2 = param_4 - param_2;
    param_4 = 199;
    uStack_4 = 199 - param_2;
    param_2 = uStack_4;
  }
  while (uStack_4 = uStack_4 + 8, uStack_6 = param_1, uStack_4 <= param_4 + -8) {
    while (uStack_6 = uStack_6 + 8, uStack_6 < param_3 + -8) {
      FUN_207c_0483(8,uStack_6,uStack_4,DAT_27c4_5e96,DAT_27c4_5e98);
    }
  }
  while (uStack_6 = uStack_6 + 8, uStack_6 < param_3 + -8) {
    FUN_207c_0483(3,uStack_6,param_2 + 8,DAT_27c4_5e96,DAT_27c4_5e98);
    FUN_207c_0483(4,uStack_6,param_4,DAT_27c4_5e96,DAT_27c4_5e98);
  }
  for (uStack_4 = param_2 + 0x10; uStack_4 < param_4; uStack_4 = uStack_4 + 8) {
    FUN_207c_0483(1,param_1,uStack_4,DAT_27c4_5e96,DAT_27c4_5e98);
    FUN_207c_0483(6,param_3 + -0x10,uStack_4,DAT_27c4_5e96,DAT_27c4_5e98);
  }
  FUN_207c_0483(0,param_1,param_2 + 8,DAT_27c4_5e96,DAT_27c4_5e98);
  FUN_207c_0483(5,param_3 + -0x10,param_2 + 8,DAT_27c4_5e96,DAT_27c4_5e98);
  FUN_207c_0483(2,param_1,param_4,DAT_27c4_5e96,DAT_27c4_5e98);
  FUN_207c_0483(7,param_3 + -0x10,param_4,DAT_27c4_5e96,DAT_27c4_5e98);
  return;
}

