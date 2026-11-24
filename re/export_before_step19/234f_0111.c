
void __cdecl16far FUN_234f_0111(void)

{
  code *pcVar1;
  
  if (DAT_1fc3_03d0 != '\0') {
    FUN_236a_01c0(0x108,0x2000);
    pcVar1 = (code *)swi(0xf0);
    (*pcVar1)();
  }
  return;
}

