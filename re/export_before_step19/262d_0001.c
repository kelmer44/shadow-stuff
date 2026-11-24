
bool __cdecl16far FUN_262d_0001(void)

{
  code *pcVar1;
  int extraout_DX;
  undefined1 in_CF;
  
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  return !(bool)in_CF && extraout_DX < 0;
}

