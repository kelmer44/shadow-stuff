
void __cdecl16far FUN_168f_1438(void)

{
  undefined2 *puStack_8;
  int iStack_4;
  
  puStack_8 = (undefined2 *)&DAT_27c4_2e54;
  for (iStack_4 = 0; iStack_4 < 10; iStack_4 = iStack_4 + 1) {
    if (puStack_8[0xd] != 0) {
      FUN_168f_120d(puStack_8,0x27c4);
    }
    puStack_8 = puStack_8 + 0x1a;
  }
  FUN_168f_12f1(puStack_8,0x27c4);
  return;
}

