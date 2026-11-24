
void __cdecl16far FUN_234f_019a(void)

{
  code *pcVar1;
  
  if (DAT_1fc3_03d0 != '\0') {
    pcVar1 = (code *)swi(0xf0);
    (*pcVar1)(0x27c4);
    pcVar1 = (code *)swi(0xf0);
    (*pcVar1)();
  }
  return;
}

