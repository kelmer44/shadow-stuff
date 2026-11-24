
undefined2 __cdecl16far FUN_168f_0089(char param_1)

{
  undefined2 *puStack_8;
  int iStack_4;
  
  puStack_8 = (undefined2 *)&DAT_27c4_2e54;
  iStack_4 = 0;
  while( true ) {
    if (10 < iStack_4) {
      return 0;
    }
    if ((*(char *)((int)puStack_8 + 0xb) == param_1) && (puStack_8[0xd] != 0)) break;
    puStack_8 = puStack_8 + 0x1a;
    iStack_4 = iStack_4 + 1;
  }
  return 1;
}

