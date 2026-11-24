
/* WARNING: Instruction at (ram,0x000125c5) overlaps instruction at (ram,0x000125c3)
    */
/* WARNING (jumptable): Unable to track spacebase fully for stack */
/* WARNING: Unable to track spacebase fully for stack */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

int __cdecl16far FUN_1dbc_0174(int param_1,int param_2,int param_3,int param_4)

{
  byte *pbVar1;
  int *piVar2;
  undefined1 *puVar3;
  char *pcVar4;
  char *pcVar5;
  code *pcVar6;
  code *pcVar7;
  undefined2 uVar8;
  char cVar9;
  byte bVar10;
  int iVar11;
  int iVar12;
  uint uVar13;
  uint uVar14;
  uint uVar15;
  uint uVar16;
  undefined2 in_CX;
  undefined2 extraout_DX;
  undefined2 extraout_DX_00;
  int extraout_DX_01;
  int extraout_DX_02;
  int in_DX;
  undefined1 *puVar17;
  undefined1 *puVar18;
  undefined1 *puVar19;
  undefined1 *puVar20;
  undefined1 *puVar21;
  uint *puVar22;
  char *pcVar23;
  int unaff_SI;
  int *piVar24;
  int *piVar25;
  undefined1 *puVar26;
  char *pcVar27;
  char *pcVar28;
  int unaff_DI;
  undefined2 uVar29;
  int unaff_SS;
  bool bVar30;
  undefined1 uVar31;
  int iStack_14;
  uint uStack_c;
  uint uStack_a;
  
  bVar30 = false;
  uStack_c = 0xffff;
  DAT_27c4_5dae = DAT_27c4_5dae + 1;
  FUN_112a_0006();
  FUN_2282_041b();
  FUN_1062_01a1();
  FUN_18dd_1d03();
  FUN_2529_018e();
  uStack_a = 1;
  do {
    do {
      FUN_207c_0483();
      FUN_1b34_0324();
      FUN_2529_0014();
      FUN_1b34_0324();
      FUN_2529_0014();
      if (DAT_27c4_5da8 == '\x01') {
        uStack_c = FUN_1f95_000f();
      }
      if (uStack_c != 0xffff) {
        uStack_a = uStack_c;
      }
      cVar9 = (char)((ulong)uStack_a * 10 >> 0x10);
      FUN_2524_000e();
      FUN_2546_0109();
      if (bVar30) {
        FUN_112a_0006();
        bVar30 = false;
      }
    } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == 0)) && (DAT_27c4_5a04 == 0));
    bVar10 = 0;
    if ((DAT_27c4_5a0c & 1) == 0) {
      if ((DAT_27c4_5a0c & 2) != 0) {
        if (uStack_a == 0) {
          if (DAT_27c4_0564 < 5) {
            switch(DAT_27c4_0564) {
            case 0:
              (&stack0x004e)[unaff_SI] = (&stack0x004e)[unaff_SI] + cVar9;
              while( true ) {
                FUN_1000_0451();
                FUN_2315_0191();
                FUN_1dbc_08f6();
                if (DAT_27c4_0566 == 1) {
                  DAT_27c4_0566 = 0;
                }
                FUN_2315_022d();
                FUN_112a_0329();
                DAT_27c4_420c = 0xffff;
                FUN_1fb1_007c();
                FUN_1f04_01d4();
                FUN_2238_005b();
                FUN_2238_005b();
                FUN_2238_005b();
                FUN_2238_005b();
                FUN_1f04_00d9();
LAB_112a_13bd:
                do {
                  iStack_14 = 1;
                  do {
                    if (uStack_c == 1) {
                      if (DAT_27c4_3d4a == 0) {
                        iStack_14 = 2;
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
                                 (*(int *)((uStack_a + 1) * 10 + 0x7e6) -
                                 *(int *)(uStack_a * 10 + 0x7e6));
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
                                 (*(int *)(uStack_a * 10 + 0x7e6) -
                                 *(int *)((uStack_a - 1) * 10 + 0x7e6));
                          }
                          DAT_27c4_0560 = DAT_27c4_0560 - 1;
                        }
                        uStack_a = DAT_27c4_0560;
                      } while (*(char *)(DAT_27c4_0560 * 0x1e + 0x5c6) == '\0');
                    }
                    FUN_112a_0006();
                    if (iStack_14 != 0) goto LAB_112a_14fa;
                    do {
                      uStack_a = FUN_1f95_000f();
                      if ((uStack_a != 0xffff) && (*(char *)(uStack_a * 0x1e + 0x5c6) != '\0')) {
                        DAT_27c4_0560 = uStack_a;
                      }
                      FUN_112a_084d();
                      FUN_2546_0109();
                    } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == 0)) && (DAT_27c4_5a04 == 0))
                    ;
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
                  } while ((uStack_c != 0x1c) ||
                          (iVar11 = (int)((ulong)DAT_27c4_0560 * 0x1e >> 0x10),
                          *(char *)((int)((ulong)DAT_27c4_0560 * 0x1e) + 0x5c6) == '\0'));
                  FUN_2546_00f9();
                  FUN_2546_0109();
                  if (DAT_27c4_0566 == 1) {
                    FUN_2699_000f();
                    FUN_2699_000f();
                    FUN_1d54_0674();
                    DAT_27c4_0566 = 0;
                  }
                  DAT_27c4_3d50 = 0;
                  DAT_27c4_4626 = 0;
                  DAT_27c4_3d46 = 0;
                  s_c__infogram_shadow_cd_ctu0_sav_27c4_05a2[0] = (char)DAT_27c4_05a0 + 'A';
                  *(char *)(DAT_27c4_05c2 + 0x5a2) = (char)DAT_27c4_0560 + '0';
                  iVar12 = FUN_2315_0031();
                } while (iVar12 == 0 && iVar11 == 0);
                DAT_27c4_05c4 = DAT_27c4_0564;
                FUN_268b_000e();
                FUN_2315_0191();
                iVar11 = FUN_268d_0009();
                if (iVar11 != 0) break;
                FUN_2315_0191();
              }
              FUN_18dd_1d03();
              FUN_112a_00c0();
LAB_112a_14fa:
              FUN_112a_0006();
              if (2 - iStack_14 == 0) {
                FUN_112a_0569();
              }
              else {
                FUN_1b34_1547();
              }
              DAT_27c4_5dae = DAT_27c4_5dae + -1;
              return 2 - iStack_14;
            case 1:
              (&stack0x2c1c)[unaff_DI] = (&stack0x2c1c)[unaff_DI] + (char)in_CX;
              DAT_27c4_007b = 0x27c4;
              _DAT_27c4_0075 = (int *)CONCAT22(DAT_27c4_0564 * 2,DAT_27c4_0075);
              DAT_27c4_0081 = -1;
              DAT_27c4_0091 = &stack0xfffe;
              FUN_1000_012f();
              uVar29 = (undefined2)((ulong)_DAT_27c4_0075 >> 0x10);
              piVar24 = (int *)_DAT_27c4_0075;
              uVar13 = 0x7fff;
              piVar25 = piVar24;
              break;
            case 2:
              goto LAB_112a_13bd;
            case 3:
              FUN_278e_000f();
              if (DAT_27c4_5da8 == '\x01') {
                DAT_27c4_5da6 = DAT_27c4_5da6 | 1;
                FUN_223e_0334();
                iVar11 = FUN_2282_04ed();
              }
              else {
                iVar11 = FUN_223e_0303();
              }
              return iVar11;
            case 4:
              (&stack0x086c)[unaff_DI] = (&stack0x086c)[unaff_DI] | (byte)DAT_27c4_0564;
              uVar13 = param_3 - param_1;
              uVar14 = param_4 - param_2;
              uVar15 = FUN_27af_000a();
              uVar16 = FUN_27af_000a();
              if ((uVar13 != 0) || (uVar14 != 0)) {
                if ((0 < (int)uVar14) && ((uVar15 < uVar14 && (2 < uVar16)))) {
                  return 3;
                }
                if ((((int)uVar14 < 0) && (-uVar15 != uVar14 && (int)uVar15 <= (int)-uVar14)) &&
                   (2 < uVar16)) {
                  return 1;
                }
                if (((0 < (int)uVar13) && (uVar16 < uVar13)) && (2 < uVar15)) {
                  return 2;
                }
                if ((((int)uVar13 < 0) && (-uVar16 != uVar13 && (int)uVar16 <= (int)-uVar13)) &&
                   (2 < uVar15)) {
                  return 4;
                }
              }
              return 0;
            }
            goto LAB_1000_0039;
          }
        }
        else if (uStack_a == 1) {
          bVar10 = 0x31;
        }
      }
    }
    else {
      bVar10 = 1;
    }
    if (bVar10 == 0) {
      bVar10 = DAT_27c4_5a06;
    }
    if ((((((bVar10 == 0x18) && (DAT_27c4_0564 == 0)) || ((bVar10 == 0x15 && (DAT_27c4_0564 == 1))))
         || ((bVar10 == 0x1f && (DAT_27c4_0564 == 2)))) ||
        ((bVar10 == 0x24 && (DAT_27c4_0564 == 3)))) ||
       (((bVar10 == 0x1f && (DAT_27c4_0564 == 4)) || ((bVar10 == 0x1c && (uStack_a == 0)))))) {
      FUN_168f_0263();
    }
    if (((bVar10 == 0x31) || (bVar10 == 1)) || ((bVar10 == 0x1c && (uStack_a == 1)))) {
      FUN_112a_0569();
      DAT_27c4_5dae = DAT_27c4_5dae + -1;
      return 0;
    }
    if (((((DAT_27c4_5a04 & 8) != 0) || ((DAT_27c4_5a04 & 4) != 0)) || ((DAT_27c4_5a04 & 1) != 0))
       || (((DAT_27c4_5a04 & 2) != 0 || (bVar10 == 0xf)))) {
      bVar30 = true;
      uStack_a = (uint)(uStack_a == 0);
      if ((DAT_27c4_5da8 == '\x01') && (uStack_c != 0xffff)) {
        iVar11 = uStack_a * 10;
        DAT_27c4_5a14 = *(int *)(iVar11 + 0x460e) + *(int *)(iVar11 + 0x460a) >> 1;
        DAT_27c4_5a16 = *(int *)(iVar11 + 0x460c) + *(int *)(iVar11 + 0x4610) >> 1;
      }
    }
  } while( true );
code_r0x00010256:
  bVar30 = bVar10 < 9;
  uVar31 = bVar10 == 9;
  if ((bool)uVar31) {
LAB_1000_025a:
    bVar30 = false;
    uVar31 = true;
  }
  goto LAB_1000_0242;
  while( true ) {
    *(char **)pcVar23 = pcVar27;
    *(undefined2 *)(pcVar23 + 2) = extraout_DX;
    pcVar23 = pcVar23 + 4;
    do {
      pcVar4 = pcVar27;
      pcVar27 = pcVar27 + 1;
      iVar11 = iVar11 + -1;
    } while (iVar11 != 0 && *pcVar4 != '\0');
    if (*pcVar4 != '\0') break;
LAB_1000_02ae:
    if (iVar11 == 0) break;
  }
  pcVar23[0] = '\0';
  pcVar23[1] = '\0';
  (pcVar23 + 2)[0] = '\0';
  (pcVar23 + 2)[1] = '\0';
                    /* WARNING: Could not recover jumptable at 0x000102c9. Too many branches */
                    /* WARNING: Treating indirect jump as call */
  iVar11 = (*(code *)(ulong)uRam000101c8)();
  return iVar11;
  while (piVar24 = (int *)((int)piVar24 + 1), (char)*piVar25 != (char)_DAT_27c4_0075) {
LAB_1000_0039:
    iVar11 = DAT_27c4_0081;
    if (((*piVar25 == 0x3738) && ((char)piVar25[1] == '=')) &&
       (iVar11 = DAT_27c4_0081 + 1, ((byte)((uint)piVar25[1] >> 8) & 0xdf) == 0x59)) {
      iVar11 = DAT_27c4_0081 + 2;
    }
    do {
      DAT_27c4_0081 = iVar11;
      if (uVar13 == 0) break;
      uVar13 = uVar13 - 1;
      piVar2 = piVar25;
      piVar25 = (int *)((int)piVar25 + 1);
      iVar11 = DAT_27c4_0081;
    } while ((char)_DAT_27c4_0075 != (char)*piVar2);
    if (uVar13 == 0) goto LAB_1000_0099;
  }
  _DAT_27c4_0075 = (int *)CONCAT22(uVar29,(int *)-(uVar13 | 0x8000));
  DAT_27c4_0079 = (int)piVar24 * 4 + 0x10U & 0xfff0;
  if (DAT_27c4_5aec < 0x200) {
    DAT_27c4_5aec = 0x200;
  }
  bVar10 = 4;
  puVar26 = (undefined1 *)((DAT_27c4_5aec >> 4) + 1);
  if (&stack0xfffe + -unaff_SS < puVar26) {
LAB_1000_0099:
    iVar11 = FUN_1000_01af();
    return iVar11;
  }
  DAT_27c4_0089 = puVar26 + unaff_SS;
  iVar12 = (int)DAT_27c4_0089 - DAT_27c4_007b;
  pcVar7 = (code *)swi(0x21);
  DAT_27c4_008b._2_2_ = DAT_27c4_0089;
  (*pcVar7)();
  uVar29 = uRam000101c6;
  in_DX = in_DX << (bVar10 & 0x1f);
  puVar26 = (undefined1 *)&DAT_27c4_5d90;
  for (iVar11 = 0x5f6; iVar11 != 0; iVar11 = iVar11 + -1) {
    puVar3 = puVar26;
    puVar26 = puVar26 + 1;
    *puVar3 = 0;
  }
  *(undefined2 *)(in_DX + -2) = 0x1000;
  pcVar7 = DAT_27c4_5d7a;
  puVar17 = (undefined1 *)(in_DX + -4);
  *(undefined2 *)(in_DX + -4) = 0xd3;
  (*pcVar7)();
  *(undefined2 *)(puVar17 + -2) = 0x1000;
  puVar18 = puVar17 + -4;
  *(undefined2 *)(puVar17 + -4) = 0xd8;
  FUN_1000_01d0();
  *(undefined2 *)(puVar18 + -2) = 0x1000;
  *(undefined2 *)(puVar18 + -4) = 0xdd;
  FUN_1000_02ce();
  pcVar7 = (code *)swi(0x1a);
  (*pcVar7)();
  DAT_27c4_0083 = extraout_DX_00;
  DAT_27c4_0085 = iVar11;
  *(undefined2 *)(puVar18 + -2) = 0x1000;
  pcVar7 = DAT_27c4_5d7e;
  puVar19 = puVar18 + -4;
  *(undefined2 *)(puVar18 + -4) = 0xee;
  (*pcVar7)();
  *(undefined2 *)(puVar19 + -2) = DAT_27c4_0073;
  *(undefined2 *)(puVar19 + -4) = DAT_27c4_0071;
  *(undefined2 *)(puVar19 + -6) = DAT_27c4_006f;
  *(undefined2 *)(puVar19 + -8) = DAT_27c4_006d;
  *(undefined2 *)(puVar19 + -10) = DAT_27c4_006b;
  *(undefined2 *)(puVar19 + -0xc) = 0x1000;
  puVar20 = puVar19 + -0xe;
  *(undefined2 *)(puVar19 + -0xe) = 0x107;
  uVar29 = FUN_1062_09d4();
  *(undefined2 *)(puVar20 + -2) = uVar29;
  *(undefined2 *)(puVar20 + -4) = 0x1062;
  *(undefined2 *)(puVar20 + -6) = 0x10d;
  FUN_25a8_0006();
  uVar29 = uRam000101c6;
  *(undefined2 *)(puVar20 + -4) = 0x1000;
  *(undefined2 *)(puVar20 + -6) = 0x116;
  FUN_1000_0172();
  *(undefined2 *)(puVar20 + -4) = 0x1000;
  pcVar6 = (code *)*(undefined2 *)0x5d7c;
  puVar21 = puVar20 + -6;
  *(undefined2 *)(puVar20 + -6) = 0x11c;
  (*pcVar6)();
  pcVar7 = (code *)swi(0x21);
  (*pcVar7)();
  uVar8 = uRam000101c6;
  *(undefined2 *)(puVar21 + -2) = 0x1be;
  FUN_1000_01a7();
  *(undefined2 *)(puVar21 + -2) = 3;
  *(undefined2 *)(puVar21 + -4) = 0x1000;
  puVar22 = (uint *)(puVar21 + -6);
  *(undefined2 *)(puVar21 + -6) = 0x1c6;
  cVar9 = FUN_1000_010d();
  *(char *)(iVar12 + unaff_SI) = *(char *)(iVar12 + unaff_SI) + cVar9;
  *(char *)(iVar12 + unaff_SI) = *(char *)(iVar12 + unaff_SI) + cVar9;
  *(char *)(iVar12 + unaff_SI) = *(char *)(iVar12 + unaff_SI) + cVar9;
  *(char *)(iVar12 + unaff_SI) = *(char *)(iVar12 + unaff_SI) + cVar9;
  *(char *)(iVar12 + unaff_SI) = *(char *)(iVar12 + unaff_SI) + cVar9;
  uRam000101c8 = *puVar22;
  uRam000101ca = puVar22[1];
  uRam000101cc = uVar8;
  uVar29 = *(undefined2 *)&DAT_27c4_007b;
  pbVar1 = (byte *)((int)(undefined2 *)&DAT_27c4_007f + 1);
  pcVar23 = (char *)(*(int *)&DAT_27c4_0075 + 2);
  uVar13 = 1;
  if (2 < *(byte *)&DAT_27c4_007d) {
    uVar29 = *(undefined2 *)&DAT_27c4_0077;
    uVar13 = 0x7f;
    pcVar27 = pcVar23;
    do {
      if (uVar13 == 0) break;
      uVar13 = uVar13 - 1;
      pcVar4 = pcVar27;
      pcVar27 = pcVar27 + 1;
    } while (*pcVar4 != '\0');
    if (uVar13 == 0) goto LAB_1000_0286;
    uVar13 = uVar13 ^ 0x7f;
  }
  puVar26 = (undefined1 *)(*pbVar1 + 2 + uVar13 & 0xfffe);
  pcVar27 = (char *)((int)puVar22 + (2 - (int)puVar26));
  if (puVar26 <= puVar22 + 1) {
    *(uint *)(pcVar27 + -2) = uVar13;
    pcVar28 = pcVar27;
    while (uVar13 - 1 != 0) {
      pcVar5 = pcVar28;
      pcVar28 = pcVar28 + 1;
      pcVar4 = pcVar23;
      pcVar23 = pcVar23 + 1;
      *pcVar5 = *pcVar4;
      uVar13 = uVar13 - 1;
    }
    bVar30 = false;
    *pcVar28 = '\0';
    uVar31 = uVar13 == 0;
LAB_1000_0242:
    *(undefined2 *)(pcVar27 + -4) = 0x245;
    bVar10 = FUN_1000_025e();
    iVar11 = extraout_DX_01;
    if (bVar30 || (bool)uVar31) {
      do {
        uVar29 = uRam000101cc;
        if (bVar30) {
          iVar11 = *(int *)(pcVar27 + -2) + iVar11;
          *(uint *)&DAT_27c4_006b = uVar13;
          pcVar23 = pcVar27 + (uVar13 + 1) * -4;
          if (pcVar27 < (char *)((uVar13 + 1) * 4)) goto LAB_1000_0286;
          *(undefined2 *)&DAT_27c4_006d = pcVar23;
          *(undefined2 *)&DAT_27c4_006f = extraout_DX;
          goto LAB_1000_02ae;
        }
        *(undefined2 *)(pcVar27 + -4) = 0x24c;
        bVar10 = FUN_1000_025e();
        iVar11 = extraout_DX_02;
      } while (!bVar30 && !(bool)uVar31);
    }
    if ((bVar10 != 0x20) && (bVar10 != 0xd)) goto code_r0x00010256;
    goto LAB_1000_025a;
  }
LAB_1000_0286:
  iVar11 = FUN_1000_01af();
  return iVar11;
}

