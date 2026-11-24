
undefined2 __cdecl16far FUN_18dd_022a(void)

{
  undefined2 uVar1;
  undefined1 *puVar2;
  int iVar3;
  undefined2 uVar4;
  
  uVar4 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  iVar3 = (int)DAT_27c4_5e86;
  uVar1 = *(undefined2 *)(iVar3 + 6);
  puVar2 = (undefined1 *)*(undefined2 *)(iVar3 + 4);
  *(int *)(iVar3 + 4) = *(int *)(iVar3 + 4) + 1;
  return CONCAT11((char)((uint)puVar2 >> 8),*puVar2);
}

