
void __cdecl16far FUN_18dd_1a5e(void)

{
  byte bVar1;
  undefined1 uVar2;
  int iVar3;
  undefined4 uStack_6;
  
  FUN_18dd_027f();
  bVar1 = DAT_27c4_3542;
  iVar3 = (uint)DAT_27c4_3542 * 4;
  uStack_6 = (undefined1 *)CONCAT22(0x27c4,(undefined1 *)(iVar3 + 0x3544));
  uVar2 = FUN_18dd_022a();
  *uStack_6 = uVar2;
  uStack_6 = (undefined1 *)CONCAT22(0x27c4,(undefined1 *)(iVar3 + 0x3545));
  uVar2 = FUN_18dd_022a();
  *uStack_6 = uVar2;
  uStack_6 = (undefined1 *)CONCAT22(0x27c4,(undefined1 *)(iVar3 + 0x3546));
  uVar2 = FUN_18dd_022a();
  *uStack_6 = uVar2;
  uStack_6 = (undefined1 *)CONCAT22(0x27c4,(undefined1 *)(iVar3 + 0x3547));
  uVar2 = FUN_18dd_022a();
  *uStack_6 = uVar2;
  DAT_27c4_3542 = bVar1 + 1;
  return;
}

