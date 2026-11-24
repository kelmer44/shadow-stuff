
undefined2 __cdecl16far FUN_234f_0033(void)

{
  code *pcVar1;
  undefined2 uVar2;
  
  if (DAT_1fc3_03d0 != '\0') {
    pcVar1 = (code *)swi(0xf0);
    uVar2 = (*pcVar1)();
    return uVar2;
  }
  return 0xffff;
}

