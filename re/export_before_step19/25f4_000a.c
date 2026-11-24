
undefined2 __cdecl16far FUN_25f4_000a(undefined2 param_1,undefined2 param_2)

{
  code *pcVar1;
  undefined2 uVar2;
  undefined1 in_CF;
  
  pcVar1 = (code *)swi(0x21);
  uVar2 = (*pcVar1)();
  if ((bool)in_CF) {
    FUN_25a4_000a(uVar2);
  }
  else {
    param_2 = 0xffff;
  }
  return param_2;
}

