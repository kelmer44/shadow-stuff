
void __cdecl16far FUN_18dd_22f5(void)

{
  byte *pbVar1;
  undefined2 uVar2;
  int iVar3;
  undefined2 uVar4;
  
  if (DAT_27c4_3d54 == 0) {
    pbVar1 = (byte *)((int)DAT_27c4_5e86 + 9);
    *pbVar1 = *pbVar1 & 0xef;
    uVar2 = *(undefined2 *)(DAT_27c4_3d56 * 10 + 0x5ea0);
    uVar4 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
    iVar3 = (int)DAT_27c4_5e86;
    *(undefined2 *)(iVar3 + 6) = *(undefined2 *)(DAT_27c4_3d56 * 10 + 0x5ea2);
    *(undefined2 *)(iVar3 + 4) = uVar2;
    FUN_18dd_0288();
  }
  else {
    DAT_27c4_60c6 = 1;
  }
  return;
}

