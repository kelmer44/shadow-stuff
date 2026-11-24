
void __cdecl16far FUN_168f_1fc8(void)

{
  int iVar1;
  
  if (((DAT_27c4_5a06 == '\x1c') || ((DAT_27c4_5a0c & 2) != 0)) && (DAT_27c4_3d56 != -1)) {
    if (DAT_27c4_0568 == '\x01') {
      FUN_18dd_1e18(0,((undefined2 *)&DAT_27c4_5e9a)[DAT_27c4_3d56 * 5],
                    (int)((undefined2 *)&DAT_27c4_5e9a)[DAT_27c4_3d56 * 5] >> 0xf,0xffff);
      while( true ) {
        iVar1 = FUN_1fb1_00b5();
        if (iVar1 == 0) break;
        FUN_1f04_0516();
      }
    }
    DAT_27c4_3d54 = 0;
    do {
    } while (DAT_27c4_5a06 != '\0');
    do {
    } while (DAT_27c4_5a0c != 0);
  }
  return;
}

