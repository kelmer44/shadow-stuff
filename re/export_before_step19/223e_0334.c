
void __cdecl16far FUN_223e_0334(void)

{
  code *pcVar1;
  
  if ((*pcRam000000cc != -0x31) &&
     ((char *)pcRam000000cc != (char *)0x0 || (int)((ulong)pcRam000000cc >> 0x10) != 0)) {
    pcVar1 = (code *)swi(0x33);
    (*pcVar1)();
    FUN_236a_0158(999,0x223e);
  }
  FUN_223e_0303();
  return;
}

