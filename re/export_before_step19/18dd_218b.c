
void __cdecl16far FUN_18dd_218b(void)

{
  byte *pbVar1;
  int iVar2;
  undefined2 in_DX;
  
  iVar2 = FUN_18dd_00ac((int)*(char *)((int)DAT_27c4_5e86 + 8));
  if (*(int *)(iVar2 + 0xe) == *(int *)(iVar2 + 0x12) + -1) {
    pbVar1 = (byte *)((int)DAT_27c4_5e86 + 9);
    *pbVar1 = *pbVar1 & 0xfb;
  }
  else {
    DAT_27c4_60c6 = 1;
  }
  return;
}

