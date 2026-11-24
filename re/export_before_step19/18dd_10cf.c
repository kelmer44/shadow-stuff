
void __cdecl16far FUN_18dd_10cf(void)

{
  int iVar1;
  undefined2 in_DX;
  undefined2 uVar2;
  
  FUN_18dd_027f();
  uVar2 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
  if (*(char *)((int)DAT_27c4_5e86 + 8) != '\0') {
    iVar1 = FUN_18dd_00ac((int)*(char *)((int)DAT_27c4_5e86 + 8));
    *(undefined2 *)(iVar1 + 0x1a) = 0;
    if (*(char *)(iVar1 + 0xb) != -1) {
      FUN_168f_0173(iVar1,in_DX);
    }
  }
  return;
}

