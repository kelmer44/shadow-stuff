
void __cdecl16far FUN_1617_0103(undefined2 param_1,undefined2 param_2,undefined2 param_3)

{
  char *pcVar1;
  int iVar2;
  int iVar3;
  undefined2 in_DX;
  undefined2 uVar4;
  undefined4 uStack_16;
  int iStack_12;
  uint uStack_e;
  int iStack_c;
  
  iStack_12 = 0;
  uStack_e = 0;
  FUN_1613_0043();
  pcVar1 = (char *)FUN_1617_00b7(param_1,param_2,param_3);
  uStack_16 = (char *)CONCAT22(in_DX,pcVar1);
  do {
    iVar2 = FUN_2529_018e((char *)uStack_16,uStack_16._2_2_);
    if (iStack_12 < iVar2) {
      iStack_12 = iVar2;
    }
    while (uVar4 = (undefined2)((ulong)uStack_16 >> 0x10), *uStack_16 != '\0') {
      uStack_16 = (char *)CONCAT22(uVar4,(char *)uStack_16 + 1);
    }
    uStack_16._0_2_ = (char *)uStack_16 + 1;
    uStack_16 = (char *)CONCAT22(uVar4,(char *)uStack_16);
    uStack_e = uStack_e + 1;
  } while (*(char *)uStack_16 != '*');
  iVar2 = (0x140 - (iStack_12 + 10)) / 2;
  iVar3 = (int)(200 - (uStack_e * 10 + 10)) / 2;
  uVar4 = (undefined2)((ulong)uStack_e * 10 >> 0x10);
  FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6,DAT_27c4_59f0,DAT_27c4_59f2);
  FUN_1617_0037(iVar2,iVar3,iVar2 + iStack_12 + 0xf,(int)((ulong)uStack_e * 10) + iVar3 + 10);
  pcVar1 = (char *)FUN_1617_00b7(param_1,param_2,param_3);
  uStack_16 = (char *)CONCAT22(uVar4,pcVar1);
  for (iStack_c = 1; iStack_c <= (int)uStack_e; iStack_c = iStack_c + 1) {
    FUN_1b34_0324(0xf0);
    iVar2 = FUN_2529_018e((char *)uStack_16,uStack_16._2_2_);
    FUN_2529_0014((0x140U - iVar2 >> 1) + 5,(iStack_c + -1) * 10 + iVar3 + 5,DAT_27c4_59f0,
                  DAT_27c4_59f2,(char *)uStack_16,uStack_16._2_2_);
    while (*uStack_16 != '\0') {
      uStack_16 = (char *)CONCAT22(uStack_16._2_2_,(char *)uStack_16 + 1);
    }
    uStack_16 = (char *)CONCAT22(uStack_16._2_2_,(char *)uStack_16 + 1);
  }
  FUN_2546_0109();
  FUN_1613_002a();
  return;
}

