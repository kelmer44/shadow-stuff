
bool __cdecl16far FUN_14ce_044a(void)

{
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  iStack_4 = 0;
  for (iStack_8 = 1; iStack_8 < 5; iStack_8 = iStack_8 + 1) {
    for (iStack_6 = 1; iStack_6 < 5; iStack_6 = iStack_6 + 1) {
      if (*(int *)(iStack_8 * 0xc + 0xa34 + iStack_6 * 2) == (iStack_6 + -1) * 4 + iStack_8 + -1) {
        iStack_4 = iStack_4 + 1;
      }
    }
  }
  return iStack_4 == 0x10;
}

