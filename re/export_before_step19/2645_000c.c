
undefined2 __cdecl16far FUN_2645_000c(int param_1)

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
    *(undefined2 *)(param_1 * 2 + 0x5c8e) = 0xffff;
    uVar2 = 0;
  }
  return uVar2;
}

