
void FUN_112a_01f5(undefined2 param_1,undefined2 param_2,undefined2 param_3)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  undefined2 uStack_a;
  
  iVar1 = FUN_2529_018e(param_2,param_3);
  iVar2 = (0x140 - iVar1) / 2;
  iVar3 = iVar2 + -10;
  iVar4 = iVar3 + iVar1 + 0x14;
  FUN_24d5_000a(iVar3,0x55,iVar4,0x55,0x15);
  FUN_24d5_000a(iVar3,0x55,iVar3,0x73,0x15);
  FUN_24d5_000a(iVar4,0x55,iVar4,0x73,0x11);
  FUN_24d5_000a(iVar3,0x73,iVar4,0x73,0x11);
  FUN_24ff_002a(iVar2 + -9,0x56,iVar3 + iVar1 + 0x13,0x72,0x13);
  FUN_1b34_0324(0x78);
  FUN_2529_0014(iVar2 + 1,0x60,DAT_27c4_59f0,DAT_27c4_59f2,param_2,param_3);
  FUN_1b34_0324(0x77);
  FUN_2529_0014(iVar2,0x5f,DAT_27c4_59f0,DAT_27c4_59f2,param_2,param_3);
  FUN_2546_0109();
  for (uStack_a = 0; uStack_a < 5000; uStack_a = uStack_a + 1) {
  }
  return;
}

