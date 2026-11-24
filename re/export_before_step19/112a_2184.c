
void __cdecl16far FUN_112a_2184(int param_1,int param_2,undefined2 param_3)

{
  char cVar1;
  char *pcVar2;
  undefined2 uVar3;
  char *pcVar4;
  int iVar5;
  undefined2 unaff_SS;
  undefined1 local_7e8;
  char local_7e7 [1999];
  char *pcStack_18;
  undefined2 uVar6;
  int iStack_14;
  int iStack_12;
  int iStack_10;
  int iStack_e;
  undefined1 local_c [10];
  
  iStack_14 = 0;
  iStack_10 = 0x3a;
  iStack_e = 0x30;
  FUN_1000_0550(0x8ea,0x27c4,local_c,unaff_SS);
  FUN_112a_001c();
  FUN_168f_0a97(2,param_1,&local_7e8);
  _pcStack_18 = (char *)CONCAT22(unaff_SS,local_7e7);
  FUN_207c_0483(0x1e,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
  if (param_1 < param_2) {
    FUN_207c_0483(0x25,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
  }
  FUN_1b34_0324(0x3a);
  FUN_2687_000c(local_c);
  FUN_23ce_0008(param_1 * 2 + 1);
  FUN_2687_000c(local_c);
  FUN_2687_000c(local_c);
  iVar5 = FUN_2529_018e(local_c);
  FUN_2529_0014((0x6aU - iVar5 >> 1) + 0x3a,0xb4,DAT_27c4_59f0,DAT_27c4_59f2,local_c);
  local_c[0] = 0;
  FUN_2687_000c(local_c);
  FUN_23ce_0008(param_1 * 2 + 2);
  FUN_2687_000c(local_c);
  FUN_2687_000c(local_c);
  iVar5 = FUN_2529_018e(local_c);
  FUN_2529_0014((0x6aU - iVar5 >> 1) + 0xad,0xb4,DAT_27c4_59f0,DAT_27c4_59f2,local_c);
  FUN_1b34_0324(param_3);
  while (pcVar2 = _pcStack_18, *_pcStack_18 != '*') {
    uVar6 = (undefined2)((ulong)_pcStack_18 >> 0x10);
    uVar3 = uVar6;
    pcStack_18 = (char *)pcVar2;
    pcVar4 = pcStack_18;
    _pcStack_18 = pcVar2;
    iVar5 = FUN_2529_018e(pcVar4,uVar3);
    pcVar2 = _pcStack_18;
    iStack_12 = (0x6aU - iVar5 >> 1) + iStack_10;
    if (iStack_12 < 0) {
      iStack_12 = 0;
    }
    uVar6 = (undefined2)((ulong)_pcStack_18 >> 0x10);
    uVar3 = uVar6;
    pcStack_18 = (char *)pcVar2;
    pcVar4 = pcStack_18;
    _pcStack_18 = pcVar2;
    FUN_2529_0014(iStack_12,iStack_14 * 10 + iStack_e,DAT_27c4_59f0,DAT_27c4_59f2,pcVar4,uVar3);
    iStack_14 = iStack_14 + 1;
    if (iStack_14 == 0xd) {
      iStack_10 = iStack_10 + 0x73;
      iStack_e = iStack_e + -0x82;
    }
    while ((pcVar2 = _pcStack_18, cVar1 = *_pcStack_18,
           uVar6 = (undefined2)((ulong)_pcStack_18 >> 0x10), cVar1 != '\0' && (*pcVar2 != '*'))) {
      _pcStack_18 = (char *)CONCAT22(uVar6,pcStack_18 + 1);
    }
    _pcStack_18 = (char *)CONCAT22(uVar6,pcStack_18 + 1);
  }
  return;
}

