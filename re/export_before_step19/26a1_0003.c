
undefined2 __cdecl16far FUN_26a1_0003(void)

{
  code *pcVar1;
  undefined1 in_CF;
  undefined2 in_stack_0000000a;
  
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  if ((bool)in_CF) {
    in_stack_0000000a = FUN_25a4_000a();
  }
  return in_stack_0000000a;
}

