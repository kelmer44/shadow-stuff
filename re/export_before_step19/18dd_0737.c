
void __cdecl16far FUN_18dd_0737(void)

{
  byte bVar1;
  uint uVar2;
  int iVar3;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  uVar2 = (uint)bVar1;
  if (uVar2 == 0xff) {
    FUN_1fb1_007c();
    DAT_27c4_420c = 0xffff;
  }
  else {
    iVar3 = FUN_1fb1_00b5();
    if ((iVar3 == 0) && (DAT_27c4_4626 == '\0')) {
      if (DAT_27c4_420c != uVar2) {
        FUN_1f04_000b(0,1,2,3);
        FUN_2436_000c(0x4582,0x27c4,uVar2,DAT_27c4_5e7e,DAT_27c4_5e80);
        DAT_27c4_420c = uVar2;
      }
      if (DAT_27c4_2e10 != 0) {
        DAT_27c4_4366 = 1;
        FUN_1fb1_0036(DAT_27c4_5e7e,DAT_27c4_5e80);
      }
    }
  }
  return;
}

