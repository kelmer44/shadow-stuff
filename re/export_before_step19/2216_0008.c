
undefined2 __cdecl16far FUN_2216_0008(void)

{
  code *pcVar1;
  
  DAT_27c4_512d = 0;
  pcVar1 = (code *)swi(0x2f);
  (*pcVar1)();
  return DAT_27c4_512d;
}

