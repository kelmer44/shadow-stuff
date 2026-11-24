
void __cdecl16far FUN_1b34_0003(void)

{
  if (DAT_27c4_3d58 == 1) {
    DAT_27c4_60ac = DAT_27c4_60ac + -1;
    if (DAT_27c4_60ac < 1) {
      DAT_27c4_3d58 = 0;
    }
    else {
      FUN_1d54_02f1();
    }
  }
  if (DAT_27c4_3d42 != 0) {
    FUN_1d54_04a4();
  }
  if (DAT_27c4_60d8 != 0) {
    FUN_1d54_05e6();
  }
  if (DAT_27c4_3d3e != 0) {
    DAT_27c4_3d3e = 0;
    FUN_1b34_10b9();
  }
  if (((DAT_27c4_2df2 == 9) && (DAT_27c4_2df8 == 0)) && (DAT_27c4_0566 == 0)) {
    FUN_2699_000f(DAT_27c4_5e76,DAT_27c4_5e78,DAT_27c4_5d96,DAT_27c4_5d98,0x300);
    FUN_2699_000f(DAT_27c4_5d92,DAT_27c4_5d94,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
    FUN_2699_000f(DAT_27c4_5d92,DAT_27c4_5d94,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
    FUN_2546_00f9();
    FUN_2546_0109();
    FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
    DAT_27c4_0566 = 3;
  }
  if (((DAT_27c4_2df2 == 9) && (DAT_27c4_2df8 == 1)) && (DAT_27c4_0566 == 3)) {
    FUN_2699_000f(DAT_27c4_5d9e,DAT_27c4_5da0,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
    FUN_2699_000f(DAT_27c4_5d9e,DAT_27c4_5da0,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
    FUN_2546_00f9();
    FUN_2546_0109();
    FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
    DAT_27c4_0566 = 2;
  }
  if (((DAT_27c4_2df2 == 5) && (DAT_27c4_2df8 == 0)) &&
     ((DAT_27c4_0566 == 2 || (DAT_27c4_0566 == 3)))) {
    FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
    FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
    FUN_2546_00f9();
    FUN_2546_0109();
    FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
    DAT_27c4_0566 = 0;
  }
  if (((DAT_27c4_2df2 == 0) && (DAT_27c4_2df8 == 0)) && (DAT_27c4_0566 != 0)) {
    FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
    FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
    FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
    DAT_27c4_0566 = 0;
  }
  if (((DAT_27c4_3d5c == 1) && (DAT_27c4_3d46 == 0)) && (DAT_27c4_6084 == 0)) {
    FUN_1062_01a1(0,0x40);
    FUN_2004_0190();
    FUN_1062_01a1(0,0);
  }
  FUN_168f_0000();
  if (DAT_27c4_6084 == 1) {
    FUN_1062_01a1(0,0x40);
    FUN_18dd_0942();
  }
  else if (DAT_27c4_6084 == 2) {
    FUN_1062_01a1(0,0x40);
    FUN_18dd_0a75();
  }
  else {
    if (DAT_27c4_3d46 == 0) {
      FUN_2546_0109();
      return;
    }
    if (DAT_27c4_3d46 == 1) {
      FUN_1062_01a1(0,0x40);
      FUN_2004_0322(DAT_27c4_2e1e,DAT_27c4_2e20);
    }
    else if (DAT_27c4_3d46 == 2) {
      FUN_1062_01a1(0,0x40);
      FUN_2004_02a9(DAT_27c4_2e1e,DAT_27c4_2e20);
    }
    else {
      if (DAT_27c4_3d46 != 3) {
        return;
      }
      FUN_1062_01a1(0,0x40);
      FUN_2004_0236(DAT_27c4_2e1e,DAT_27c4_2e20);
    }
  }
  FUN_1062_01a1(0,0);
  return;
}

