
void __cdecl16far FUN_168f_1e9e(void)

{
  undefined2 uVar1;
  undefined2 *puStack_a;
  int iStack_6;
  
  puStack_a = (undefined2 *)&DAT_27c4_2e54;
  for (iStack_6 = 0; iStack_6 < 0xb; iStack_6 = iStack_6 + 1) {
    if (puStack_a[0xd] != 0) {
      uVar1 = FUN_168f_19d5(iStack_6);
      if ((puStack_a[0x11] & 3) != 0) {
        FUN_168f_1de3(puStack_a,0x27c4,iStack_6,uVar1);
      }
    }
    puStack_a = puStack_a + 0x1a;
  }
  return;
}

