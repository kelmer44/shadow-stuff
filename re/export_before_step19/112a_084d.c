
void __cdecl16far FUN_112a_084d(int param_1,int param_2)

{
  int iVar1;
  uint uVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  undefined2 uStack_6;
  
  iVar3 = 0x5f;
  iVar4 = 0x40;
  iVar5 = 0xc;
  if (param_2 == 0) {
    FUN_207c_0483(0xe,0,0,DAT_27c4_5db4,DAT_27c4_5db6,0x5f,0x40,0xc);
  }
  else {
    FUN_207c_0483(0xf,0,0,DAT_27c4_5db4,DAT_27c4_5db6,0x5f,0x40,0xc);
  }
  for (uStack_6 = 0; uStack_6 < 10; uStack_6 = uStack_6 + 1) {
    FUN_1b34_0324(0x78);
    iVar1 = FUN_2529_018e(uStack_6 * 0x1e + 0x5c6,0x27c4);
    uVar2 = 0x87U - iVar1 >> 1;
    FUN_2529_0014(uVar2 + iVar3 + 1,iVar5 * uStack_6 + iVar4 + 1,DAT_27c4_59f0,DAT_27c4_59f2,
                  uStack_6 * 0x1e + 0x5c6,0x27c4);
    FUN_1b34_0324(0x77);
    FUN_2529_0014(uVar2 + iVar3,iVar5 * uStack_6 + iVar4,DAT_27c4_59f0,DAT_27c4_59f2,
                  uStack_6 * 0x1e + 0x5c6,0x27c4);
  }
  FUN_2524_000e(iVar3 + -2,iVar5 * param_1 + iVar4 + -2,iVar3 + 0x8a,iVar5 * param_1 + iVar4 + 9,
                0x77);
  return;
}

