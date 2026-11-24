
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1f04_0428(int param_1)

{
  int iVar1;
  int *piVar2;
  undefined2 uVar3;
  
  FUN_1fb1_007c();
  uVar3 = (undefined2)((ulong)_DAT_27c4_60a8 >> 0x10);
  piVar2 = (int *)((int)_DAT_27c4_60a8 + param_1 * 4);
  iVar1 = piVar2[1];
  DAT_27c4_629e = *piVar2;
  if (DAT_27c4_629e == 0 && iVar1 == 0) {
    FUN_112a_00c0((char *)s_No_Sample_for_the_following_Text_27c4_4642,0x27c4);
    uVar3 = FUN_23ce_0008(param_1);
    FUN_112a_00c0(uVar3,iVar1);
    FUN_1f04_01d4();
  }
  else {
    FUN_2315_0006(DAT_27c4_427a,DAT_27c4_427c,DAT_27c4_629e,iVar1,0xffff,0xffff);
    DAT_27c4_3d50 = 1;
    DAT_27c4_4626 = 1;
    DAT_27c4_3d2a = 0;
    DAT_27c4_427e = 0;
    DAT_27c4_4628 = 0;
    DAT_27c4_608a = 0;
    FUN_1f04_0204();
  }
  return;
}

