
void __cdecl16far FUN_168f_23cf(void)

{
  bool bVar1;
  
  bVar1 = 0xfffe < DAT_27c4_2e1a;
  DAT_27c4_2e1a = DAT_27c4_2e1a + 1;
  DAT_27c4_2e1c = DAT_27c4_2e1c + (uint)bVar1;
  DAT_27c4_3d48 = DAT_27c4_3d48 + 1;
  if (DAT_27c4_2df4 != DAT_27c4_2df2) {
    FUN_168f_1849();
  }
  if (DAT_27c4_2dfa != DAT_27c4_2df8) {
    FUN_168f_179a();
  }
  FUN_2004_0126();
  if (DAT_27c4_60e2 != 0) {
    FUN_1c9c_029b();
  }
  if (DAT_27c4_60da != 0) {
    FUN_1c9c_01f5();
  }
  FUN_168f_2100();
  FUN_18dd_254d();
  if (DAT_27c4_3d4a == 0) {
    FUN_1b34_15f4();
    FUN_168f_1438();
    FUN_168f_1e9e();
    FUN_168f_0939();
    FUN_168f_1f2e();
    FUN_1c9c_0130(0);
    FUN_1b34_13e5();
    if (DAT_27c4_0568 == '\0') {
      FUN_1b34_0caf();
    }
    if (DAT_27c4_0568 == '\x01') {
      if ((DAT_27c4_3d50 != 0) || (DAT_27c4_3d62 != '\0')) {
        FUN_1b34_0b52();
      }
      if (DAT_27c4_3d54 != 0) {
        FUN_1b34_0966();
      }
      FUN_1f04_0516();
    }
    if (DAT_27c4_0568 == '\x02') {
      if (DAT_27c4_3d62 != '\0') {
        FUN_1b34_0b52();
      }
      if (DAT_27c4_3d54 != 0) {
        FUN_1b34_0966();
      }
      FUN_1f04_0516();
    }
    if ((*(int *)(DAT_27c4_4278 * 2 + 0x3b2a) < 100) && (*(int *)(DAT_27c4_4276 * 2 + 0x3b2a) == 1))
    {
      FUN_112a_005a();
    }
    FUN_1b34_0003();
    FUN_1d54_0614();
    if (DAT_27c4_3d4a != 0) {
      DAT_27c4_3d4a = 0;
    }
    DAT_27c4_60e4 = 0;
    DAT_27c4_60da = 0;
    DAT_27c4_60e0 = 0;
    DAT_27c4_60e2 = 0;
  }
  return;
}

