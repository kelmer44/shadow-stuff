
undefined2 __cdecl16far FUN_238f_0067(void)

{
  code *pcVar1;
  undefined1 in_CF;
  
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  if (!(bool)in_CF) {
    return 0xffff;
  }
  return 0;
}

