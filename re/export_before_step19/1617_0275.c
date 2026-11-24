
undefined2 __cdecl16far
FUN_1617_0275(undefined2 param_1,undefined2 param_2,undefined2 param_3,undefined2 param_4,
             undefined2 param_5)

{
  long lVar1;
  char *pcVar2;
  undefined2 uVar3;
  int iVar4;
  undefined2 extraout_DX;
  int iVar5;
  undefined2 uVar6;
  undefined2 unaff_SS;
  bool bVar7;
  int local_4e [7];
  int iStack_40;
  int iStack_3e;
  undefined4 uStack_3a;
  undefined4 uStack_36;
  undefined4 uStack_32;
  int iStack_2e;
  int iStack_2c;
  int iStack_2a;
  int iStack_28;
  int iStack_26;
  int iStack_24;
  int iStack_22;
  int iStack_20;
  int iStack_1e;
  int iStack_1c;
  int iStack_1a;
  int iStack_18;
  int iStack_16;
  int iStack_14;
  int iStack_12;
  int iStack_10;
  int iStack_e;
  uint uStack_c;
  uint uStack_a;
  uint uStack_8;
  char cStack_6;
  byte bStack_5;
  byte bStack_4;
  bool bStack_3;
  
  FUN_1000_0550(0x2dda,0x27c4,local_4e,unaff_SS);
  iStack_14 = 0;
  iStack_12 = 0;
  cStack_6 = '\0';
  uVar3 = extraout_DX;
  FUN_1613_0043();
  pcVar2 = (char *)FUN_1617_00b7(param_1,param_4,param_5);
  uStack_3a = (char *)CONCAT22(uVar3,pcVar2);
  do {
    iStack_22 = FUN_2529_018e((char *)uStack_3a,uStack_3a._2_2_);
    if (iStack_14 < iStack_22) {
      iStack_14 = iStack_22;
    }
    while( true ) {
      uVar6 = (undefined2)((ulong)uStack_3a >> 0x10);
      if (*uStack_3a == '\0') break;
      uStack_3a = (char *)CONCAT22(uVar6,(char *)uStack_3a + 1);
    }
    uStack_3a._0_2_ = (char *)uStack_3a + 1;
    uStack_3a = (char *)CONCAT22(uVar6,(char *)uStack_3a);
    iStack_12 = iStack_12 + 1;
  } while (*(char *)uStack_3a != '*');
  pcVar2 = (char *)FUN_1617_00b7(param_2,param_4,param_5);
  uStack_36 = (char *)CONCAT22(uVar3,pcVar2);
  iStack_20 = FUN_2529_018e(pcVar2,uVar3);
  bStack_5 = *(byte *)(*uStack_36 + 0x53b);
  pcVar2 = (char *)FUN_1617_00b7(param_3,param_4,param_5);
  uStack_32 = (char *)CONCAT22(uVar3,pcVar2);
  iStack_1e = FUN_2529_018e(pcVar2,uVar3);
  bStack_4 = *(byte *)(*uStack_32 + 0x53b);
  if (iStack_14 < iStack_20 + iStack_1e + 10) {
    iStack_14 = iStack_20 + iStack_1e + 10;
  }
  iVar5 = iStack_12 + 2;
  iStack_1c = (0x140 - (iStack_14 + 10)) / 2;
  iStack_1a = (200 - (iVar5 * 10 + 10)) / 2;
  iStack_18 = iStack_1c + iStack_14 + 10;
  iStack_16 = iVar5 * 10 + iStack_1a + 10;
  iStack_e = ((iStack_18 - iStack_1c) - (iStack_20 + iStack_1e)) / 3;
  iStack_2a = iStack_1c + iStack_e;
  lVar1 = (ulong)(iStack_12 + 1) * 10;
  uVar6 = (undefined2)((ulong)lVar1 >> 0x10);
  iStack_28 = (int)lVar1 + iStack_1a + 5;
  iStack_12 = iVar5;
  uVar3 = FUN_1617_00b7(param_2,param_4,param_5);
  uStack_36 = (char *)CONCAT22(uVar6,uVar3);
  local_4e[0] = iStack_2a + -2;
  local_4e[1] = iStack_28 + -2;
  local_4e[2] = iStack_2a + iStack_20 + 2;
  local_4e[3] = iStack_28 + 10;
  uVar3 = FUN_1617_00b7(param_3,param_4,param_5,local_4e);
  uStack_32 = (char *)CONCAT22(uVar6,uVar3);
  iStack_26 = iStack_1c + iStack_e * 2 + iStack_20;
  lVar1 = (ulong)(iStack_12 - 1) * 10;
  iVar5 = (int)((ulong)lVar1 >> 0x10);
  iStack_3e = (int)lVar1 + iStack_1a;
  iStack_24 = iStack_3e + 5;
  local_4e[5] = iStack_26 + -2;
  local_4e[6] = iStack_3e + 3;
  iStack_40 = iStack_26 + iStack_1e + 2;
  iStack_3e = iStack_3e + 0xf;
  FUN_2546_00f9(local_4e + 5);
  FUN_1062_01a1(0,0);
  uStack_8 = 0;
  do {
    do {
      FUN_1617_0037(iStack_1c,iStack_1a,iStack_18 + 5,iStack_16);
      pcVar2 = (char *)FUN_1617_00b7(param_1,param_4,param_5);
      uStack_3a = (char *)CONCAT22(iVar5,pcVar2);
      for (iStack_10 = 1; iStack_10 <= iStack_12 + -2; iStack_10 = iStack_10 + 1) {
        FUN_1b34_0324(0xf0);
        iVar5 = FUN_2529_018e((char *)uStack_3a,uStack_3a._2_2_);
        iStack_2e = (0x140U - iVar5 >> 1) + 5;
        iStack_2c = (iStack_10 + -1) * 10 + iStack_1a + 5;
        FUN_2529_0014(iStack_2e,iStack_2c,DAT_27c4_59f0,DAT_27c4_59f2,(char *)uStack_3a,
                      uStack_3a._2_2_);
        while( true ) {
          if (*uStack_3a == '\0') break;
          uStack_3a = (char *)CONCAT22(uStack_3a._2_2_,(char *)uStack_3a + 1);
        }
        uStack_3a = (char *)CONCAT22(uStack_3a._2_2_,(char *)uStack_3a + 1);
      }
      FUN_1b34_0324(0xf3);
      FUN_2529_0014(iStack_2a,iStack_28,DAT_27c4_59f0,DAT_27c4_59f2,(undefined2)uStack_36,
                    uStack_36._2_2_);
      FUN_1b34_0324(0xf3);
      FUN_2529_0014(iStack_26,iStack_24,DAT_27c4_59f0,DAT_27c4_59f2,(undefined2)uStack_32,
                    uStack_32._2_2_);
      uStack_a = FUN_1f95_000f(DAT_27c4_5a14,DAT_27c4_5a16,local_4e);
      if (uStack_a != 0xffff) {
        uStack_8 = uStack_a;
      }
      iVar5 = (int)((ulong)uStack_8 * 10 >> 0x10);
      iVar4 = (int)((ulong)uStack_8 * 10);
      FUN_2524_000e(*(undefined2 *)((int)local_4e + iVar4),
                    *(undefined2 *)((int)local_4e + iVar4 + 2),
                    *(undefined2 *)((int)local_4e + iVar4 + 4),
                    *(undefined2 *)((int)local_4e + iVar4 + 6),0x77,
                    (undefined2 *)((int)local_4e + iVar4));
      FUN_2546_0109();
      if (cStack_6 == '\x01') {
        do {
          do {
          } while (DAT_27c4_5a0c != 0);
        } while ((DAT_27c4_5a06 != 0) || (DAT_27c4_5a04 != 0));
        cStack_6 = '\0';
      }
    } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == 0)) && (DAT_27c4_5a04 == 0));
    uStack_c = 0;
    if (((DAT_27c4_5a0c & 2) == 0) || (uStack_a == 0xffff)) {
      if ((DAT_27c4_5a0c & 1) != 0) {
LAB_1617_067a:
        uStack_c = (uint)bStack_4;
      }
    }
    else if (uStack_a == 0) {
      uStack_c = (uint)bStack_5;
    }
    else if (uStack_a == 1) goto LAB_1617_067a;
    if (uStack_c == 0) {
      uStack_c = (uint)DAT_27c4_5a06;
    }
    if (uStack_c == 0x1c) {
      if (uStack_8 == 0) {
        uStack_c = (uint)bStack_5;
      }
      else if (uStack_8 == 1) {
        uStack_c = (uint)bStack_4;
      }
    }
    if (bStack_5 == uStack_c) {
      FUN_1062_01a1(0,0x40);
      return 1;
    }
    if ((bStack_4 == uStack_c) || (uStack_c == 1)) {
      FUN_1062_01a1(0,0x40);
      return 2;
    }
    if (((DAT_27c4_5a04 & 8) != 0) || ((DAT_27c4_5a04 & 4) != 0)) {
      if (uStack_a != uStack_8) {
        bStack_3 = false;
      }
      else {
        bStack_3 = true;
      }
      bStack_3 = uStack_a == uStack_8;
      bVar7 = uStack_8 != 0;
      if (bVar7) {
        uStack_8 = 0;
      }
      else {
        uStack_8 = 1;
      }
      uStack_8 = (uint)!bVar7;
      if (bStack_3) {
        DAT_27c4_5a14 = (local_4e[uStack_8 * 5 + 2] + local_4e[uStack_8 * 5]) / 2;
        DAT_27c4_5a16 = (local_4e[uStack_8 * 5 + 1] + local_4e[uStack_8 * 5 + 3]) / 2;
        iVar5 = (local_4e[uStack_8 * 5 + 1] + local_4e[uStack_8 * 5 + 3]) % 2;
      }
      cStack_6 = '\x01';
    }
  } while( true );
}

