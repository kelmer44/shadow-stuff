
undefined2 __cdecl16far FUN_2216_006f(void)

{
  code *pcVar1;
  undefined2 in_CX;
  int iVar2;
  
  iVar2 = 0;
  pcVar1 = (code *)swi(0x2f);
  (*pcVar1)();
  if (iVar2 != 0) {
    DAT_27c4_4d3e = in_CX;
    return in_CX;
  }
  return 0xffff;
}

