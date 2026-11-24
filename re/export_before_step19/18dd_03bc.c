
uint __cdecl16far FUN_18dd_03bc(void)

{
  undefined2 uVar1;
  char *pcVar2;
  byte *pbVar3;
  int iVar4;
  undefined2 uVar5;
  undefined2 uStack_4;
  
  uVar5 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  iVar4 = (int)DAT_27c4_5e86;
  uVar1 = *(undefined2 *)(iVar4 + 6);
  pcVar2 = (char *)*(undefined2 *)(iVar4 + 4);
  *(int *)(iVar4 + 4) = *(int *)(iVar4 + 4) + 1;
  iVar4 = (int)DAT_27c4_5e86;
  uVar5 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  if (*pcVar2 == '\f') {
    uVar1 = *(undefined2 *)(iVar4 + 6);
    pbVar3 = (byte *)*(undefined2 *)(iVar4 + 4);
    *(int *)(iVar4 + 4) = *(int *)(iVar4 + 4) + 1;
    uStack_4 = (uint)*pbVar3;
  }
  else {
    uStack_4 = *(uint *)*(undefined4 *)(iVar4 + 4);
    *(int *)(iVar4 + 4) = *(int *)(iVar4 + 4) + 2;
  }
  return uStack_4;
}

