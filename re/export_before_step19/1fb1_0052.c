
undefined2 __cdecl16far FUN_1fb1_0052(void)

{
  code *pcVar1;
  undefined2 uVar2;
  
  uVar2 = 0;
  if (DAT_27c4_4664 != 0) {
    pcVar1 = (code *)swi(0xf1);
    uVar2 = (*pcVar1)();
  }
  return uVar2;
}

