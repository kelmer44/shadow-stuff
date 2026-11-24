
int __cdecl16far FUN_168f_038b(void)

{
  int iStack_8;
  int iStack_4;
  
  iStack_8 = 0x3286;
  iStack_4 = 0;
  while( true ) {
    if (0x13 < iStack_4) {
      return -1;
    }
    if (*(int *)(iStack_8 + 2) == 0 && *(int *)(iStack_8 + 4) == 0) break;
    iStack_8 = iStack_8 + 6;
    iStack_4 = iStack_4 + 1;
  }
  return iStack_4;
}

