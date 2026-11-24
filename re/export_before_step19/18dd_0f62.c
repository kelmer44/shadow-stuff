
int __cdecl16far FUN_18dd_0f62(void)

{
  int iStack_8;
  int iStack_4;
  
  iStack_8 = 0x32fe;
  iStack_4 = 0;
  while( true ) {
    if (0x13 < iStack_4) {
      return 0;
    }
    if (*(char *)(iStack_8 + 2) == '\0') break;
    iStack_8 = iStack_8 + 8;
    iStack_4 = iStack_4 + 1;
  }
  return iStack_8;
}

