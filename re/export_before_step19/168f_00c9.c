
void __cdecl16far FUN_168f_00c9(char param_1)

{
  undefined2 uStack_8;
  undefined2 uStack_4;
  
  uStack_8 = 0x2e88;
  for (uStack_4 = 1; uStack_4 < 0xb; uStack_4 = uStack_4 + 1) {
    if (*(char *)(uStack_8 + 0xb) == param_1) {
      *(undefined1 *)(uStack_8 + 0xb) = 0xff;
      *(undefined2 *)(uStack_8 + 0x1a) = 0;
    }
    uStack_8 = uStack_8 + 0x34;
  }
  return;
}

