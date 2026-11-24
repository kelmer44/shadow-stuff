
undefined2 __cdecl16far FUN_2004_06db(void)

{
  code *pcVar1;
  undefined2 in_CX;
  undefined1 extraout_DH;
  undefined2 unaff_SI;
  
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  DAT_27c4_5e6a = (char)((uint)in_CX >> 8);
  DAT_27c4_5e8a = (char)in_CX;
  DAT_27c4_5e72 = extraout_DH;
  return unaff_SI;
}

