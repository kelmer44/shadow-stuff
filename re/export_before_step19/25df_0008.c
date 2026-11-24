
undefined2 FUN_25df_0008(undefined4 param_1)

{
  uint uVar1;
  undefined2 uVar2;
  int iVar3;
  
  uVar1 = (param_1._2_2_ - DAT_27c4_007b) + 0x40U >> 6;
  if (uVar1 == DAT_27c4_5afc) {
    uVar2 = 1;
    DAT_27c4_008b._0_2_ = (int)param_1;
    DAT_27c4_008b._2_2_ = param_1._2_2_;
  }
  else {
    uVar1 = uVar1 * 0x40;
    if (DAT_27c4_0091 < uVar1 + DAT_27c4_007b) {
      uVar1 = DAT_27c4_0091 - DAT_27c4_007b;
    }
    iVar3 = FUN_25f4_000a(DAT_27c4_007b,uVar1);
    if (iVar3 == -1) {
      DAT_27c4_5afc = uVar1 >> 6;
      DAT_27c4_008b._2_2_ = param_1._2_2_;
      uVar2 = 1;
      DAT_27c4_008b._0_2_ = (int)param_1;
    }
    else {
      DAT_27c4_0091 = DAT_27c4_007b + iVar3;
      DAT_27c4_008f = 0;
      uVar2 = 0;
    }
  }
  return uVar2;
}

