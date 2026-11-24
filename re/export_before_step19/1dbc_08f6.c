
undefined2 __cdecl16far FUN_1dbc_08f6(undefined2 param_1,undefined2 param_2)

{
  int iVar1;
  int iVar2;
  uint uVar3;
  uint uVar4;
  undefined2 uVar5;
  undefined2 uVar6;
  undefined4 uVar7;
  
  FUN_2546_00f9();
  FUN_2546_0109();
  FUN_1fb1_007c();
  FUN_18dd_0125();
  DAT_27c4_2e5f = 0xff;
  FUN_168f_0106();
  FUN_168f_0c66();
  uVar6 = (undefined2)((ulong)DAT_27c4_60cc >> 0x10);
  uVar5 = (undefined2)DAT_27c4_60cc;
  uVar7 = FUN_1000_0451(0xf3e,0,2,0);
  iVar1 = (int)uVar7 << 1;
  uVar3 = (int)((ulong)uVar7 >> 0x10) << 1 | (uint)((int)uVar7 < 0);
  uVar4 = uVar3;
  iVar2 = FUN_2315_0191(param_1,param_2,uVar5,uVar6,iVar1,uVar3);
  if ((uVar4 != uVar3) || (iVar2 != iVar1)) {
    FUN_168f_0263(0xd);
  }
  FUN_1dbc_06ab(uVar5,uVar6,iVar1,uVar3);
  FUN_2699_000f(uVar5,uVar6,0x2dee,0x27c4,iVar1,uVar3);
  FUN_168f_0cb3(DAT_27c4_2df2,DAT_27c4_2df8);
  DAT_27c4_3d30 = 1;
  FUN_18dd_01f5();
  FUN_1b34_159a();
  FUN_1dbc_05e8();
  DAT_27c4_3d30 = 0;
  FUN_2073_000e(DAT_27c4_5e76,DAT_27c4_5e78,DAT_27c4_5e5e,DAT_27c4_5e60,DAT_27c4_2e06,0x100);
  FUN_1d54_0674(DAT_27c4_5e5e,DAT_27c4_5e60);
  if (DAT_27c4_2e2c != 0) {
    FUN_1d54_0211(DAT_27c4_2e2c);
  }
  FUN_234f_0005(DAT_27c4_2e0e,0,0x2000);
  return 1;
}

