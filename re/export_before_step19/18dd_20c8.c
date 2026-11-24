
void __cdecl16far FUN_18dd_20c8(void)

{
  byte *pbVar1;
  int iVar2;
  undefined2 uVar3;
  
  iVar2 = *(int *)((int)DAT_27c4_5e86 + 10) * 0x16;
  if (((((undefined1 *)&DAT_27c4_3119)[iVar2] & 8) == 0) ||
     (*(int *)(iVar2 + 0x311a) != DAT_27c4_5eea)) {
    DAT_27c4_60c6 = 1;
  }
  else {
    ((undefined1 *)&DAT_27c4_3119)[iVar2] = ((undefined1 *)&DAT_27c4_3119)[iVar2] & 0xf7;
    *(undefined2 *)(iVar2 + 0x311a) = 0;
    uVar3 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
    iVar2 = (int)DAT_27c4_5e86;
    pbVar1 = (byte *)(iVar2 + 9);
    *pbVar1 = *pbVar1 & 0xf7;
    *(undefined2 *)(iVar2 + 10) = 0;
  }
  return;
}

