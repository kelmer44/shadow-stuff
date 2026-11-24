
void __cdecl16far FUN_2307_0002(void)

{
  code *pcVar1;
  int iVar2;
  
  iVar2 = FUN_27bd_000e(iRam000003c0 + 2,uRam000003c2,0x599c,0x27c4,4);
  if (iVar2 == 0) {
    pcVar1 = (code *)swi(0xf0);
    (*pcVar1)();
  }
  iVar2 = FUN_27bd_000e(iRam000003c4 + 2,uRam000003c6,0x59a1,0x27c4,4);
  if (iVar2 == 0) {
    pcVar1 = (code *)swi(0xf1);
    (*pcVar1)();
  }
  return;
}

