
void __cdecl16far FUN_18dd_07c9(void)

{
  byte bVar1;
  uint uVar2;
  uint uVar3;
  int iVar4;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  uVar2 = (uint)bVar1;
  bVar1 = FUN_18dd_022a();
  uVar3 = (uint)bVar1;
  iVar4 = FUN_1fb1_00b5(uVar2,uVar3);
  if (iVar4 == 0) {
    if (DAT_27c4_420c != uVar2) {
      FUN_1f04_000b(0,1,2,3);
      FUN_2436_000c(0x458a,0x27c4,uVar2,DAT_27c4_5e7e,DAT_27c4_5e80);
      DAT_27c4_420c = uVar2;
    }
    if (DAT_27c4_2e10 != 0) {
      DAT_27c4_4366 = 1;
      FUN_1fb1_0052(DAT_27c4_5e7e,DAT_27c4_5e80,uVar3);
    }
  }
  return;
}

