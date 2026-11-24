
void __cdecl16far FUN_18dd_204e(void)

{
  byte bVar1;
  int iVar2;
  undefined2 uVar3;
  undefined2 in_DX;
  
  FUN_18dd_027f();
  iVar2 = FUN_18dd_00ac((int)*(char *)((int)DAT_27c4_5e86 + 8));
  uVar3 = FUN_18dd_0242();
  *(undefined2 *)(iVar2 + 0x1e) = uVar3;
  bVar1 = FUN_18dd_022a();
  *(uint *)(iVar2 + 0x20) = (uint)bVar1;
  return;
}

