
undefined2 __cdecl16far FUN_2781_000f(void)

{
  code *pcVar1;
  undefined2 uVar2;
  undefined1 in_CF;
  
  pcVar1 = (code *)swi(0x21);
  uVar2 = (*pcVar1)();
  if ((bool)in_CF) {
    uVar2 = FUN_25a4_000a(uVar2);
  }
  else {
    uVar2 = 0;
  }
  return uVar2;
}

