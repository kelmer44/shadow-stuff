
int __cdecl16far FUN_112a_109f(void)

{
  int iVar1;
  int iVar2;
  undefined2 uVar3;
  int in_DX;
  int iVar4;
  int iVar5;
  uint uStack_c;
  uint uStack_a;
  undefined1 local_8 [6];
  
  iVar5 = 0;
  FUN_112a_001c();
  DAT_27c4_5dae = DAT_27c4_5dae + 1;
  FUN_112a_0006();
  iVar1 = FUN_112a_0716();
  if (iVar1 < 1) {
    iVar5 = 2;
    uVar3 = FUN_18dd_1d03(7,DAT_27c4_60d0,DAT_27c4_60d2);
    FUN_112a_00c0(uVar3,in_DX);
    if (DAT_27c4_3d4a != 0) {
      FUN_2690_000b(0x5a2,0x27c4,0x9ce,0x27c4);
      goto LAB_112a_1268;
    }
  }
  else {
    while (iVar5 == 0) {
      do {
        uStack_a = FUN_1f95_000f(DAT_27c4_5a14,DAT_27c4_5a16,0x7e4,0x27c4,10,0xffff);
        if ((uStack_a != 0xffff) && (*(char *)(uStack_a * 0x1e + 0x5c6) != '\0')) {
          DAT_27c4_0560 = uStack_a;
        }
        FUN_112a_084d(DAT_27c4_0560,1);
        FUN_2546_0109();
      } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == 0)) && (DAT_27c4_5a04 == 0));
      uStack_c = 0;
      if ((DAT_27c4_5a0c & 1) == 0) {
        if ((((DAT_27c4_5a0c & 2) != 0) && (uStack_a != 0xffff)) &&
           ((-1 < (int)uStack_a && (*(char *)(uStack_a * 0x1e + 0x5c6) != '\0')))) {
          uStack_c = 0x1c;
        }
      }
      else {
        uStack_c = 1;
      }
      if (uStack_c == 0) {
        uStack_c = (uint)DAT_27c4_5a06;
      }
      if ((uStack_c == 0x1c) &&
         (in_DX = (int)((ulong)DAT_27c4_0560 * 0x1e >> 0x10),
         *(char *)((int)((ulong)DAT_27c4_0560 * 0x1e) + 0x5c6) != '\0')) {
        FUN_2546_00f9();
        FUN_2546_0109();
        if (DAT_27c4_0566 == 1) {
          FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
          FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
          FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
          DAT_27c4_0566 = 0;
        }
        DAT_27c4_3d50 = 0;
        DAT_27c4_4626 = 0;
        DAT_27c4_3d46 = 0;
        s_c__infogram_shadow_cd_ctu0_sav_27c4_05a2[0] = (char)DAT_27c4_05a0 + 'A';
        *(char *)(DAT_27c4_05c2 + 0x5a2) = (char)DAT_27c4_0560 + '0';
LAB_112a_1268:
        iVar1 = FUN_2315_0031(0x5a2,0x27c4,0x3ed);
        if (iVar1 != 0 || in_DX != 0) {
          DAT_27c4_05c4 = DAT_27c4_0564;
          iVar2 = FUN_268b_000e(DAT_27c4_0548,DAT_27c4_054a,iVar5,iVar1,in_DX);
          iVar4 = iVar2 + 1 >> 0xf;
          FUN_2315_0191(iVar1,in_DX,local_8);
          iVar2 = FUN_268d_0009(DAT_27c4_0548,DAT_27c4_054a,local_8);
          if (iVar2 != 0) {
            uVar3 = FUN_18dd_1d03(1,DAT_27c4_60d0,DAT_27c4_60d2);
            FUN_112a_00c0(uVar3,iVar4);
            break;
          }
          FUN_2315_0191(iVar1,in_DX,DAT_27c4_0560 * 0x1e + 0x5c6,0x27c4,0x1e,0);
          iVar5 = FUN_1000_0451(0x1e,0,2,0);
          FUN_2315_0191(iVar1,in_DX,0x55c,0x27c4,iVar5 << 1,(iVar5 << 1) >> 0xf);
          FUN_1dbc_08f6(iVar1,in_DX);
          if (DAT_27c4_0566 == 1) {
            DAT_27c4_0566 = 0;
          }
          FUN_2315_022d(iVar1,in_DX);
          FUN_112a_0329();
          DAT_27c4_420c = 0xffff;
          FUN_1fb1_007c();
          FUN_1f04_01d4();
          FUN_2238_005b(0,0);
          FUN_2238_005b(1,1);
          FUN_2238_005b(2,2);
          FUN_2238_005b(3,3);
          FUN_1f04_00d9();
        }
        iVar5 = 1;
      }
      if (uStack_c == 1) {
        if (DAT_27c4_3d4a == 0) {
          iVar5 = 2;
        }
        else {
          FUN_1dbc_0174();
        }
      }
      if ((DAT_27c4_5a04 & 2) != 0) {
        do {
          if ((int)DAT_27c4_0560 < 9) {
            if (DAT_27c4_0560 == uStack_a) {
              DAT_27c4_5a16 =
                   DAT_27c4_5a16 +
                   (*(int *)((uStack_a + 1) * 10 + 0x7e6) - *(int *)(uStack_a * 10 + 0x7e6));
            }
            DAT_27c4_0560 = DAT_27c4_0560 + 1;
          }
          else {
            if (DAT_27c4_0560 == uStack_a) {
              DAT_27c4_5a16 = DAT_27c4_5a16 - (DAT_27c4_0840 - DAT_27c4_07e6);
            }
            DAT_27c4_0560 = 0;
          }
          uStack_a = DAT_27c4_0560;
        } while (*(char *)(DAT_27c4_0560 * 0x1e + 0x5c6) == '\0');
      }
      if ((DAT_27c4_5a04 & 1) != 0) {
        do {
          if ((int)DAT_27c4_0560 < 1) {
            if (DAT_27c4_0560 == uStack_a) {
              DAT_27c4_5a16 = DAT_27c4_5a16 + (DAT_27c4_0840 - DAT_27c4_07e6);
            }
            DAT_27c4_0560 = 9;
          }
          else {
            if (DAT_27c4_0560 == uStack_a) {
              DAT_27c4_5a16 =
                   DAT_27c4_5a16 -
                   (*(int *)(uStack_a * 10 + 0x7e6) - *(int *)((uStack_a - 1) * 10 + 0x7e6));
            }
            DAT_27c4_0560 = DAT_27c4_0560 - 1;
          }
          uStack_a = DAT_27c4_0560;
        } while (*(char *)(DAT_27c4_0560 * 0x1e + 0x5c6) == '\0');
      }
      FUN_112a_0006();
    }
  }
  FUN_112a_0006();
  iVar5 = 2 - iVar5;
  if (iVar5 == 0) {
    FUN_112a_0569(8);
  }
  else {
    FUN_1b34_1547();
  }
  DAT_27c4_5dae = DAT_27c4_5dae + -1;
  return iVar5;
}

