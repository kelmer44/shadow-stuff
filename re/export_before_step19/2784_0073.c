
undefined1 __cdecl16far FUN_2784_0073(void)

{
  code *pcVar1;
  undefined1 extraout_DL;
  
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  return extraout_DL;
}

