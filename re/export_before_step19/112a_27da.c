
void __cdecl16far
FUN_112a_27da(int param_1,undefined4 param_2,int param_3,int param_4,undefined1 param_5)

{
  undefined2 uVar1;
  int iVar2;
  undefined2 in_DX;
  undefined2 uVar3;
  int iVar4;
  int iVar5;
  int iVar6;
  uint uVar7;
  undefined2 uStack_10;
  
  iVar4 = 0x4a;
  iVar6 = 0x40;
  uVar7 = 0xc;
  FUN_207c_0483(0x10,0,0,DAT_27c4_5db4,DAT_27c4_5db6,0x4a,0x40,0xc);
  if (0 < param_3) {
    FUN_207c_0483(0x34,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
  }
  if (param_3 + 10 < param_1) {
    FUN_207c_0483(0x35,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
  }
  for (uStack_10 = 0; ((int)uStack_10 < 10 && ((int)(uStack_10 + param_3) < param_1));
      uStack_10 = uStack_10 + 1) {
    uVar3 = (undefined2)((ulong)param_2 >> 0x10);
    uVar1 = FUN_18dd_1d03(*(undefined2 *)((int)param_2 + (uStack_10 + param_3) * 4 + 2),
                          DAT_27c4_60c8,DAT_27c4_60ca);
    iVar2 = uStack_10 * uVar7 + iVar6;
    iVar5 = iVar4;
    FUN_1b34_0324(0x78);
    FUN_2529_0014(iVar4 + 0x16,iVar2 + 2,DAT_27c4_59f0,DAT_27c4_59f2,uVar1,in_DX);
    FUN_1b34_0324(0x77);
    FUN_2529_0014(iVar4 + 0x15,iVar2 + 1,DAT_27c4_59f0,DAT_27c4_59f2,uVar1,in_DX);
    in_DX = (undefined2)((ulong)uStack_10 * (ulong)uVar7 >> 0x10);
    FUN_112a_03a1(*(undefined2 *)((int)param_2 + (uStack_10 + param_3) * 4 + 2),iVar5,
                  (int)((ulong)uStack_10 * (ulong)uVar7) + iVar6 + -3,param_5,DAT_27c4_5daa,
                  DAT_27c4_5dac);
    iVar4 = iVar5;
  }
  if (param_1 != 0) {
    iVar6 = (param_4 - param_3) * uVar7 + iVar6 + -1;
    FUN_2524_000e(iVar4 + 0x10,iVar6,0xfd,iVar6 + uVar7 + -1,DAT_27c4_06f2);
    DAT_27c4_06f2 = DAT_27c4_06f2 + 1;
    if (0x5f < DAT_27c4_06f2) {
      DAT_27c4_06f2 = 0x50;
    }
  }
  return;
}

