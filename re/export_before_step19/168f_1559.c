
void __cdecl16far FUN_168f_1559(int param_1,int param_2)

{
  int iStack_e;
  int iStack_c;
  int local_a;
  int local_8;
  int local_6;
  int local_4;
  
  iStack_c = 1;
  local_a = 0xa0;
  local_8 = 0xa0;
  local_6 = 0xbe;
  local_4 = 0xbe;
  iStack_e = 0;
  do {
    if (DAT_27c4_2dfc <= iStack_e) {
LAB_168f_160c:
      DAT_27c4_2e54 = (local_8 - local_a >> 1) + local_a;
      DAT_27c4_2e56 = (local_4 - local_6 >> 1) + local_6;
      DAT_27c4_2e5c = iStack_c;
      FUN_168f_0f68((undefined2 *)&DAT_27c4_2e54,0x27c4,iStack_c + -1);
      if (DAT_27c4_3d46 == 0) {
        if ((iStack_c == 1) || (iStack_c == 3)) {
          DAT_27c4_3d5c = 1;
        }
        else {
          FUN_24cb_000e(DAT_27c4_5e82,DAT_27c4_5e84,DAT_27c4_59f0,DAT_27c4_59f2);
          FUN_168f_0939();
          FUN_168f_1f2e();
          FUN_1b34_13e5();
          FUN_24cb_000e(DAT_27c4_59f0,DAT_27c4_59f2,DAT_27c4_5e82,DAT_27c4_5e84);
          if (iStack_c == 2) {
            FUN_1b34_0d47();
          }
          if (iStack_c == 4) {
            FUN_1b34_0d52();
          }
          FUN_1b34_1547();
        }
      }
      if (DAT_27c4_6084 == 0) {
        FUN_2073_000e(DAT_27c4_5e76,DAT_27c4_5e78,DAT_27c4_5e5e,DAT_27c4_5e60,DAT_27c4_2e06,0x100);
        FUN_1d54_0674(DAT_27c4_5e5e,DAT_27c4_5e60);
      }
      return;
    }
    if (((*(char *)(iStack_e * 8 + 0x3092) == param_1) &&
        (*(char *)(iStack_e * 8 + 0x3091) == param_2)) &&
       (iStack_c = *(int *)(*(char *)(iStack_e * 8 + 0x3090) * 2 + 0x4164),
       iStack_c == DAT_27c4_2e5c)) {
      FUN_168f_16ed(iStack_e,&local_a);
      goto LAB_168f_160c;
    }
    iStack_e = iStack_e + 1;
  } while( true );
}

