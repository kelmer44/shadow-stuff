
void __cdecl16far FUN_168f_1f2e(void)

{
  undefined2 *puStack_8;
  int iStack_4;
  
  puStack_8 = (undefined2 *)&DAT_27c4_2e54;
  for (iStack_4 = 0; iStack_4 < 0xb; iStack_4 = iStack_4 + 1) {
    if ((puStack_8[0xd] != 0) && (*(char *)(puStack_8 + 0x19) != '\0')) {
      FUN_168f_08c6(puStack_8[1],iStack_4);
    }
    puStack_8 = puStack_8 + 0x1a;
  }
  return;
}

