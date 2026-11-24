
/* WARNING (jumptable): Stack frame is not setup normally: Input value of stackpointer is not used
    */
/* WARNING: Stack frame is not setup normally: Input value of stackpointer is not used */
/* WARNING: This function may have set the stack pointer */

void entry(void)

{
  byte *pbVar1;
  int *piVar2;
  undefined1 *puVar3;
  char *pcVar4;
  char *pcVar5;
  code *pcVar6;
  code *pcVar7;
  int *piVar8;
  char cVar9;
  byte bVar10;
  uint uVar11;
  int iVar12;
  undefined2 uVar13;
  undefined2 extraout_DX;
  undefined2 extraout_DX_00;
  int extraout_DX_01;
  int extraout_DX_02;
  int iVar14;
  char *pcVar15;
  int *piVar16;
  undefined1 *puVar17;
  undefined1 *puVar18;
  undefined1 *puVar19;
  undefined1 *puVar20;
  undefined1 *puVar21;
  uint *puVar22;
  int unaff_SI;
  char *pcVar23;
  int *piVar24;
  int *piVar25;
  uint uVar26;
  int iVar27;
  undefined1 *puVar28;
  char *pcVar29;
  char *pcVar30;
  undefined2 unaff_ES;
  undefined2 uVar31;
  bool bVar32;
  undefined1 uVar33;
  undefined4 uVar34;
  
  pcVar15 = (char *)s_Nicht_genug_EMS_Speicher_27c4_044a + 0xe;
  uRam000101c6 = 0x27c4;
  pcVar7 = (code *)swi(0x21);
  uVar34 = (*pcVar7)();
  uVar31 = s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._40_2_;
  iVar12 = DAT_27c4_0002;
  uVar13 = (undefined2)((ulong)uVar34 >> 0x10);
  *(undefined2 *)&DAT_27c4_007d = (int)uVar34;
  *(undefined2 *)&DAT_27c4_007b = unaff_ES;
  *(undefined2 *)(char *)&DAT_27c4_0077 = uVar31;
  *(int *)&DAT_27c4_0091 = iVar12;
  *(undefined2 *)&DAT_27c4_0081 = 0xffff;
  *(undefined2 *)(pcVar15 + -2) = 0x2e;
  FUN_1000_012f();
  piVar8 = (int *)*(undefined4 *)&DAT_27c4_0075;
  uVar31 = (undefined2)((ulong)piVar8 >> 0x10);
  piVar24 = (int *)piVar8;
  uVar11 = 0x7fff;
  piVar25 = piVar24;
  do {
    if (((*piVar25 == 0x3738) && (iVar14 = piVar25[1], (char)iVar14 == '=')) &&
       (*(int *)&DAT_27c4_0081 = *(int *)&DAT_27c4_0081 + 1,
       ((byte)((uint)iVar14 >> 8) & 0xdf) == 0x59)) {
      *(int *)&DAT_27c4_0081 = *(int *)&DAT_27c4_0081 + 1;
    }
    do {
      if (uVar11 == 0) break;
      uVar11 = uVar11 - 1;
      piVar2 = piVar25;
      piVar25 = (int *)((int)piVar25 + 1);
    } while ((char)piVar8 != (char)*piVar2);
    if (uVar11 == 0) goto LAB_1000_0099;
    piVar24 = (int *)((int)piVar24 + 1);
  } while ((char)*piVar25 != (char)piVar8);
  *(int *)&DAT_27c4_0075 = -(uVar11 | 0x8000);
  *(uint *)&DAT_27c4_0079 = (int)piVar24 * 4 + 0x10U & 0xfff0;
  uVar11 = *(uint *)&DAT_27c4_5aec;
  if (uVar11 < 0x200) {
    uVar11 = 0x200;
    *(undefined2 *)&DAT_27c4_5aec = 0x200;
  }
  bVar10 = 4;
  uVar26 = (uVar11 >> 4) + 1;
  if (iVar12 + 0xd203U < uVar26) {
LAB_1000_0099:
    FUN_1000_01af();
    return;
  }
  iVar14 = (int)(undefined2 *)&DAT_27c4_2dfe + (uVar11 >> 4);
  *(int *)&DAT_27c4_0089 = iVar14;
  *(int *)((int)(undefined4 *)&DAT_27c4_008b + 2) = iVar14;
  iVar14 = iVar14 - *(int *)&DAT_27c4_007b;
  piVar16 = (int *)(pcVar15 + -2);
  *(uint *)(pcVar15 + -2) = uVar26;
  pcVar7 = (code *)swi(0x21);
  (*pcVar7)();
  uVar31 = uRam000101c6;
  iVar27 = *piVar16 << (bVar10 & 0x1f);
  puVar28 = (undefined1 *)&DAT_27c4_5d90;
  for (iVar12 = 0x5f6; iVar12 != 0; iVar12 = iVar12 + -1) {
    puVar3 = puVar28;
    puVar28 = puVar28 + 1;
    *puVar3 = 0;
  }
  *(undefined2 *)(iVar27 + -2) = 0x1000;
  pcVar6 = (code *)*(undefined2 *)&DAT_27c4_5d7a;
  puVar17 = (undefined1 *)(iVar27 + -4);
  *(undefined2 *)(iVar27 + -4) = 0xd3;
  (*pcVar6)();
  *(undefined2 *)(puVar17 + -2) = 0x1000;
  puVar18 = puVar17 + -4;
  *(undefined2 *)(puVar17 + -4) = 0xd8;
  FUN_1000_01d0();
  *(undefined2 *)(puVar18 + -2) = 0x1000;
  *(undefined2 *)(puVar18 + -4) = 0xdd;
  FUN_1000_02ce();
  pcVar7 = (code *)swi(0x1a);
  (*pcVar7)();
  *(undefined2 *)&DAT_27c4_0083 = extraout_DX_00;
  *(int *)&DAT_27c4_0085 = iVar12;
  *(undefined2 *)(puVar18 + -2) = 0x1000;
  pcVar6 = (code *)*(undefined2 *)&DAT_27c4_5d7e;
  puVar19 = puVar18 + -4;
  *(undefined2 *)(puVar18 + -4) = 0xee;
  (*pcVar6)();
  *(undefined2 *)(puVar19 + -2) = *(undefined2 *)&DAT_27c4_0073;
  *(undefined2 *)(puVar19 + -4) = *(undefined2 *)&DAT_27c4_0071;
  *(undefined2 *)(puVar19 + -6) = *(undefined2 *)&DAT_27c4_006f;
  *(undefined2 *)(puVar19 + -8) = *(undefined2 *)&DAT_27c4_006d;
  *(undefined2 *)(puVar19 + -10) = *(undefined2 *)&DAT_27c4_006b;
  *(undefined2 *)(puVar19 + -0xc) = 0x1000;
  puVar20 = puVar19 + -0xe;
  *(undefined2 *)(puVar19 + -0xe) = 0x107;
  uVar31 = FUN_1062_09d4();
  *(undefined2 *)(puVar20 + -2) = uVar31;
  *(undefined2 *)(puVar20 + -4) = 0x1062;
  *(undefined2 *)(puVar20 + -6) = 0x10d;
  FUN_25a8_0006();
  uVar31 = uRam000101c6;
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
  uVar13 = uRam000101c6;
  *(undefined2 *)(puVar21 + -2) = 0x1be;
  FUN_1000_01a7();
  *(undefined2 *)(puVar21 + -2) = 3;
  *(undefined2 *)(puVar21 + -4) = 0x1000;
  puVar22 = (uint *)(puVar21 + -6);
  *(undefined2 *)(puVar21 + -6) = 0x1c6;
  cVar9 = FUN_1000_010d();
  *(char *)(iVar14 + unaff_SI) = *(char *)(iVar14 + unaff_SI) + cVar9;
  *(char *)(iVar14 + unaff_SI) = *(char *)(iVar14 + unaff_SI) + cVar9;
  *(char *)(iVar14 + unaff_SI) = *(char *)(iVar14 + unaff_SI) + cVar9;
  *(char *)(iVar14 + unaff_SI) = *(char *)(iVar14 + unaff_SI) + cVar9;
  *(char *)(iVar14 + unaff_SI) = *(char *)(iVar14 + unaff_SI) + cVar9;
  uRam000101c8 = *puVar22;
  uRam000101ca = puVar22[1];
  uRam000101cc = uVar13;
  uVar31 = *(undefined2 *)&DAT_27c4_007b;
  pbVar1 = (byte *)((int)(undefined2 *)&DAT_27c4_007f + 1);
  pcVar23 = (char *)(*(int *)&DAT_27c4_0075 + 2);
  uVar11 = 1;
  if (2 < *(byte *)&DAT_27c4_007d) {
    uVar31 = *(undefined2 *)&DAT_27c4_0077;
    uVar11 = 0x7f;
    pcVar29 = pcVar23;
    do {
      if (uVar11 == 0) break;
      uVar11 = uVar11 - 1;
      pcVar4 = pcVar29;
      pcVar29 = pcVar29 + 1;
    } while (*pcVar4 != '\0');
    if (uVar11 == 0) goto LAB_1000_0286;
    uVar11 = uVar11 ^ 0x7f;
  }
  puVar28 = (undefined1 *)(*pbVar1 + 2 + uVar11 & 0xfffe);
  pcVar29 = (char *)((int)puVar22 + (2 - (int)puVar28));
  if (puVar28 <= puVar22 + 1) {
    *(uint *)(pcVar29 + -2) = uVar11;
    pcVar30 = pcVar29;
    while (uVar11 - 1 != 0) {
      pcVar5 = pcVar30;
      pcVar30 = pcVar30 + 1;
      pcVar4 = pcVar23;
      pcVar23 = pcVar23 + 1;
      *pcVar5 = *pcVar4;
      uVar11 = uVar11 - 1;
    }
    bVar32 = false;
    *pcVar30 = '\0';
    uVar33 = uVar11 == 0;
LAB_1000_0242:
    *(undefined2 *)(pcVar29 + -4) = 0x245;
    bVar10 = FUN_1000_025e();
    iVar12 = extraout_DX_01;
    if (bVar32 || (bool)uVar33) {
      do {
        uVar31 = uRam000101cc;
        if (bVar32) {
          iVar12 = *(int *)(pcVar29 + -2) + iVar12;
          *(uint *)&DAT_27c4_006b = uVar11;
          pcVar23 = pcVar29 + (uVar11 + 1) * -4;
          if (pcVar29 < (char *)((uVar11 + 1) * 4)) goto LAB_1000_0286;
          *(undefined2 *)&DAT_27c4_006d = pcVar23;
          *(undefined2 *)&DAT_27c4_006f = extraout_DX;
          goto LAB_1000_02ae;
        }
        *(undefined2 *)(pcVar29 + -4) = 0x24c;
        bVar10 = FUN_1000_025e();
        iVar12 = extraout_DX_02;
      } while (!bVar32 && !(bool)uVar33);
    }
    if ((bVar10 != 0x20) && (bVar10 != 0xd)) goto code_r0x00010256;
    goto LAB_1000_025a;
  }
LAB_1000_0286:
  FUN_1000_01af();
  return;
code_r0x00010256:
  bVar32 = bVar10 < 9;
  uVar33 = bVar10 == 9;
  if ((bool)uVar33) {
LAB_1000_025a:
    bVar32 = false;
    uVar33 = true;
  }
  goto LAB_1000_0242;
  while( true ) {
    *(char **)pcVar23 = pcVar29;
    *(undefined2 *)(pcVar23 + 2) = extraout_DX;
    pcVar23 = pcVar23 + 4;
    do {
      pcVar4 = pcVar29;
      pcVar29 = pcVar29 + 1;
      iVar12 = iVar12 + -1;
    } while (iVar12 != 0 && *pcVar4 != '\0');
    if (*pcVar4 != '\0') break;
LAB_1000_02ae:
    if (iVar12 == 0) break;
  }
  pcVar23[0] = '\0';
  pcVar23[1] = '\0';
  (pcVar23 + 2)[0] = '\0';
  (pcVar23 + 2)[1] = '\0';
                    /* WARNING: Could not recover jumptable at 0x000102c9. Too many branches */
                    /* WARNING: Treating indirect jump as call */
  (*(code *)(ulong)uRam000101c8)();
  return;
}

