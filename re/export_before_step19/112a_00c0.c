
void __cdecl16far FUN_112a_00c0(undefined2 param_1,undefined2 param_2)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  
  iVar1 = FUN_2529_018e(param_1,param_2);
  iVar2 = (0x140 - iVar1) / 2;
  iVar3 = iVar2 + -10;
  iVar4 = iVar3 + iVar1 + 0x14;
  FUN_24d5_000a(iVar3,0x55,iVar4,0x55,0x15);
  FUN_24d5_000a(iVar3,0x55,iVar3,0x73,0x15);
  FUN_24d5_000a(iVar4,0x55,iVar4,0x73,0x11);
  FUN_24d5_000a(iVar3,0x73,iVar4,0x73,0x11);
  FUN_24ff_002a(iVar2 + -9,0x56,iVar3 + iVar1 + 0x13,0x72,0x13);
  FUN_1b34_0324(0x78);
  FUN_2529_0014(iVar2 + 1,0x60,DAT_27c4_59f0,DAT_27c4_59f2,param_1,param_2);
  FUN_1b34_0324(0x77);
  FUN_2529_0014(iVar2,0x5f,DAT_27c4_59f0,DAT_27c4_59f2,param_1,param_2);
  FUN_2546_0109();
  FUN_112a_0006();
  do {
    if (DAT_27c4_5a06 != '\0') {
      return;
    }
  } while (DAT_27c4_5a0c == 0);
  return;
}

