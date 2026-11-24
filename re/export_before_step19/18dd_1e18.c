
void __cdecl16far FUN_18dd_1e18(undefined2 param_1,undefined2 param_2,int param_3)

{
  byte *pbVar1;
  int iVar2;
  undefined2 in_DX;
  
  iVar2 = FUN_18dd_00ac(param_1);
  FUN_18dd_1d49(param_1,param_2,*(undefined1 *)(iVar2 + 0x1c));
  if (param_3 == 0xff) {
    DAT_27c4_3d34 = 0xffff;
  }
  else {
    DAT_27c4_3d34 = *(undefined2 *)(iVar2 + 0xc);
    DAT_27c4_60e6 = (int)*(char *)(iVar2 + 0x14);
    DAT_27c4_60d6 = *(undefined2 *)(iVar2 + 0xe);
    FUN_168f_0f68(iVar2,in_DX,param_3);
    *(undefined2 *)(iVar2 + 6) = 2;
  }
  pbVar1 = (byte *)((int)DAT_27c4_5e86 + 9);
  *pbVar1 = *pbVar1 | 0x40;
  DAT_27c4_60c6 = 1;
  return;
}

