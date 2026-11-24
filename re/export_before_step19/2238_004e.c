
undefined1 __cdecl16far FUN_2238_004e(void)

{
  code *pcVar1;
  undefined1 extraout_AH;
  
  pcVar1 = (code *)swi(0x67);
  (*pcVar1)();
  return extraout_AH;
}

