
void __cdecl16far FUN_1f04_00d9(void)

{
  int extraout_DX;
  int iVar1;
  undefined2 unaff_SS;
  int local_16;
  int iStack_14;
  undefined1 local_12 [16];
  
  FUN_1000_0550(0x462a,0x27c4,local_12,unaff_SS);
  iVar1 = extraout_DX;
  if (DAT_27c4_427a != 0 || DAT_27c4_427c != 0) {
    FUN_1f04_00a7();
  }
  DAT_27c4_4280 = 0xff;
  DAT_27c4_62a0 = 0xffff;
  FUN_2690_000b(local_12);
  FUN_2216_01b4();
  DAT_27c4_427a = FUN_2315_0031(local_12);
  DAT_27c4_427c = iVar1;
  if (DAT_27c4_427a != 0 || iVar1 != 0) {
    do {
      FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,&local_16);
    } while (local_16 == 0 && iStack_14 == 0);
    iVar1 = -1;
    FUN_2315_0006(DAT_27c4_427a,DAT_27c4_427c,0,0,0xffff,0xffff);
    DAT_27c4_60a8 = FUN_238f_000a(local_16,iStack_14);
    DAT_27c4_60aa = iVar1;
    if (DAT_27c4_60a8 != 0 || iVar1 != 0) {
      FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,DAT_27c4_60a8,iVar1,local_16,iStack_14);
      DAT_27c4_62a0 = local_16;
      return;
    }
  }
  FUN_168f_0263(0xc);
  return;
}

