
void __cdecl16far FUN_168f_179a(void)

{
  FUN_1062_01a1(0,0x40);
  if ((DAT_27c4_2e76 == 0) ||
     (((DAT_27c4_2e5c != 2 || (0x13e < DAT_27c4_2e54)) &&
      ((DAT_27c4_2e5c != 4 || (DAT_27c4_2e54 < 1)))))) {
    FUN_168f_0c7b();
    DAT_27c4_2df6 = DAT_27c4_2df8;
    DAT_27c4_2df8 = DAT_27c4_2dfa;
    DAT_27c4_2df0 = DAT_27c4_2df2;
    DAT_27c4_2df2 = DAT_27c4_2df4;
    FUN_168f_11f2((undefined2 *)&DAT_27c4_2e54,0x27c4);
    DAT_27c4_2e86 = 1;
    DAT_27c4_2e6b = 0;
    DAT_27c4_2e6d = 0;
    DAT_27c4_2e80 = 0;
    DAT_27c4_2e84 = 0;
    DAT_27c4_2e82 = 0x13f;
    DAT_27c4_2e85 = 199;
    DAT_27c4_3d2e = 0;
    FUN_18dd_01f5();
    FUN_168f_1559(DAT_27c4_2df6,DAT_27c4_2df0);
    FUN_1062_01a1(0,0);
  }
  else {
    DAT_27c4_2e56 = DAT_27c4_2e7a;
  }
  return;
}

