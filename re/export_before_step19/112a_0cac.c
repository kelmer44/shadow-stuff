
int __cdecl16far FUN_112a_0cac(void)

{
  int iVar1;
  undefined2 uVar2;
  uint uVar3;
  int iVar4;
  undefined2 in_DX;
  int iVar5;
  int iVar6;
  int iStack_8;
  uint uStack_6;
  
  iVar6 = 0;
  DAT_27c4_5dae = DAT_27c4_5dae + 1;
  FUN_112a_0006();
  iVar1 = FUN_112a_0716();
  if (iVar1 == -1) {
    uVar2 = FUN_18dd_1d03(8,DAT_27c4_60d0,DAT_27c4_60d2);
    FUN_112a_00c0(uVar2,in_DX);
    if (DAT_27c4_3d4a != 0) {
      FUN_1dbc_0174();
    }
    FUN_112a_0569(7);
    iVar6 = 0;
  }
  else {
    DAT_27c4_5a14 = *(int *)(DAT_27c4_0560 * 10 + 0x7e4) + *(int *)(DAT_27c4_0560 * 10 + 0x7e8) >> 1
    ;
    DAT_27c4_5a16 = *(int *)(DAT_27c4_0560 * 10 + 0x7e6) + *(int *)(DAT_27c4_0560 * 10 + 0x7ea) >> 1
    ;
    while (iVar6 == 0) {
      do {
        uVar3 = FUN_1f95_000f(DAT_27c4_5a14,DAT_27c4_5a16,0x7e4,0x27c4,10,0xffff);
        if (uVar3 != 0xffff) {
          DAT_27c4_0560 = uVar3;
        }
        FUN_112a_084d(DAT_27c4_0560,0);
        FUN_2546_0109();
      } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == 0)) && (DAT_27c4_5a04 == 0));
      uStack_6 = 0;
      if ((DAT_27c4_5a0c & 1) == 0) {
        if ((((DAT_27c4_5a0c & 2) != 0) && (uVar3 != 0xffff)) && (-1 < (int)uVar3)) {
          uStack_6 = 0x1c;
        }
      }
      else {
        uStack_6 = 1;
      }
      if (uStack_6 == 0) {
        uStack_6 = (uint)DAT_27c4_5a06;
        for (iStack_8 = 0; iStack_8 < 0x1a; iStack_8 = iStack_8 + 1) {
          if (((int)*(char *)(iStack_8 + 0x57c) == uStack_6) &&
             (iVar1 = FUN_112a_0979(0x2546,uStack_6,DAT_27c4_0560), iVar1 != 0)) {
            uStack_6 = 0x1c;
          }
        }
      }
      if (uStack_6 == 0x1c) {
        iVar1 = (int)((ulong)DAT_27c4_0560 * 0x1e >> 0x10);
        if (*(char *)((int)((ulong)DAT_27c4_0560 * 0x1e) + 0x5c6) == '\0') {
          FUN_26b1_000c(0x9cc,0x27c4);
        }
        else {
          DAT_27c4_3d50 = 0;
          DAT_27c4_4626 = 0;
          DAT_27c4_3d46 = 0;
          s_c__infogram_shadow_cd_ctu0_sav_27c4_05a2[0] = (char)DAT_27c4_05a0 + 'A';
          *(char *)(DAT_27c4_05c2 + 0x5a2) = (char)DAT_27c4_0560 + '0';
          FUN_1f04_01d4();
          iVar4 = FUN_2315_0031(0x5a2,0x27c4,0x3ee);
          if (iVar4 == 0 && iVar1 == 0) {
            uVar2 = FUN_18dd_1d03(8,DAT_27c4_60d0,DAT_27c4_60d2);
            FUN_112a_00c0(uVar2,iVar1);
          }
          else {
            iVar6 = FUN_268b_000e(DAT_27c4_0548,DAT_27c4_054a,iVar6,iVar4,iVar1);
            FUN_2315_0114(iVar4,iVar1,DAT_27c4_0548,DAT_27c4_054a,iVar6 + 1,iVar6 + 1 >> 0xf);
            FUN_2315_0114(iVar4,iVar1,DAT_27c4_0560 * 0x1e + 0x5c6,0x27c4,0x1e,0);
            iVar6 = FUN_1000_0451(0x1e,0,2,0);
            iVar5 = (iVar6 << 1) >> 0xf;
            FUN_2315_0114(iVar4,iVar1,0x55c,0x27c4,iVar6 << 1,iVar5);
            FUN_1dbc_0a37(iVar4,iVar1);
            FUN_2315_022d(iVar4,iVar1);
            uVar2 = FUN_18dd_1d03(0x13,DAT_27c4_60d0,DAT_27c4_60d2);
            FUN_112a_01f5(0x18dd,uVar2,iVar5);
          }
          iVar6 = 1;
        }
      }
      if (uStack_6 == 1) {
        iVar6 = 2;
      }
      if ((DAT_27c4_5a04 & 2) != 0) {
        if ((int)DAT_27c4_0560 < 9) {
          if (DAT_27c4_0560 == uVar3) {
            DAT_27c4_5a16 =
                 DAT_27c4_5a16 + (*(int *)((uVar3 + 1) * 10 + 0x7e6) - *(int *)(uVar3 * 10 + 0x7e6))
            ;
          }
          DAT_27c4_0560 = DAT_27c4_0560 + 1;
        }
        else {
          if (DAT_27c4_0560 == uVar3) {
            DAT_27c4_5a16 = DAT_27c4_5a16 - (DAT_27c4_0840 - DAT_27c4_07e6);
          }
          DAT_27c4_0560 = 0;
        }
      }
      if ((DAT_27c4_5a04 & 1) != 0) {
        if ((int)DAT_27c4_0560 < 1) {
          if (DAT_27c4_0560 == uVar3) {
            DAT_27c4_5a16 = DAT_27c4_5a16 + (DAT_27c4_0840 - DAT_27c4_07e6);
          }
          DAT_27c4_0560 = 9;
        }
        else {
          if (DAT_27c4_0560 == uVar3) {
            DAT_27c4_5a16 =
                 DAT_27c4_5a16 - (*(int *)(uVar3 * 10 + 0x7e6) - *(int *)((uVar3 - 1) * 10 + 0x7e6))
            ;
          }
          DAT_27c4_0560 = DAT_27c4_0560 - 1;
        }
      }
      FUN_112a_0006();
    }
    FUN_112a_0006();
    iVar6 = 2 - iVar6;
    if (iVar6 == 0) {
      FUN_112a_0569(7);
    }
    else {
      FUN_1b34_1547();
    }
  }
  DAT_27c4_5dae = DAT_27c4_5dae + -1;
  return iVar6;
}

