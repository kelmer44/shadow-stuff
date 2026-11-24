
void __cdecl16far FUN_1062_05ef(void)

{
  int iVar1;
  int in_DX;
  int iVar2;
  undefined2 uVar3;
  undefined4 uVar4;
  
  DAT_27c4_59fa = 0;
  DAT_27c4_59f8 = 0;
  iVar1 = FUN_2315_0031(0x518,0x27c4,0x3ed);
  iVar2 = in_DX;
  if (iVar1 == 0 && in_DX == 0) {
    FUN_168f_0263(0xb);
  }
  FUN_2315_022d(iVar1,in_DX);
  DAT_27c4_59fa = 0x1dbc;
  DAT_27c4_59f8 = 0x490;
  DAT_27c4_5e6c = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,0);
  DAT_27c4_5e6e = iVar2;
  DAT_27c4_5e96 = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,1);
  DAT_27c4_5e98 = iVar2;
  DAT_27c4_609e._0_2_ = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,2);
  DAT_27c4_609e._2_2_ = iVar2;
  DAT_27c4_5daa = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,4);
  DAT_27c4_5dac = iVar2;
  DAT_27c4_5e76 = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,5);
  DAT_27c4_5e78 = iVar2;
  DAT_27c4_5d9a = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,6);
  DAT_27c4_5d9c = iVar2;
  DAT_27c4_5d9e = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,7);
  DAT_27c4_5da0 = iVar2;
  DAT_27c4_5d92 = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,8);
  DAT_27c4_5d94 = iVar2;
  DAT_27c4_00b0 = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,9);
  DAT_27c4_00b2 = iVar2;
  DAT_27c4_5db4 = FUN_1ecd_000a(DAT_27c4_422a,DAT_27c4_422c,3);
  DAT_27c4_5db6 = iVar2;
  FUN_1b34_0324(0);
  uVar4 = CONCAT22(DAT_27c4_00ae,DAT_27c4_00ac);
  if (DAT_27c4_5da8 == '\x01') {
    FUN_1062_007f(1,1,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1b34);
    DAT_27c4_0096 = (undefined2)((ulong)uVar4 >> 0x10);
    DAT_27c4_0094 = (undefined2)uVar4;
    FUN_1062_007f(1,0,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1000);
    DAT_27c4_009a = (undefined2)((ulong)uVar4 >> 0x10);
    DAT_27c4_0098 = (undefined2)uVar4;
    FUN_1062_007f(1,4,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1000);
    DAT_27c4_009e = (undefined2)((ulong)uVar4 >> 0x10);
    DAT_27c4_009c = (undefined2)uVar4;
    FUN_1062_007f(1,3,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1000);
    DAT_27c4_00a2 = (undefined2)((ulong)uVar4 >> 0x10);
    DAT_27c4_00a0 = (undefined2)uVar4;
    FUN_1062_007f(1,2,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1000);
    DAT_27c4_00a6 = (undefined2)((ulong)uVar4 >> 0x10);
    DAT_27c4_00a4 = (undefined2)uVar4;
    FUN_1062_007f(1,5,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1000);
    DAT_27c4_00aa = (undefined2)((ulong)uVar4 >> 0x10);
    DAT_27c4_00a8 = (undefined2)uVar4;
    FUN_1062_007f(1,6,DAT_27c4_00b0,DAT_27c4_00b2);
    uVar4 = FUN_1000_0395(0x1000);
  }
  DAT_27c4_00ae = (undefined2)((ulong)uVar4 >> 0x10);
  DAT_27c4_00ac = (undefined2)uVar4;
  uVar3 = 0;
  DAT_27c4_5d96 = FUN_238f_000a(0x300,0);
  DAT_27c4_5d98 = uVar3;
  FUN_2699_000f(DAT_27c4_5e76,DAT_27c4_5e78,DAT_27c4_5d96,uVar3,0x300);
  FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
  FUN_168f_0ccd();
  FUN_1f8c_003f();
  DAT_27c4_5e14 = 0;
  DAT_27c4_5e14 = FUN_15ef_011b();
  if ((DAT_27c4_5e14 != 0) && (DAT_27c4_5e18 = FUN_2238_0039(), DAT_27c4_5e18 < 0x17)) {
    DAT_27c4_5e14 = 0;
  }
  if (DAT_27c4_5e14 != 0) {
    DAT_27c4_5e16 = FUN_2238_0040(DAT_27c4_5e18);
    DAT_27c4_5e7e = FUN_2238_0030();
    DAT_27c4_5e10 = CONCAT22(uVar3,DAT_27c4_5e7e);
    DAT_27c4_5e80 = uVar3;
    DAT_27c4_5e92 = DAT_27c4_5e7e;
    DAT_27c4_5e94 = uVar3;
    FUN_1f04_000b(0x15,0x16,0x17,0x18);
    FUN_2699_000f(DAT_27c4_5db4,DAT_27c4_5db6,(undefined2)DAT_27c4_5e10,DAT_27c4_5e10._2_2_,60000);
    FUN_238f_0067(DAT_27c4_5db4,DAT_27c4_5db6);
    FUN_2238_005b(0,0);
    FUN_2238_005b(1,1);
    FUN_2238_005b(2,2);
    FUN_2238_005b(3,3);
  }
  if (DAT_27c4_5e14 == 0) {
    FUN_1617_0103(0x12,DAT_27c4_60d0,DAT_27c4_60d2);
    FUN_168f_0263(3);
  }
  FUN_168f_0cb3(DAT_27c4_5da4,DAT_27c4_5da2);
  FUN_112a_0329();
  return;
}

