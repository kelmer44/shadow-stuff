
void __cdecl16far FUN_2658_0001(void)

{
  code *pcVar1;
  undefined1 in_CF;
  
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  if ((bool)in_CF) {
    FUN_25a4_000a();
  }
  return;
}

