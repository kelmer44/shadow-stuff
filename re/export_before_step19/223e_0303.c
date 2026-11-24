
void __cdecl16far FUN_223e_0303(void)

{
  code *pcVar1;
  undefined2 in_BX;
  undefined2 unaff_ES;
  
  FUN_236a_0158(0x374,0x223e,0x27c4);
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  pcVar1 = (code *)swi(0x21);
  uRam0002010e = in_BX;
  uRam00020110 = unaff_ES;
  (*pcVar1)();
  return;
}

