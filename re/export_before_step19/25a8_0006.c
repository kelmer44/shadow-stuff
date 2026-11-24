
void __cdecl16far FUN_25a8_0006(undefined2 param_1)

{
  int iVar1;
  undefined2 *puVar2;
  
  while (iVar1 = DAT_27c4_5aee + -1, DAT_27c4_5aee != 0) {
    puVar2 = (undefined2 *)(iVar1 * 4 + 0x6306);
    DAT_27c4_5aee = iVar1;
    (*(code *)*puVar2)(0x25a8);
  }
  DAT_27c4_5aee = iVar1;
  (*DAT_27c4_5ae0)(0x25a8);
  (*DAT_27c4_5ae4)(0x25a8);
  (*DAT_27c4_5ae8)(0x25a8);
  FUN_1000_010d(0x25a8,param_1);
  return;
}

