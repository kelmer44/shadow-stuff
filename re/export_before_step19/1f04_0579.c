
void __cdecl16far FUN_1f04_0579(void)

{
  int iStack_4;
  
  DAT_27c4_463e = DAT_27c4_463e + DAT_27c4_4640;
  if (DAT_27c4_463e == 0x5e) {
    DAT_27c4_4640 = -1;
  }
  if (DAT_27c4_463e == 0x52) {
    DAT_27c4_4640 = 1;
  }
  if (-1 < DAT_27c4_60b6) {
    FUN_1f04_0428(DAT_27c4_60b6);
  }
  DAT_27c4_60b6 = 0xffff;
  DAT_27c4_4639 = 'A';
  DAT_27c4_5e58 = 8;
  DAT_27c4_5e5a = 0x10;
  for (iStack_4 = 0; iStack_4 < DAT_27c4_5e66; iStack_4 = iStack_4 + 1) {
    FUN_24ff_002a(DAT_27c4_5e58 + -2,iStack_4 * 0x10 + DAT_27c4_5e5a + -10,DAT_27c4_5e58 + 10,
                  iStack_4 * 0x10 + DAT_27c4_5e5a + 2,0x54);
    *(int *)(iStack_4 * 10 + 0x4368) = DAT_27c4_5e58 + -2;
    *(int *)(iStack_4 * 10 + 0x436a) = iStack_4 * 0x10 + DAT_27c4_5e5a + -10;
    *(int *)(iStack_4 * 10 + 0x436c) = DAT_27c4_5e58 + 10;
    *(int *)(iStack_4 * 10 + 0x436e) = iStack_4 * 0x10 + DAT_27c4_5e5a + 2;
    *(int *)(iStack_4 * 10 + 0x4370) = iStack_4;
    if (iStack_4 == DAT_27c4_3d56) {
      FUN_2524_000e(DAT_27c4_5e58 + -3,iStack_4 * 0x10 + DAT_27c4_5e5a + -0xb,DAT_27c4_5e58 + 0xb,
                    iStack_4 * 0x10 + DAT_27c4_5e5a + 3,DAT_27c4_463e);
    }
    else {
      FUN_2524_000e(DAT_27c4_5e58 + -3,iStack_4 * 0x10 + DAT_27c4_5e5a + -0xb,DAT_27c4_5e58 + 0xb,
                    iStack_4 * 0x10 + DAT_27c4_5e5a + 3,0x58);
    }
    FUN_1b34_0324(0x5e);
    FUN_2529_0014(DAT_27c4_5e58,iStack_4 * 0x10 + DAT_27c4_5e5a + -8,DAT_27c4_59f0,DAT_27c4_59f2,
                  (undefined1 *)&DAT_27c4_4639,0x27c4);
    DAT_27c4_4639 = DAT_27c4_4639 + '\x01';
  }
  if (DAT_27c4_3d56 != DAT_27c4_463c) {
    if (DAT_27c4_3d56 != -1) {
      FUN_1f04_0428(((undefined2 *)&DAT_27c4_5e9a)[DAT_27c4_3d56 * 5]);
    }
    DAT_27c4_463c = DAT_27c4_3d56;
  }
  return;
}

