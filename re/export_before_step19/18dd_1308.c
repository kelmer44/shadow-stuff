
void __cdecl16far FUN_18dd_1308(int param_1)

{
  byte *pbVar1;
  byte bVar2;
  int *piVar3;
  int iVar4;
  undefined2 in_DX;
  int iStack_6;
  uint uStack_4;
  
  FUN_18dd_027f();
  bVar2 = FUN_18dd_022a();
  uStack_4 = (uint)bVar2;
  piVar3 = (int *)FUN_18dd_00ac((int)*(char *)((int)DAT_27c4_5e86 + 8));
  piVar3[3] = 0;
  iStack_6 = *piVar3;
  if (param_1 == 0) {
    iStack_6 = uStack_4 << 1;
    uStack_4 = piVar3[1];
  }
  iVar4 = FUN_1cc6_0250((int)*(char *)((int)DAT_27c4_5e86 + 8),iStack_6,uStack_4);
  if (iVar4 != 0) {
    if (param_1 == 0) {
      piVar3[0x11] = piVar3[0x11] | 8;
    }
    else {
      piVar3[0x11] = piVar3[0x11] | 0x10;
    }
    pbVar1 = (byte *)((int)DAT_27c4_5e86 + 9);
    *pbVar1 = *pbVar1 | 1;
    DAT_27c4_60c6 = 1;
  }
  return;
}

