
uint __cdecl16far FUN_1cc6_0572(undefined2 param_1,undefined2 param_2)

{
  char cVar1;
  int iStack_10;
  uint uStack_c;
  int local_a;
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  iStack_10 = 0x32fe;
  uStack_c = 0;
  do {
    if (0x13 < uStack_c) {
      return 0;
    }
    if (*(char *)(iStack_10 + 2) == '\x01') {
      local_a = *(int *)(iStack_10 + 4) + -8;
      iStack_8 = *(int *)(iStack_10 + 6) + -8;
      iStack_6 = *(int *)(iStack_10 + 4) + 8;
      iStack_4 = *(int *)(iStack_10 + 6) + 8;
      cVar1 = FUN_234a_000e(param_1,param_2,&local_a);
      if (cVar1 != '\0') {
        return uStack_c | 0x500;
      }
    }
    iStack_10 = iStack_10 + 8;
    uStack_c = uStack_c + 1;
  } while( true );
}

