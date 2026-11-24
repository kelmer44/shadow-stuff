
void __cdecl16far FUN_18dd_1597(void)

{
  int *piVar1;
  byte bVar2;
  int iVar3;
  undefined2 uVar4;
  
  FUN_18dd_027f();
  uVar4 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  iVar3 = (int)DAT_27c4_5e86;
  bVar2 = *(byte *)((int)*(undefined4 *)(iVar3 + 4) + 2);
  *(int *)(iVar3 + 0xc) = *(int *)(iVar3 + 0xc) + 1;
  if (*(uint *)(iVar3 + 0xc) < (uint)bVar2) {
    FUN_18dd_0288();
  }
  else {
    uVar4 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
    iVar3 = (int)DAT_27c4_5e86;
    *(undefined2 *)(iVar3 + 0xc) = 0;
    piVar1 = (int *)(iVar3 + 4);
    *piVar1 = *piVar1 + 3;
  }
  return;
}

