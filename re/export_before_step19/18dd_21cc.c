
void __cdecl16far FUN_18dd_21cc(void)

{
  byte *pbVar1;
  int iVar2;
  undefined2 in_DX;
  
  iVar2 = FUN_18dd_00ac((int)*(char *)((int)DAT_27c4_5e86 + 8));
  if (((*(uint *)(iVar2 + 0x22) & 3) == 0) || (*(int *)(iVar2 + 0x1a) == 0)) {
    pbVar1 = (byte *)((int)DAT_27c4_5e86 + 9);
    *pbVar1 = *pbVar1 & 0xfe;
    FUN_168f_0f68(iVar2,in_DX,0);
  }
  else {
    DAT_27c4_60c6 = 1;
  }
  if (DAT_27c4_3d44 != 0) {
    FUN_18dd_0323(8);
  }
  return;
}

