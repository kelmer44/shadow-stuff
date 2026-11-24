
void __cdecl16far FUN_18dd_2239(void)

{
  int *piVar1;
  byte *pbVar2;
  undefined2 uVar3;
  
  uVar3 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  if (*(int *)((int)DAT_27c4_5e86 + 10) != 0) {
    piVar1 = (int *)((int)DAT_27c4_5e86 + 10);
    *piVar1 = *piVar1 + -1;
  }
  uVar3 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  if (*(int *)((int)DAT_27c4_5e86 + 10) == 0) {
    pbVar2 = (byte *)((int)DAT_27c4_5e86 + 9);
    *pbVar2 = *pbVar2 & 0xfd;
  }
  else {
    DAT_27c4_60c6 = 1;
  }
  return;
}

