
undefined2 __cdecl16far FUN_112a_32e2(void)

{
  bool bVar1;
  int iVar2;
  undefined2 unaff_SS;
  int iVar3;
  uint uVar4;
  uint uVar5;
  int iStack_1c2;
  int iStack_1c0;
  int iStack_1be;
  uint uStack_1ba;
  undefined1 local_1b8 [200];
  uint local_f0 [46];
  int local_94 [40];
  int local_44 [20];
  uint uStack_1c;
  int iStack_1a;
  int iStack_18;
  uint uStack_16;
  int iStack_14;
  undefined2 uStack_12;
  undefined2 uStack_10;
  uint uStack_e;
  uint uStack_c;
  uint uStack_a;
  uint uStack_8;
  int iStack_6;
  int iStack_4;
  
  iVar3 = 0;
  FUN_1000_0550(0x8f4,0x27c4,local_f0,unaff_SS);
  FUN_1000_0550(0x950,0x27c4,local_94,unaff_SS);
  FUN_1000_0550(0x9a0,0x27c4,local_44,unaff_SS);
  uStack_10 = 0;
  uStack_12 = 0;
  uStack_e = 0x40;
  uStack_c = 0x10d;
  uStack_a = 0x41;
  uStack_8 = 0xbb;
  iStack_6 = 8;
  iStack_4 = 8;
  FUN_2282_041b(1,0,0);
  FUN_1062_01a1(0,0);
  FUN_112a_0006();
  uStack_1c = *(uint *)(DAT_27c4_4266 * 2 + 0x3b2a);
  iStack_1a = *(int *)(DAT_27c4_4268 * 2 + 0x3b2a);
  iStack_18 = *(int *)(DAT_27c4_426a * 2 + 0x3b2a);
  for (iStack_1c0 = 0; iStack_1c0 < 10; iStack_1c0 = iStack_1c0 + 1) {
    FUN_168f_0a97(2,iStack_1c0 + 0x28,local_1b8 + iStack_1c0 * 0x14);
  }
  FUN_1062_01a1(0,0x40,iVar3,0xa0,0xa0);
  for (iStack_14 = DAT_27c4_2df8; 0x1d < iStack_14; iStack_14 = iStack_14 + -0x1e) {
  }
  DAT_27c4_5a14 = local_f0[iStack_14 * 2];
  DAT_27c4_5a16 = local_f0[iStack_14 * 2 + 1];
  FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6,DAT_27c4_59f0,DAT_27c4_59f2,iVar3,DAT_27c4_5a14,
                DAT_27c4_5a16);
  while (iVar3 == 0) {
    if (((int)DAT_27c4_5a14 <= (int)uStack_e) ||
       (uVar4 = DAT_27c4_5a14, (int)uStack_c <= (int)DAT_27c4_5a14)) {
      if ((int)DAT_27c4_5a14 < (int)uStack_c) {
        uVar4 = uStack_e + 1;
      }
      else {
        uVar4 = uStack_c - 1;
      }
    }
    if (((int)uStack_8 <= (int)DAT_27c4_5a16) ||
       (uVar5 = DAT_27c4_5a16, (int)DAT_27c4_5a16 <= (int)uStack_a)) {
      if ((int)DAT_27c4_5a16 < (int)uStack_8) {
        uVar5 = uStack_a + 1;
      }
      else {
        uVar5 = uStack_8 - 1;
      }
    }
    uStack_16 = (uint)DAT_27c4_5a04;
    if (((DAT_27c4_5a04 & 8) != 0) &&
       (DAT_27c4_5a14 = uVar4 + iStack_6, uVar4 = DAT_27c4_5a14, uStack_c <= DAT_27c4_5a14)) {
      DAT_27c4_5a14 = uStack_c - 1;
      uVar4 = DAT_27c4_5a14;
    }
    if (((DAT_27c4_5a04 & 4) != 0) &&
       (DAT_27c4_5a14 = uVar4 - iStack_6, uVar4 = DAT_27c4_5a14, DAT_27c4_5a14 <= uStack_e)) {
      DAT_27c4_5a14 = uStack_e + 1;
      uVar4 = DAT_27c4_5a14;
    }
    if (((DAT_27c4_5a04 & 1) != 0) &&
       (DAT_27c4_5a16 = uVar5 - iStack_4, uVar5 = DAT_27c4_5a16, DAT_27c4_5a16 <= uStack_a)) {
      DAT_27c4_5a16 = uStack_a + 1;
      uVar5 = DAT_27c4_5a16;
    }
    if (((DAT_27c4_5a04 & 2) != 0) &&
       (DAT_27c4_5a16 = uVar5 + iStack_4, uVar5 = DAT_27c4_5a16, uStack_8 <= DAT_27c4_5a16)) {
      DAT_27c4_5a16 = uStack_8 - 1;
      uVar5 = DAT_27c4_5a16;
    }
    FUN_207c_0483(0x32,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
    if ((DAT_27c4_5a06 == '\x01') || ((DAT_27c4_5a0c & 1) != 0)) {
      iVar3 = 1;
    }
    bVar1 = false;
    for (iStack_1c0 = 0; iStack_1c0 < 10; iStack_1c0 = iStack_1c0 + 1) {
      uStack_1ba = 1;
      for (iStack_1be = 0; iStack_1be < iStack_1c0; iStack_1be = iStack_1be + 1) {
        uStack_1ba = uStack_1ba << 1;
      }
      if ((((local_94[iStack_1c0 * 4] < (int)uVar4) && ((int)uVar4 < local_94[iStack_1c0 * 4 + 2]))
          && (local_94[iStack_1c0 * 4 + 1] < (int)uVar5)) &&
         (((int)uVar5 < local_94[iStack_1c0 * 4 + 3] && ((uStack_1c & uStack_1ba) != 0)))) {
        iStack_1c2 = 0;
        iVar2 = FUN_2529_018e(local_1b8 + iStack_1c0 * 0x14 + 1);
        if (0x11a < (iVar2 + uVar4) - 2) {
          iVar2 = FUN_2529_018e(local_1b8 + iStack_1c0 * 0x14 + 1);
          iStack_1c2 = iVar2 + uVar4 + -0x11d;
        }
        FUN_112a_31be((uVar4 - 2) - iStack_1c2,uVar5 - 6,local_1b8 + iStack_1c0 * 0x14 + 1);
        bVar1 = true;
        if ((DAT_27c4_5a06 == '\x1c') || ((DAT_27c4_5a0c & 2) != 0)) {
          DAT_27c4_2df4 = local_44[iStack_1c0 * 2];
          DAT_27c4_2dfa = local_44[iStack_1c0 * 2 + 1];
          if (iStack_1a == 1) {
            DAT_27c4_2df4 = DAT_27c4_2df4 + 6;
          }
          else if (1 < iStack_18) {
            DAT_27c4_2dfa = DAT_27c4_2dfa + (iStack_18 + -1) * 0x1e;
          }
          if (((((iStack_14 == 7) || (iStack_14 == 8)) &&
               (*(int *)(DAT_27c4_426c * 2 + 0x3b2a) == 2)) &&
              ((*(int *)(DAT_27c4_426e * 2 + 0x3b2a) == 0 && (iStack_1c0 != 6)))) &&
             ((iStack_1c0 != 7 && (iStack_1c0 != 4)))) {
            DAT_27c4_2dfa = 0x24;
          }
          iVar3 = 2;
        }
      }
    }
    if (!bVar1) {
      FUN_207c_0483(0x33,uVar4,uVar5,DAT_27c4_5db4,DAT_27c4_5db6);
    }
    FUN_2546_0109();
  }
  FUN_112a_0006();
  FUN_1062_01a1(0,0);
  return 1;
}

