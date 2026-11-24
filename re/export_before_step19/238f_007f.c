
undefined2 __cdecl16far FUN_238f_007f(undefined2 param_1,undefined2 param_2,undefined4 param_3)

{
  code *pcVar1;
  bool bVar2;
  
  if (((int)param_3 != -1) || ((int)((ulong)param_3 >> 0x10) != -1)) {
    bVar2 = false;
    pcVar1 = (code *)swi(0x21);
    (*pcVar1)();
    if (!bVar2) {
      return 0xffff;
    }
  }
  return 0;
}

