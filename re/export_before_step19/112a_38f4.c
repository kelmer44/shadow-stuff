
/* WARNING: Instruction at (ram,0x00017290) overlaps instruction at (ram,0x0001728f)
    */
/* WARNING (jumptable): Unable to track spacebase fully for stack */
/* WARNING: Unable to track spacebase fully for stack */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

uint __cdecl16far FUN_112a_38f4(void)

{
  char *pcVar1;
  int *piVar2;
  byte *pbVar3;
  uint *puVar4;
  int *piVar5;
  char *pcVar6;
  code *pcVar7;
  uint *puVar8;
  code *pcVar9;
  undefined1 *puVar10;
  undefined2 *puVar11;
  char cVar12;
  byte bVar13;
  uint uVar14;
  uint uVar15;
  int iVar16;
  undefined2 uVar17;
  uint uVar18;
  uint uVar19;
  uint in_CX;
  undefined2 extraout_DX;
  undefined2 extraout_DX_00;
  int extraout_DX_01;
  int extraout_DX_02;
  undefined4 *puVar20;
  uint uVar21;
  uint uVar22;
  undefined4 *puVar23;
  undefined4 *puVar24;
  int iVar25;
  undefined1 *puVar26;
  int *piVar27;
  undefined1 *puVar28;
  undefined1 *puVar29;
  undefined1 *puVar30;
  undefined1 *puVar31;
  undefined1 *puVar32;
  uint *puVar33;
  int iVar34;
  uint unaff_BP;
  char *pcVar35;
  uint *unaff_SI;
  uint *puVar36;
  int *piVar37;
  int *piVar38;
  int iVar39;
  undefined1 *puVar40;
  char *pcVar41;
  char *pcVar42;
  uint *unaff_DI;
  undefined2 unaff_ES;
  undefined2 uVar43;
  int unaff_SS;
  bool bVar44;
  undefined1 uVar45;
  bool bVar46;
  bool bVar47;
  bool bVar48;
  undefined4 uVar49;
  uint in_stack_00000000;
  uint in_stack_00000002;
  
  DAT_27c4_60be = DAT_27c4_5a06;
  puVar20 = (undefined4 *)(uint)DAT_27c4_5a06;
  if ((undefined4 *)*(int *)(DAT_27c4_055a * 2 + 0x54c) == puVar20) {
    DAT_27c4_055a = DAT_27c4_055a + 1;
    uVar15 = FUN_112a_0006();
    return uVar15;
  }
  if (DAT_27c4_5a06 != 0) {
    DAT_27c4_055a = 0;
  }
  if (DAT_27c4_055a == 7) {
    FUN_256f_0091(10,10,DAT_27c4_5e82,DAT_27c4_5e84,0x9e3,0x27c4);
    DAT_27c4_055a = 0;
  }
  uVar15 = DAT_27c4_2e26;
  if ((DAT_27c4_5a0c & 1) != 0) {
    DAT_27c4_60be = 0xf;
  }
  uVar14 = DAT_27c4_60be - 0xf;
  if (0x18 < uVar14) {
    return uVar14;
  }
  bVar44 = (int)uVar14 < 0;
  puVar24 = (undefined4 *)(uVar14 * 2);
  bVar48 = bVar44 != (int)puVar24 < 0;
  bVar47 = (int)puVar24 < 0;
  bVar46 = puVar24 == (undefined4 *)0x0;
  uVar43 = 0x1000;
  cVar12 = (char)((uint)puVar24 >> 8);
  switch(uVar14) {
  case 0:
    if (bVar44 || bVar46) {
      piVar2 = (int *)((int)puVar24 + (int)unaff_SI + 1);
      *piVar2 = *piVar2 + uVar14;
      uVar43 = FUN_168f_0528(4,*(undefined2 *)(unaff_BP - 0x22),*(undefined2 *)(unaff_BP - 0x20));
      *(undefined2 *)(unaff_BP - 2) = puVar20;
      *(undefined2 *)(unaff_BP - 4) = uVar43;
    }
    uVar43 = FUN_1b34_0d5c(*(undefined2 *)(unaff_BP + 8));
    *(undefined2 *)(unaff_BP - 0x16) = puVar20;
    *(undefined2 *)(unaff_BP - 0x18) = uVar43;
    *(uint *)(unaff_BP - 0x10) = (uint)*(byte *)((int)*(undefined4 *)(unaff_BP - 0x18) + 1);
    *(int *)(unaff_BP - 0x18) = *(int *)(unaff_BP - 0x18) + 2;
    if (*(int *)(unaff_BP + 10) == 0) {
      FUN_2546_00f9();
    }
    else if (*(int *)(unaff_BP + 10) < 0) {
      FUN_207c_0483(-*(int *)(unaff_BP + 10),0,0);
    }
    else if (*(int *)(unaff_BP + 10) < 32000) {
      FUN_207c_0483(*(undefined2 *)(unaff_BP + 10),0,0);
    }
    else if (*(int *)(unaff_BP + 10) == 32000) {
      FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6);
    }
    FUN_24cb_000e(DAT_27c4_59f0,DAT_27c4_59f2);
    pcVar1 = _DAT_27c4_60dc;
    pcVar35 = (char *)_DAT_27c4_60dc;
    *(undefined2 *)(unaff_BP - 0x1a) = (int)((ulong)_DAT_27c4_60dc >> 0x10);
    *(undefined2 *)(unaff_BP - 0x1c) = pcVar35;
    iVar16 = DAT_27c4_3d5a;
    *(int *)(unaff_BP - 0xe) = DAT_27c4_3d5a;
    if (iVar16 != 0) {
      *(int *)(unaff_BP - 0xc) = (int)*pcVar1;
      _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 1);
      if (DAT_27c4_420c != *(int *)(unaff_BP - 0xc)) {
        FUN_1f04_000b(0,1);
        FUN_2436_000c(0x4602,0x27c4,*(undefined2 *)(unaff_BP - 0xc));
        DAT_27c4_420c = *(int *)(unaff_BP - 0xc);
      }
    }
    *(undefined2 *)(unaff_BP - 0x14) = 0;
    while (*(int *)(unaff_BP - 0x14) < *(int *)(unaff_BP + 0xc)) {
      FUN_168f_0000();
      if (DAT_27c4_3d5a != 0) {
        uVar43 = (undefined2)((ulong)*(undefined4 *)(unaff_BP - 0x1c) >> 0x10);
        DAT_27c4_60dc = (char *)*(undefined4 *)(unaff_BP - 0x1c);
        _DAT_27c4_60de = uVar43;
        *(int *)(unaff_BP - 0xe) = DAT_27c4_3d5a;
        DAT_27c4_60dc = (char *)((int)DAT_27c4_60dc + 1);
        *(int *)(unaff_BP - 10) = (int)*DAT_27c4_60dc;
        _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 1);
      }
      *(undefined2 *)(unaff_BP - 6) = 0;
      *(undefined2 *)(unaff_BP - 0x12) = 0;
      while (*(int *)(unaff_BP - 0x12) < *(int *)(unaff_BP - 0x10)) {
        FUN_24cb_000e(DAT_27c4_5e82,DAT_27c4_5e84);
        uVar43 = FUN_1b34_0d75(*(undefined2 *)(unaff_BP - 0x22),*(undefined2 *)(unaff_BP - 0x20),
                               *(undefined2 *)(unaff_BP - 0x18),*(undefined2 *)(unaff_BP - 0x16),
                               *(undefined2 *)(unaff_BP - 0x12),*(undefined2 *)(unaff_BP - 6),0);
        *(undefined2 *)(unaff_BP - 6) = uVar43;
        FUN_168f_0000();
        FUN_1b34_0caf();
        if (*(int *)(unaff_BP - 8) == 1) {
          *(undefined2 *)(unaff_BP - 8) = 2;
          FUN_1d54_0674();
        }
        FUN_2546_0109();
        if ((*(int *)(unaff_BP - 0xe) != 0) &&
           (*(int *)(unaff_BP - 0x12) == *(int *)(unaff_BP - 10))) {
          *(int *)(unaff_BP - 0xc) = (int)*_DAT_27c4_60dc;
          _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 2);
          if (DAT_27c4_2e10 != 0) {
            FUN_1fb1_0036();
          }
          *(int *)(unaff_BP - 0xe) = *(int *)(unaff_BP - 0xe) + -1;
          if (*(int *)(unaff_BP - 0xe) != 0) {
            *(int *)(unaff_BP - 10) = (int)*_DAT_27c4_60dc;
            _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 1);
          }
        }
        func_0x00016ec4();
        *(byte *)(unaff_BP - 0x1d) = DAT_27c4_5a06;
        if (*(int *)(unaff_BP - 6) != 0) {
          *(int *)(unaff_BP - 0x12) = *(int *)(unaff_BP - 0x12) + -1;
        }
        if (*(char *)(unaff_BP - 0x1d) == '\x1c') {
          *(undefined2 *)(unaff_BP - 0x12) = *(undefined2 *)(unaff_BP - 0x10);
          *(undefined2 *)(unaff_BP - 0x14) = *(undefined2 *)(unaff_BP + 0xc);
          if (DAT_27c4_3d50 != 0) {
            FUN_168f_1f9f();
          }
        }
        if (*(char *)(unaff_BP - 0x1d) == '\x01') {
          FUN_1dbc_0174();
        }
        *(int *)(unaff_BP - 0x12) = *(int *)(unaff_BP - 0x12) + 1;
      }
      *(int *)(unaff_BP - 0x14) = *(int *)(unaff_BP - 0x14) + 1;
    }
    FUN_238f_0067();
    if (*(int *)(unaff_BP - 8) != 0) {
      FUN_1d54_0674();
    }
    if (DAT_27c4_3d50 != 0) {
      FUN_1b34_077c();
    }
    FUN_1b34_1547();
    uVar15 = FUN_24cb_000e(DAT_27c4_5e82,DAT_27c4_5e84);
    return uVar15;
  case 1:
    iVar34 = (int)*(undefined4 *)((uint *)((int)puVar24 + (int)unaff_SI) + 0x32);
    while( true ) {
      if (bVar48 != bVar47) {
        DAT_27c4_60c4 = 100;
      }
      if (DAT_27c4_5eee < *(int *)(unaff_BP - 4)) {
        DAT_27c4_5eee = *(int *)(unaff_BP - 4);
      }
      *(undefined2 *)(iVar34 + -2) = *(undefined2 *)(unaff_BP + 8);
      *(undefined2 *)(iVar34 + -4) = *(undefined2 *)(unaff_BP + 6);
      *(undefined2 *)(iVar34 + -6) = uVar43;
      *(undefined2 *)(iVar34 + -8) = 0xb82c;
      uVar17 = FUN_1b34_03ab();
      *(undefined2 *)(unaff_BP + 8) = puVar20;
      *(undefined2 *)(unaff_BP + 6) = uVar17;
      if (*(int *)(unaff_BP - 4) != 0) {
        DAT_27c4_5ef0 = DAT_27c4_5ef0 + 1;
      }
      *(int *)(unaff_BP - 2) = *(int *)(unaff_BP - 2) + 1;
      if ((*(int *)(unaff_BP - 2) == 3) && (*(char *)*(undefined4 *)(unaff_BP + 6) != '*')) break;
      if (*(char *)*(undefined4 *)(unaff_BP + 6) == '*') goto LAB_1b34_0525;
      *(undefined2 *)(iVar34 + -2) = *(undefined2 *)(unaff_BP + 8);
      *(undefined2 *)(iVar34 + -4) = *(undefined2 *)(unaff_BP + 6);
      *(undefined2 *)(iVar34 + -6) = uVar43;
      uVar43 = 0x2529;
      *(undefined2 *)(iVar34 + -8) = 0xb7f9;
      iVar16 = FUN_2529_018e();
      *(int *)(unaff_BP - 4) = iVar16;
      puVar20 = (undefined4 *)(iVar16 % 4);
      DAT_27c4_60c4 = DAT_27c4_60c4 + iVar16 / 4;
      bVar48 = SBORROW2(DAT_27c4_60c4,100);
      bVar47 = (int)(DAT_27c4_60c4 - 100) < 0;
    }
    DAT_27c4_3d52 = 1;
LAB_1b34_0525:
    DAT_27c4_5e56 = (int)((ulong)*(undefined4 *)(unaff_BP + 6) >> 0x10);
    DAT_27c4_5e54 = (int)*(undefined4 *)(unaff_BP + 6);
    DAT_27c4_5eee = DAT_27c4_5eee >> 1;
    DAT_27c4_5ef0 = DAT_27c4_5ef0 * DAT_27c4_45fe;
    if (DAT_27c4_2e18 == 0) {
      DAT_27c4_60c4 = (int)DAT_27c4_60c4 >> 1;
    }
    if (DAT_27c4_2e18 == 2) {
      DAT_27c4_60c4 = DAT_27c4_60c4 + ((int)DAT_27c4_60c4 >> 1);
    }
    DAT_27c4_60e8 = DAT_27c4_60c4;
    return DAT_27c4_60c4;
  case 2:
    puVar10 = (undefined1 *)*puVar24;
    puVar26 = (undefined1 *)puVar10;
    pcVar9 = (code *)swi(0x21);
    puRam000101c6 = puVar20;
    uVar49 = (*pcVar9)();
    uVar43 = s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._40_2_;
    iVar16 = DAT_27c4_0002;
    uVar17 = (undefined2)((ulong)uVar49 >> 0x10);
    *(undefined2 *)&DAT_27c4_007d = (int)uVar49;
    *(undefined2 *)&DAT_27c4_007b = (int)((ulong)puVar10 >> 0x10);
    *(undefined2 *)(char *)&DAT_27c4_0077 = uVar43;
    *(int *)&DAT_27c4_0091 = iVar16;
    *(undefined2 *)&DAT_27c4_0081 = 0xffff;
    *(undefined2 *)(puVar26 + -2) = 0x2e;
    FUN_1000_012f();
    piVar2 = (int *)*(undefined4 *)&DAT_27c4_0075;
    uVar43 = (undefined2)((ulong)piVar2 >> 0x10);
    piVar37 = (int *)piVar2;
    uVar15 = 0x7fff;
    piVar38 = piVar37;
    do {
      if (((*piVar38 == 0x3738) && (iVar25 = piVar38[1], (char)iVar25 == '=')) &&
         (*(int *)&DAT_27c4_0081 = *(int *)&DAT_27c4_0081 + 1,
         ((byte)((uint)iVar25 >> 8) & 0xdf) == 0x59)) {
        *(int *)&DAT_27c4_0081 = *(int *)&DAT_27c4_0081 + 1;
      }
      do {
        if (uVar15 == 0) break;
        uVar15 = uVar15 - 1;
        piVar5 = piVar38;
        piVar38 = (int *)((int)piVar38 + 1);
      } while ((char)piVar2 != (char)*piVar5);
      if (uVar15 == 0) goto LAB_1000_0099;
      piVar37 = (int *)((int)piVar37 + 1);
    } while ((char)*piVar38 != (char)piVar2);
    *(int *)&DAT_27c4_0075 = -(uVar15 | 0x8000);
    *(uint *)&DAT_27c4_0079 = (int)piVar37 * 4 + 0x10U & 0xfff0;
    uVar15 = *(uint *)&DAT_27c4_5aec;
    if (uVar15 < 0x200) {
      uVar15 = 0x200;
      *(undefined2 *)&DAT_27c4_5aec = 0x200;
    }
    bVar13 = 4;
    uVar15 = (uVar15 >> 4) + 1;
    if ((uint)(iVar16 - unaff_SS) < uVar15) {
LAB_1000_0099:
      uVar15 = FUN_1000_01af();
      return uVar15;
    }
    iVar25 = uVar15 + unaff_SS;
    *(int *)&DAT_27c4_0089 = iVar25;
    *(int *)((int)(undefined4 *)&DAT_27c4_008b + 2) = iVar25;
    iVar25 = iVar25 - *(int *)&DAT_27c4_007b;
    piVar27 = (int *)(puVar26 + -2);
    *(uint *)(puVar26 + -2) = uVar15;
    pcVar9 = (code *)swi(0x21);
    (*pcVar9)();
    puVar20 = puRam000101c6;
    iVar39 = *piVar27 << (bVar13 & 0x1f);
    puVar40 = (undefined1 *)&DAT_27c4_5d90;
    for (iVar16 = 0x5f6; iVar16 != 0; iVar16 = iVar16 + -1) {
      puVar10 = puVar40;
      puVar40 = puVar40 + 1;
      *puVar10 = 0;
    }
    *(undefined2 *)(iVar39 + -2) = 0x1000;
    pcVar7 = (code *)*(undefined2 *)&DAT_27c4_5d7a;
    puVar28 = (undefined1 *)(iVar39 + -4);
    *(undefined2 *)(iVar39 + -4) = 0xd3;
    (*pcVar7)();
    *(undefined2 *)(puVar28 + -2) = 0x1000;
    puVar29 = puVar28 + -4;
    *(undefined2 *)(puVar28 + -4) = 0xd8;
    FUN_1000_01d0();
    *(undefined2 *)(puVar29 + -2) = 0x1000;
    *(undefined2 *)(puVar29 + -4) = 0xdd;
    FUN_1000_02ce();
    pcVar9 = (code *)swi(0x1a);
    (*pcVar9)();
    *(undefined2 *)&DAT_27c4_0083 = extraout_DX_00;
    *(int *)&DAT_27c4_0085 = iVar16;
    *(undefined2 *)(puVar29 + -2) = 0x1000;
    pcVar7 = (code *)*(undefined2 *)&DAT_27c4_5d7e;
    puVar30 = puVar29 + -4;
    *(undefined2 *)(puVar29 + -4) = 0xee;
    (*pcVar7)();
    *(undefined2 *)(puVar30 + -2) = *(undefined2 *)&DAT_27c4_0073;
    *(undefined2 *)(puVar30 + -4) = *(undefined2 *)&DAT_27c4_0071;
    *(undefined2 *)(puVar30 + -6) = *(undefined2 *)&DAT_27c4_006f;
    *(undefined2 *)(puVar30 + -8) = *(undefined2 *)&DAT_27c4_006d;
    *(undefined2 *)(puVar30 + -10) = *(undefined2 *)&DAT_27c4_006b;
    *(undefined2 *)(puVar30 + -0xc) = 0x1000;
    puVar31 = puVar30 + -0xe;
    *(undefined2 *)(puVar30 + -0xe) = 0x107;
    uVar43 = FUN_1062_09d4();
    *(undefined2 *)(puVar31 + -2) = uVar43;
    *(undefined2 *)(puVar31 + -4) = 0x1062;
    *(undefined2 *)(puVar31 + -6) = 0x10d;
    FUN_25a8_0006();
    puVar20 = puRam000101c6;
    *(undefined2 *)(puVar31 + -4) = 0x1000;
    *(undefined2 *)(puVar31 + -6) = 0x116;
    FUN_1000_0172();
    *(undefined2 *)(puVar31 + -4) = 0x1000;
    pcVar7 = (code *)*(undefined2 *)0x5d7c;
    puVar32 = puVar31 + -6;
    *(undefined2 *)(puVar31 + -6) = 0x11c;
    (*pcVar7)();
    pcVar9 = (code *)swi(0x21);
    (*pcVar9)();
    puVar20 = puRam000101c6;
    *(undefined2 *)(puVar32 + -2) = 0x1be;
    FUN_1000_01a7();
    *(undefined2 *)(puVar32 + -2) = 3;
    *(undefined2 *)(puVar32 + -4) = 0x1000;
    puVar33 = (uint *)(puVar32 + -6);
    *(undefined2 *)(puVar32 + -6) = 0x1c6;
    cVar12 = FUN_1000_010d();
    *(char *)(iVar25 + (int)unaff_SI) = *(char *)(iVar25 + (int)unaff_SI) + cVar12;
    *(char *)(iVar25 + (int)unaff_SI) = *(char *)(iVar25 + (int)unaff_SI) + cVar12;
    *(char *)(iVar25 + (int)unaff_SI) = *(char *)(iVar25 + (int)unaff_SI) + cVar12;
    *(char *)(iVar25 + (int)unaff_SI) = *(char *)(iVar25 + (int)unaff_SI) + cVar12;
    *(char *)(iVar25 + (int)unaff_SI) = *(char *)(iVar25 + (int)unaff_SI) + cVar12;
    uRam000101c8 = *puVar33;
    uRam000101ca = puVar33[1];
    puRam000101cc = puVar20;
    uVar43 = *(undefined2 *)&DAT_27c4_007b;
    pbVar3 = (byte *)((int)(undefined2 *)&DAT_27c4_007f + 1);
    pcVar35 = (char *)(*(int *)&DAT_27c4_0075 + 2);
    uVar15 = 1;
    if (2 < *(byte *)&DAT_27c4_007d) {
      uVar43 = *(undefined2 *)&DAT_27c4_0077;
      uVar15 = 0x7f;
      pcVar41 = pcVar35;
      do {
        if (uVar15 == 0) break;
        uVar15 = uVar15 - 1;
        pcVar1 = pcVar41;
        pcVar41 = pcVar41 + 1;
      } while (*pcVar1 != '\0');
      if (uVar15 == 0) goto LAB_1000_0286;
      uVar15 = uVar15 ^ 0x7f;
    }
    puVar40 = (undefined1 *)(*pbVar3 + 2 + uVar15 & 0xfffe);
    pcVar41 = (char *)((int)puVar33 + (2 - (int)puVar40));
    if (puVar40 <= puVar33 + 1) {
      *(uint *)(pcVar41 + -2) = uVar15;
      pcVar42 = pcVar41;
      while (uVar15 - 1 != 0) {
        pcVar6 = pcVar42;
        pcVar42 = pcVar42 + 1;
        pcVar1 = pcVar35;
        pcVar35 = pcVar35 + 1;
        *pcVar6 = *pcVar1;
        uVar15 = uVar15 - 1;
      }
      bVar44 = false;
      *pcVar42 = '\0';
      uVar45 = uVar15 == 0;
LAB_1000_0242:
      *(undefined2 *)(pcVar41 + -4) = 0x245;
      bVar13 = FUN_1000_025e();
      iVar16 = extraout_DX_01;
      if (bVar44 || (bool)uVar45) {
        do {
          puVar20 = puRam000101cc;
          if (bVar44) {
            iVar16 = *(int *)(pcVar41 + -2) + iVar16;
            *(uint *)&DAT_27c4_006b = uVar15;
            pcVar35 = pcVar41 + (uVar15 + 1) * -4;
            if (pcVar41 < (char *)((uVar15 + 1) * 4)) goto LAB_1000_0286;
            *(undefined2 *)&DAT_27c4_006d = pcVar35;
            *(undefined2 *)&DAT_27c4_006f = extraout_DX;
            goto LAB_1000_02ae;
          }
          *(undefined2 *)(pcVar41 + -4) = 0x24c;
          bVar13 = FUN_1000_025e();
          iVar16 = extraout_DX_02;
        } while (!bVar44 && !(bool)uVar45);
      }
      if ((bVar13 != 0x20) && (bVar13 != 0xd)) goto code_r0x00010256;
      goto LAB_1000_025a;
    }
LAB_1000_0286:
    uVar15 = FUN_1000_01af();
    return uVar15;
  default:
    *(char *)((uint *)((int)puVar24 + (int)unaff_SI) + -0x24) =
         (char)((uint *)((int)puVar24 + (int)unaff_SI))[-0x24] + (char)puVar20;
    *(uint *)((int)puVar24 + (int)unaff_SI) = *(uint *)((int)puVar24 + (int)unaff_SI) + uVar14;
    FUN_1062_007f(uVar14);
    uVar49 = FUN_1000_0395();
    DAT_27c4_00aa = (undefined2)((ulong)uVar49 >> 0x10);
    DAT_27c4_00a8 = (undefined2)uVar49;
    FUN_1062_007f(1);
    uVar49 = FUN_1000_0395();
    DAT_27c4_00ae = (undefined2)((ulong)uVar49 >> 0x10);
    DAT_27c4_00ac = (undefined2)uVar49;
    uVar43 = 0;
    DAT_27c4_5d96 = FUN_238f_000a();
    DAT_27c4_5d98 = uVar43;
    FUN_2699_000f(DAT_27c4_5e76,DAT_27c4_5e78);
    FUN_1d54_0674();
    FUN_168f_0ccd();
    FUN_1f8c_003f();
    DAT_27c4_5e14 = 0;
    DAT_27c4_5e14 = FUN_15ef_011b();
    if ((DAT_27c4_5e14 != 0) && (DAT_27c4_5e18 = FUN_2238_0039(), DAT_27c4_5e18 < 0x17)) {
      DAT_27c4_5e14 = 0;
    }
    if (DAT_27c4_5e14 != 0) {
      DAT_27c4_5e16 = FUN_2238_0040();
      DAT_27c4_5e7e = FUN_2238_0030();
      DAT_27c4_5e10 = CONCAT22(uVar43,DAT_27c4_5e7e);
      DAT_27c4_5e80 = uVar43;
      DAT_27c4_5e92 = DAT_27c4_5e7e;
      DAT_27c4_5e94 = uVar43;
      FUN_1f04_000b(0x15);
      FUN_2699_000f(DAT_27c4_5db4,DAT_27c4_5db6);
      FUN_238f_0067();
      FUN_2238_005b();
      FUN_2238_005b();
      FUN_2238_005b();
      FUN_2238_005b();
    }
    if (DAT_27c4_5e14 == 0) {
      FUN_1617_0103();
      FUN_168f_0263();
    }
    FUN_168f_0cb3();
    uVar15 = FUN_112a_0329();
    return uVar15;
  case 4:
    uVar15 = FUN_1b34_077c();
    return uVar15;
  case 5:
    *unaff_DI = *unaff_DI - (int)&stack0x0000;
    *(undefined2 *)(unaff_BP - 2) = *(undefined2 *)(unaff_BP + 0xc);
    *(undefined2 *)(unaff_BP - 4) = *(undefined2 *)(unaff_BP + 10);
    *(undefined2 *)(unaff_BP - 6) = DAT_27c4_59f2;
    *(undefined2 *)(unaff_BP - 8) = DAT_27c4_59f0;
    *(int *)(unaff_BP - 10) = *(int *)(unaff_BP + 8) + -1;
    *(undefined2 *)(unaff_BP - 0xc) = *(undefined2 *)(unaff_BP + 6);
    *(undefined2 *)(unaff_BP - 0xe) = 0x1000;
    *(undefined2 *)(unaff_BP - 0x10) = 0x451b;
    FUN_2529_0014();
    *(undefined2 *)(unaff_BP - 2) = *(undefined2 *)(unaff_BP + 0xc);
    *(undefined2 *)(unaff_BP - 4) = *(undefined2 *)(unaff_BP + 10);
    *(undefined2 *)(unaff_BP - 6) = DAT_27c4_59f2;
    *(undefined2 *)(unaff_BP - 8) = DAT_27c4_59f0;
    *(int *)(unaff_BP - 10) = *(int *)(unaff_BP + 8) + 1;
    *(int *)(unaff_BP - 0xc) = *(int *)(unaff_BP + 6) + -1;
    *(undefined2 *)(unaff_BP - 0xe) = 0x2529;
    *(undefined2 *)(unaff_BP - 0x10) = 0x453a;
    FUN_2529_0014();
    *(undefined2 *)(unaff_BP - 2) = *(undefined2 *)(unaff_BP + 0xc);
    *(undefined2 *)(unaff_BP - 4) = *(undefined2 *)(unaff_BP + 10);
    *(undefined2 *)(unaff_BP - 6) = DAT_27c4_59f2;
    *(undefined2 *)(unaff_BP - 8) = DAT_27c4_59f0;
    *(int *)(unaff_BP - 10) = *(int *)(unaff_BP + 8) + -1;
    *(int *)(unaff_BP - 0xc) = *(int *)(unaff_BP + 6) + -1;
    *(undefined2 *)(unaff_BP - 0xe) = 0x2529;
    *(undefined2 *)(unaff_BP - 0x10) = 0x4559;
    FUN_2529_0014();
    *(undefined2 *)(unaff_BP - 2) = *(undefined2 *)(unaff_BP + 0xe);
    *(undefined2 *)(unaff_BP - 4) = 0x2529;
    *(undefined2 *)(unaff_BP - 6) = 0x4563;
    FUN_1b34_0324();
    *(undefined2 *)(unaff_BP - 2) = *(undefined2 *)(unaff_BP + 0xc);
    *(undefined2 *)(unaff_BP - 4) = *(undefined2 *)(unaff_BP + 10);
    *(undefined2 *)(unaff_BP - 6) = DAT_27c4_59f2;
    *(undefined2 *)(unaff_BP - 8) = DAT_27c4_59f0;
    *(undefined2 *)(unaff_BP - 10) = *(undefined2 *)(unaff_BP + 8);
    *(undefined2 *)(unaff_BP - 0xc) = *(undefined2 *)(unaff_BP + 6);
    *(undefined2 *)(unaff_BP - 0xe) = 0x1b34;
    *(undefined2 *)(unaff_BP - 0x10) = (char *)s_The_End_27c4_457a + 4;
    uVar15 = FUN_2529_0014();
    return uVar15;
  case 6:
switchD_1000_4c0a_caseD_6:
    uVar49 = *(undefined4 *)((int)unaff_DI + unaff_BP + 0xc38b);
    uVar43 = (undefined2)((ulong)uVar49 >> 0x10);
    unaff_BP = (uint)uVar49;
    puVar36 = unaff_DI + 1;
    *unaff_DI = uVar14;
    *(int *)&UNK_27c4_4b22 = *(int *)&UNK_27c4_4b22 + 1;
    piVar2 = (int *)&UNK_27c4_4b20;
    *piVar2 = *piVar2 + -1;
    iVar16 = *piVar2;
    uVar14 = in_stack_00000000;
    uVar15 = in_stack_00000002;
    do {
      if (iVar16 == 0) {
        puVar8 = (uint *)*(undefined2 *)&UNK_27c4_4668;
        *puVar36 = *puVar8;
        puVar36[1] = puVar8[1];
        uVar15 = *(uint *)&UNK_27c4_4666;
        *(undefined2 *)&UNK_27c4_4666 = *(undefined2 *)&UNK_27c4_4668;
        *(uint *)&UNK_27c4_4668 = uVar15;
        return uVar15;
      }
      puVar8 = unaff_SI + 1;
      in_stack_00000002 = *unaff_SI;
      unaff_SI = unaff_SI + 2;
      in_stack_00000000 = *puVar8;
      if ((int)unaff_BP < (int)uVar15) {
        if ((int)in_stack_00000002 <= (int)unaff_BP) goto code_r0x0001ff2a;
      }
      else {
        *puVar36 = uVar15;
        puVar36[1] = uVar14;
        puVar36 = puVar36 + 2;
        *(int *)&UNK_27c4_4b22 = *(int *)&UNK_27c4_4b22 + 1;
        if ((int)unaff_BP < (int)in_stack_00000002) goto code_r0x0001ff2a;
      }
      piVar2 = (int *)&UNK_27c4_4b20;
      *piVar2 = *piVar2 + -1;
      iVar16 = *piVar2;
      uVar14 = in_stack_00000000;
      uVar15 = in_stack_00000002;
    } while( true );
  case 7:
                    /* WARNING: Could not recover jumptable at 0x0001f648. Too many branches */
                    /* WARNING: Treating indirect jump as call */
    uVar15 = (*(code *)*unaff_SI)();
    return uVar15;
  case 8:
    *(int *)(unaff_BP + (int)unaff_DI) =
         *(int *)(unaff_BP + (int)unaff_DI) - CONCAT11((char)(uVar14 >> 8),(char)uVar14 + -0x66);
    FUN_168f_09a9();
    FUN_1b34_0324();
    FUN_18dd_1ce6();
    DAT_27c4_2df2 = 0;
    DAT_27c4_2dfa = 0;
    DAT_27c4_2df8 = 0xffff;
    FUN_168f_0f3a();
    FUN_18dd_0154();
    FUN_18dd_0125();
    FUN_168f_0484(1);
    FUN_168f_0fd9(0);
    uVar15 = FUN_168f_1ef4(0,0xa0);
    DAT_27c4_2e6e = 99;
    return uVar15;
  case 9:
    do {
      puVar23 = puVar20;
      uVar15 = uVar14;
      if ((int)unaff_BP < (int)in_CX) {
        if ((int)unaff_BP < (int)uVar15) goto DAT_1fc3_03d8;
DAT_1fc3_03e8:
        puVar36 = unaff_DI + 1;
        *unaff_DI = (int)(((long)(int)-(in_CX - unaff_BP) * (long)((int)puVar23 - (int)puVar24)) /
                         (long)(int)(uVar15 - in_CX)) + (int)puVar24;
        unaff_DI = unaff_DI + 2;
        *puVar36 = unaff_BP;
        UNK_27c4_4b22 = UNK_27c4_4b22 + 1;
        UNK_27c4_4b20 = UNK_27c4_4b20 + -1;
        if (UNK_27c4_4b20 == 0) goto code_r0x00020039;
      }
      else {
        *unaff_DI = (uint)puVar24;
        unaff_DI[1] = in_CX;
        unaff_DI = unaff_DI + 2;
        UNK_27c4_4b22 = UNK_27c4_4b22 + 1;
        if ((int)unaff_BP < (int)uVar15) goto DAT_1fc3_03e8;
DAT_1fc3_03d8:
        UNK_27c4_4b20 = UNK_27c4_4b20 + -1;
        if (UNK_27c4_4b20 == 0) {
          UNK_27c4_4b20 = 0;
code_r0x00020039:
          puVar36 = UNK_27c4_4668 + 1;
          *unaff_DI = *UNK_27c4_4668;
          unaff_DI[1] = *puVar36;
          uVar15 = UNK_27c4_4666;
          *(undefined2 *)&UNK_27c4_4666 = UNK_27c4_4668;
          *(uint *)&UNK_27c4_4668 = uVar15;
          return uVar15;
        }
      }
      puVar4 = unaff_SI;
      puVar36 = unaff_SI + 1;
      unaff_SI = unaff_SI + 2;
      uVar14 = *puVar36;
      in_CX = uVar15;
      puVar20 = (undefined4 *)*puVar4;
      puVar24 = puVar23;
    } while( true );
  case 10:
    iVar16 = CONCAT11((char)((int)uVar14 % (int)cVar12),(char)((int)uVar14 / (int)cVar12));
    while( true ) {
      *(int *)(*(int *)(unaff_BP - 2) * 10 + 0x436a) = iVar16;
      *(int *)(*(int *)(unaff_BP - 2) * 10 + 0x436c) = DAT_27c4_5e58 + 10;
      *(int *)(*(int *)(unaff_BP - 2) * 10 + 0x436e) =
           *(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + 2;
      *(int *)(*(int *)(unaff_BP - 2) * 10 + 0x4370) = *(int *)(unaff_BP - 2);
      if (*(uint *)(unaff_BP - 2) == DAT_27c4_3d56) {
        FUN_2524_000e(DAT_27c4_5e58 + -3,*(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + -0xb,
                      DAT_27c4_5e58 + 0xb,*(uint *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + 3,
                      DAT_27c4_463e);
      }
      else {
        FUN_2524_000e(DAT_27c4_5e58 + -3,*(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + -0xb,
                      DAT_27c4_5e58 + 0xb,*(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + 3,0x58);
      }
      FUN_1b34_0324(0x5e);
      FUN_2529_0014(DAT_27c4_5e58,*(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + -8,DAT_27c4_59f0,
                    DAT_27c4_59f2,(undefined1 *)&DAT_27c4_4639,0x27c4);
      DAT_27c4_4639 = DAT_27c4_4639 + '\x01';
      *(int *)(unaff_BP - 2) = *(int *)(unaff_BP - 2) + 1;
      if (DAT_27c4_5e66 <= *(int *)(unaff_BP - 2)) break;
      FUN_24ff_002a(DAT_27c4_5e58 + -2,*(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + -10,
                    DAT_27c4_5e58 + 10,*(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + 2,0x54);
      *(int *)(*(int *)(unaff_BP - 2) * 10 + 0x4368) = DAT_27c4_5e58 + -2;
      iVar16 = *(int *)(unaff_BP - 2) * 0x10 + DAT_27c4_5e5a + -10;
    }
    if (DAT_27c4_3d56 != DAT_27c4_463c) {
      if (DAT_27c4_3d56 != 0xffff) {
        FUN_1f04_0428(((undefined2 *)&DAT_27c4_5e9a)[DAT_27c4_3d56 * 5]);
      }
      DAT_27c4_463c = DAT_27c4_3d56;
    }
    return DAT_27c4_3d56;
  case 0xb:
    if (bVar46 || bVar48 != bVar47) goto code_r0x0001c03b;
    do {
      uVar14 = 0x28;
code_r0x0001c03b:
      FUN_2004_001b(uVar14);
      FUN_2004_0096(0x28,*(undefined2 *)(unaff_BP - 2));
      while( true ) {
        FUN_2546_0109();
        uVar15 = func_0x00016ec4(0x2546);
        *(int *)(unaff_BP - 2) = *(int *)(unaff_BP - 2) + 0x28;
        if (0x13f < *(int *)(unaff_BP - 2)) {
          return uVar15;
        }
        if (*(int *)(unaff_BP + 6) == -1) break;
        FUN_2004_0059(0x28);
        FUN_2004_00dd(0x28,*(undefined2 *)(unaff_BP - 2));
      }
    } while( true );
  case 0xd:
    func_0x00016f3b();
    pcVar1 = (char *)((int)puVar24 + (int)unaff_DI + -1);
    *pcVar1 = -*pcVar1;
    do {
                    /* WARNING: Do nothing block with infinite loop */
    } while( true );
  case 0xe:
    goto switchD_1000_4c0a_caseD_e;
  case 0xf:
    uVar15 = *(uint *)((int)puVar24 + (int)unaff_SI);
    pcVar1 = (char *)((int)unaff_DI + DAT_27c4_60be + 0x8ec9);
    *pcVar1 = *pcVar1 + (char)in_CX + CARRY2(unaff_BP,*(uint *)((int)puVar24 + (int)unaff_SI));
    return unaff_BP + uVar15;
  case 0x10:
    pcVar1 = (char *)((int)unaff_DI + unaff_BP + 0x8ed8);
    *pcVar1 = *pcVar1 + (char)in_CX + bVar44;
    return uVar14;
  case 0x11:
    DAT_27c4_078b = 0;
    do {
      FUN_207c_0483(*(undefined2 *)
                     ((*(int *)(unaff_BP - 0xc) * 3 + *(int *)(unaff_BP - 0xe)) * 0x2c + 0x29a2 +
                     ((*(int *)(unaff_BP - 10) + -1) * 3 + 3) * 2),
                    *(int *)((*(int *)(unaff_BP - 0xc) * 3 + *(int *)(unaff_BP - 0xe)) * 0x2c +
                             0x29a2 + ((*(int *)(unaff_BP - 10) + -1) * 3 + 1) * 2) +
                    *(int *)(unaff_BP - 0xe) * 0x30 + 0x58,
                    *(int *)((*(int *)(unaff_BP - 0xc) * 3 + *(int *)(unaff_BP - 0xe)) * 0x2c +
                             0x29a2 + ((*(int *)(unaff_BP - 10) + -1) * 3 + 2) * 2) +
                    *(int *)(unaff_BP - 0xc) * 0x30 + 0xc,DAT_27c4_5e02,DAT_27c4_5e04);
      *(int *)(unaff_BP - 10) = *(int *)(unaff_BP - 10) + 1;
      while (*(int *)((*(int *)(unaff_BP - 0xc) * 3 + *(int *)(unaff_BP - 0xe)) * 0x2c + 0x29a2) <
             *(int *)(unaff_BP - 10)) {
        *(int *)(unaff_BP - 0xc) = *(int *)(unaff_BP - 0xc) + 1;
        while (2 < *(int *)(unaff_BP - 0xc)) {
          *(int *)(unaff_BP - 0xe) = *(int *)(unaff_BP - 0xe) + 1;
          if (2 < *(int *)(unaff_BP - 0xe)) {
            FUN_247b_01b0(0,0x13f);
            uVar15 = FUN_247b_01c3(0,199);
            return uVar15;
          }
          *(undefined2 *)(unaff_BP - 0xc) = 0;
        }
        FUN_247b_01b0(*(int *)(unaff_BP - 0xe) * 0x30 + 0x58,*(int *)(unaff_BP - 0xe) * 0x30 + 0x80)
        ;
        FUN_247b_01c3(*(int *)(unaff_BP - 0xc) * 0x30 + 0xc,*(int *)(unaff_BP - 0xc) * 0x30 + 0x34);
        *(undefined2 *)(unaff_BP - 10) = 1;
      }
    } while( true );
  case 0x12:
    FUN_2315_0191(*(undefined2 *)(unaff_BP - 8),*(undefined2 *)(unaff_BP - 6),unaff_BP - 0x14);
    uVar15 = *(int *)(unaff_BP + 8) * 4;
    FUN_2315_0006(*(undefined2 *)(unaff_BP - 8),*(undefined2 *)(unaff_BP - 6),
                  uVar15 + *(uint *)(unaff_BP - 0x18),
                  ((int)uVar15 >> 0xf) + *(int *)(unaff_BP - 0x16) +
                  (uint)CARRY2(uVar15,*(uint *)(unaff_BP - 0x18)),0xffff);
    FUN_2315_0191(*(undefined2 *)(unaff_BP - 8),*(undefined2 *)(unaff_BP - 6),unaff_BP - 0x10);
    FUN_2315_0191(*(undefined2 *)(unaff_BP - 8),*(undefined2 *)(unaff_BP - 6),unaff_BP - 0xc);
    FUN_2315_0006(*(undefined2 *)(unaff_BP - 8),*(undefined2 *)(unaff_BP - 6),
                  *(uint *)(unaff_BP - 0x18) + *(uint *)(unaff_BP - 0x10),
                  *(int *)(unaff_BP - 0x16) + *(int *)(unaff_BP - 0xe) +
                  (uint)CARRY2(*(uint *)(unaff_BP - 0x18),*(uint *)(unaff_BP - 0x10)),0xffff);
    uVar15 = *(uint *)(unaff_BP - 0xc) - *(uint *)(unaff_BP - 0x10);
    iVar16 = uVar15 + 1;
    *(int *)(unaff_BP - 2) =
         ((*(int *)(unaff_BP - 10) - *(int *)(unaff_BP - 0xe)) -
         (uint)(*(uint *)(unaff_BP - 0xc) < *(uint *)(unaff_BP - 0x10))) + (uint)(0xfffe < uVar15);
    *(int *)(unaff_BP - 4) = iVar16;
    FUN_2315_0191(*(undefined2 *)(unaff_BP - 8),*(undefined2 *)(unaff_BP - 6),
                  *(undefined2 *)(unaff_BP + 10),*(undefined2 *)(unaff_BP + 0xc),iVar16);
    FUN_2315_022d(*(undefined2 *)(unaff_BP - 8));
    FUN_168f_09d2(*(undefined2 *)(unaff_BP + 10),*(undefined2 *)(unaff_BP + 0xc),
                  *(undefined2 *)(unaff_BP - 4),*(undefined2 *)(unaff_BP - 2),
                  *(int *)(unaff_BP - 0x10) - *(int *)(unaff_BP - 0x14));
    return *(uint *)(unaff_BP - 4);
  case 0x13:
    break;
  case 0x14:
    puVar36 = unaff_SI + 1;
    uVar15 = *unaff_SI;
    do {
      while( true ) {
        puVar8 = puVar36 + 1;
        uVar19 = *puVar36;
        puVar36 = puVar36 + 2;
        uVar22 = *puVar8;
        if ((int)uVar14 < (int)unaff_BP) break;
        *unaff_DI = uVar14;
        unaff_DI[1] = uVar15;
        unaff_DI = unaff_DI + 2;
        UNK_27c4_4b22 = UNK_27c4_4b22 + 1;
        if ((int)uVar19 < (int)unaff_BP) goto code_r0x0001feae;
code_r0x0001fe9e:
        UNK_27c4_4b20 = UNK_27c4_4b20 + -1;
        uVar14 = uVar19;
        uVar15 = uVar22;
        if (UNK_27c4_4b20 == 0) {
          UNK_27c4_4b20 = 0;
          goto code_r0x0001fed9;
        }
      }
      if ((int)uVar19 < (int)unaff_BP) goto code_r0x0001fe9e;
code_r0x0001feae:
      uVar18 = uVar19;
      uVar21 = uVar22;
      if ((int)uVar19 <= (int)uVar14) {
        uVar18 = uVar14;
        uVar14 = uVar19;
        uVar21 = uVar15;
        uVar15 = uVar22;
      }
      puVar8 = unaff_DI + 1;
      *unaff_DI = unaff_BP;
      unaff_DI = unaff_DI + 2;
      *puVar8 = uVar15 + (int)(((long)(int)-(uVar14 - unaff_BP) * (long)(int)(uVar21 - uVar15)) /
                              (long)(int)(uVar18 - uVar14));
      UNK_27c4_4b22 = UNK_27c4_4b22 + 1;
      UNK_27c4_4b20 = UNK_27c4_4b20 + -1;
      uVar14 = uVar19;
      uVar15 = uVar22;
    } while (UNK_27c4_4b20 != 0);
code_r0x0001fed9:
    puVar36 = UNK_27c4_4668 + 1;
    *unaff_DI = *UNK_27c4_4668;
    unaff_DI[1] = *puVar36;
    uVar15 = UNK_27c4_4666;
    *(undefined2 *)&UNK_27c4_4666 = UNK_27c4_4668;
    *(uint *)&UNK_27c4_4668 = uVar15;
    return uVar15;
  case 0x15:
    *(int *)(unaff_BP - 4) = *(int *)(unaff_BP + 6) / 10 + 0x30;
    iVar16 = *(int *)(unaff_BP + 6);
    *(int *)(unaff_BP - 2) = iVar16 % 10 + 0x30;
    uVar43 = (undefined2)((ulong)_DAT_27c4_422e >> 0x10);
    iVar25 = (int)_DAT_27c4_422e;
    *(undefined1 *)(iVar25 + 1) = *(undefined1 *)(unaff_BP - 4);
    *(undefined1 *)(iVar25 + 2) = *(undefined1 *)(unaff_BP - 2);
    uVar43 = (undefined2)((ulong)DAT_27c4_4232 >> 0x10);
    iVar25 = (int)DAT_27c4_4232;
    *(undefined1 *)(iVar25 + 1) = *(undefined1 *)(unaff_BP - 4);
    *(undefined1 *)(iVar25 + 2) = *(undefined1 *)(unaff_BP - 2);
    uVar43 = (undefined2)((ulong)_DAT_27c4_4236 >> 0x10);
    iVar25 = (int)_DAT_27c4_4236;
    *(undefined1 *)(iVar25 + 1) = *(undefined1 *)(unaff_BP - 4);
    uVar45 = *(undefined1 *)(unaff_BP - 2);
    *(undefined1 *)(iVar25 + 2) = uVar45;
    return CONCAT11((char)((uint)(iVar16 / 10) >> 8),uVar45);
  case 0x16:
    if (in_CX != 1) {
      if (*(int *)(unaff_BP + 6) == 2) {
        *(int *)*(undefined4 *)(unaff_BP + 0xc) =
             *(int *)*(undefined4 *)(unaff_BP + 0xc) + DAT_27c4_2e26;
        uVar14 = uVar15;
      }
      uVar15 = DAT_27c4_2e24;
      if (*(int *)(unaff_BP + 6) == 3) {
        *(int *)*(undefined4 *)(unaff_BP + 8) =
             *(int *)*(undefined4 *)(unaff_BP + 8) - DAT_27c4_2e24;
        uVar14 = uVar15;
      }
      uVar15 = DAT_27c4_2e26;
      if (*(int *)(unaff_BP + 6) == 4) {
        *(int *)*(undefined4 *)(unaff_BP + 0xc) =
             *(int *)*(undefined4 *)(unaff_BP + 0xc) - DAT_27c4_2e26;
        uVar14 = uVar15;
      }
      return uVar14;
    }
    cRam0002f43f = cRam0002f43f << 4;
    iVar16 = FUN_1b34_0d5c(*(undefined2 *)((int)*(undefined4 *)(unaff_BP - 4) + 0xc),
                           *(undefined2 *)
                            (CONCAT11(cVar12 + (char)((uint)puVar20 >> 8),(char)puVar24) + 2));
    *(undefined2 *)(unaff_BP - 8) = puVar20;
    *(int *)(unaff_BP - 10) = iVar16 + 2;
    unaff_ES = (undefined2)((ulong)*(undefined4 *)(unaff_BP - 10) >> 0x10);
    puVar24 = (undefined4 *)
              ((int)*(undefined4 *)(unaff_BP - 10) +
              (*(int *)((int)*(undefined4 *)(unaff_BP - 4) + 0xe) * 4 + 2) * 2);
    break;
  case 0x17:
    FUN_2529_0014(*(int *)(unaff_BP - 8) + 0xb,*(int *)(unaff_BP - 6) + 0xb);
    FUN_1b34_0324();
    FUN_2529_0014(*(int *)(unaff_BP - 8) + 10,*(int *)(unaff_BP - 6) + 10);
    FUN_2546_0109();
    uVar15 = FUN_112a_0006();
    do {
      if (DAT_27c4_5a06 != 0) {
        return uVar15;
      }
    } while (DAT_27c4_5a0c == 0);
    return uVar15;
  case 0x18:
    if (in_CX == 1 || bVar46) {
      *(int *)(unaff_BP - 0xc) = *(int *)(unaff_BP - 0xc) + 8;
      *(undefined2 *)(unaff_BP - 4) = 0;
      while (*(int *)(unaff_BP - 4) < *(int *)(unaff_BP - 2)) {
        puVar10 = (undefined1 *)*(undefined4 *)(unaff_BP - 8);
        *puVar10 = *(undefined1 *)*(undefined4 *)(unaff_BP - 0xc);
        *(int *)(unaff_BP - 8) = *(int *)(unaff_BP - 8) + 1;
        *(undefined1 *)*(undefined2 *)(unaff_BP - 8) = 0x10;
        *(int *)(unaff_BP - 8) = *(int *)(unaff_BP - 8) + 1;
        *(int *)(unaff_BP - 0xc) = *(int *)(unaff_BP - 0xc) + 8;
        *(int *)(unaff_BP - 4) = *(int *)(unaff_BP - 4) + 1;
      }
      DAT_27c4_34de = *(undefined1 *)(unaff_BP - 2);
      uVar14 = CONCAT11((char)((uint)*(int *)(unaff_BP - 4) >> 8),DAT_27c4_34de);
    }
    else {
      pcVar1 = (char *)((int)unaff_SI + unaff_BP + 0x34df);
      *pcVar1 = *pcVar1 + '\x01';
    }
    return uVar14;
  }
  *(undefined2 *)(unaff_BP - 0xe) = *(undefined2 *)puVar24;
  *(undefined2 *)(unaff_BP - 0xc) =
       *(undefined2 *)
        ((int)*(undefined4 *)(unaff_BP - 10) +
        (*(int *)((int)*(undefined4 *)(unaff_BP - 4) + 0xe) * 4 + 3) * 2);
  FUN_168f_1953(*(undefined2 *)((int)*(undefined4 *)(unaff_BP - 4) + 8),unaff_BP - 0xe);
  *(int *)(unaff_BP - 0x12) = *(int *)(unaff_BP - 0x12) + *(int *)(unaff_BP - 0xe);
  *(int *)(unaff_BP - 0x10) = *(int *)(unaff_BP - 0x10) + *(int *)(unaff_BP - 0xc);
  iVar16 = (int)*(undefined4 *)(unaff_BP - 4);
  if ((*(uint *)(iVar16 + 0x22) & 3) != 0) {
    FUN_168f_186c(iVar16,*(undefined2 *)(unaff_BP - 2),unaff_BP - 0x12);
  }
  uVar43 = (undefined2)((ulong)*(undefined4 *)(unaff_BP - 4) >> 0x10);
  iVar16 = (int)*(undefined4 *)(unaff_BP - 4);
  if (*(char *)(iVar16 + 0x17) != '\b') {
    iVar16 = FUN_1cc6_06d0(*(undefined2 *)(unaff_BP + 6),*(undefined2 *)(unaff_BP - 0x12),
                           *(undefined2 *)(unaff_BP - 0x10),*(undefined1 *)(iVar16 + 0x15),
                           *(undefined1 *)(iVar16 + 0x16),*(undefined2 *)(iVar16 + 8));
    *(int *)(unaff_BP - 6) = iVar16;
    if (iVar16 == 0) {
      unaff_ES = (undefined2)((ulong)*(undefined4 *)(unaff_BP - 4) >> 0x10);
      puVar24 = (undefined4 *)(undefined4 *)*(undefined4 *)(unaff_BP - 4);
switchD_1000_4c0a_caseD_e:
      *(undefined1 *)((int)puVar24 + 0x17) = 0;
    }
    else {
      iVar16 = FUN_1cc6_0766(*(undefined2 *)(unaff_BP - 4),*(undefined2 *)(unaff_BP - 2),
                             *(undefined2 *)(unaff_BP + 6),iVar16);
      *(int *)(unaff_BP - 6) = iVar16;
      if (iVar16 == 0) {
        return 0;
      }
    }
  }
  puVar11 = (undefined2 *)*(undefined4 *)(unaff_BP - 4);
  *puVar11 = *(undefined2 *)(unaff_BP - 0x12);
  ((undefined2 *)puVar11)[1] = *(undefined2 *)(unaff_BP - 0x10);
  return 1;
code_r0x0001ff2a:
  uVar19 = in_stack_00000002;
  uVar22 = in_stack_00000000;
  if ((int)in_stack_00000002 <= (int)uVar15) {
    uVar19 = uVar15;
    uVar15 = in_stack_00000002;
    uVar22 = uVar14;
    uVar14 = in_stack_00000000;
  }
  uVar14 = uVar14 + (int)(((long)(int)-(uVar15 - unaff_BP) * (long)(int)(uVar22 - uVar14)) /
                         (long)(int)(uVar19 - uVar15));
  unaff_DI = puVar36 + 1;
  *puVar36 = unaff_BP;
  goto switchD_1000_4c0a_caseD_6;
code_r0x00010256:
  bVar44 = bVar13 < 9;
  uVar45 = bVar13 == 9;
  if ((bool)uVar45) {
LAB_1000_025a:
    bVar44 = false;
    uVar45 = true;
  }
  goto LAB_1000_0242;
  while( true ) {
    *(char **)pcVar35 = pcVar41;
    *(undefined2 *)(pcVar35 + 2) = extraout_DX;
    pcVar35 = pcVar35 + 4;
    do {
      pcVar1 = pcVar41;
      pcVar41 = pcVar41 + 1;
      iVar16 = iVar16 + -1;
    } while (iVar16 != 0 && *pcVar1 != '\0');
    if (*pcVar1 != '\0') break;
LAB_1000_02ae:
    if (iVar16 == 0) break;
  }
  pcVar35[0] = '\0';
  pcVar35[1] = '\0';
  (pcVar35 + 2)[0] = '\0';
  (pcVar35 + 2)[1] = '\0';
                    /* WARNING: Could not recover jumptable at 0x000102c9. Too many branches */
                    /* WARNING: Treating indirect jump as call */
  uVar15 = (*(code *)(ulong)uRam000101c8)();
  return uVar15;
}

