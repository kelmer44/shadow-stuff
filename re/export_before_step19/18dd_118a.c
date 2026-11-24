
void __cdecl16far FUN_18dd_118a(void)

{
  byte bVar1;
  undefined2 uStack_4;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  uStack_4 = (uint)bVar1;
  if (uStack_4 == 0xff) {
    uStack_4 = 0xffff;
  }
  DAT_27c4_2dfa = uStack_4;
  return;
}

