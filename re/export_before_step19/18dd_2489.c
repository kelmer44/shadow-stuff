
void __cdecl16far FUN_18dd_2489(int param_1)

{
  undefined2 *puVar1;
  
  DAT_27c4_5eea = param_1;
  param_1 = param_1 * 0x16;
  DAT_27c4_5e86._0_2_ = param_1 + 0x3110;
  DAT_27c4_5e86._2_2_ = 0x27c4;
  DAT_27c4_60c6 = 0;
  if ((((undefined1 *)&DAT_27c4_3119)[param_1] & 0x20) == 0) {
    if ((((undefined1 *)&DAT_27c4_3119)[param_1] & 8) != 0) {
      FUN_18dd_20c8();
    }
    if ((*(byte *)((int)DAT_27c4_5e86 + 9) & 2) != 0) {
      FUN_18dd_2239();
    }
    if ((*(byte *)((int)DAT_27c4_5e86 + 9) & 1) != 0) {
      FUN_18dd_21cc();
    }
    if ((*(byte *)((int)DAT_27c4_5e86 + 9) & 4) != 0) {
      FUN_18dd_218b();
    }
    if ((*(byte *)((int)DAT_27c4_5e86 + 9) & 0x10) != 0) {
      FUN_18dd_22f5();
    }
    if ((*(byte *)((int)DAT_27c4_5e86 + 9) & 0x40) != 0) {
      FUN_18dd_2261();
    }
    while (DAT_27c4_60c6 == 0) {
      if (*(byte *)*(undefined4 *)((int)DAT_27c4_5e86 + 4) < 0x68) {
        puVar1 = (undefined2 *)((uint)*(byte *)*(undefined4 *)((int)DAT_27c4_5e86 + 4) * 4 + 0x43b8)
        ;
        (*(code *)*puVar1)(0x18dd);
      }
    }
  }
  return;
}

