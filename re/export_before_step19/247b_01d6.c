
void __cdecl16far
FUN_247b_01d6(uint param_1,int param_2,int param_3,undefined4 param_4,undefined4 param_5)

{
  uint *puVar1;
  char *pcVar2;
  uint uVar3;
  byte *pbVar4;
  byte *pbVar5;
  undefined2 uVar6;
  uint uVar7;
  uint uVar8;
  int iVar9;
  int iVar10;
  byte bVar11;
  char cVar12;
  char cVar13;
  uint uVar14;
  int iVar15;
  int iVar16;
  uint uVar17;
  uint *puVar18;
  uint *puVar19;
  uint *puVar20;
  byte *pbVar21;
  int iVar22;
  char *pcVar23;
  char *pcVar24;
  byte *pbVar25;
  byte *pbVar26;
  undefined2 unaff_SS;
  int iVar27;
  bool bVar28;
  
  DAT_2004_0164 = (undefined2)((ulong)param_4 >> 0x10);
  iVar27 = (int)((ulong)param_5 >> 0x10);
  uVar17 = (uint)param_5;
  DAT_2004_0160 = param_2;
  DAT_2004_015e = param_1;
  puVar18 = (uint *)(uVar17 + (param_1 & 0xfff) * 4);
  uVar14 = *puVar18;
  uVar7 = uVar14 + uVar17;
  uVar8 = uVar7 - 2;
  uVar14 = (puVar18[1] + (uint)CARRY2(uVar14,uVar17)) - (uint)(uVar7 < 2);
  iVar27 = iVar27 + ((((uVar8 >> 1 | (uint)((uVar14 & 1) != 0) << 0xf) >> 1 |
                      (uint)((uVar14 >> 1 & 1) != 0) << 0xf) >> 1 |
                     (uint)((uVar14 >> 2 & 1) != 0) << 0xf) >> 1 |
                    (uint)((uVar14 >> 3 & 1) != 0) << 0xf);
  puVar19 = (uint *)(uVar8 & 0xf);
  uVar14 = (uint)(byte)puVar19[1] * 0x10;
  iVar15 = (uint)(byte)puVar19[1] * -0x10 + 0x140;
  uVar7 = (uint)*(byte *)((int)puVar19 + 3);
  puVar18 = puVar19 + 2;
  DAT_2004_0162 = (param_3 - uVar7) + 1;
  iVar22 = (int)param_4 + DAT_2004_0162 * 0x140;
  DAT_2004_016e = 0;
  if (((param_1 ^ *puVar19) & 0x8000) != 0) {
    *puVar19 = *puVar19 ^ 0x8000;
    pcVar23 = (char *)s__d_de_Kb_hallado_27c4_018f + 0xd;
    uVar8 = uVar7;
    uVar17 = uVar14;
    puVar19 = puVar18;
    do {
      cVar12 = (char)*puVar19;
      iVar16 = 1;
      puVar20 = puVar19 + 1;
      *pcVar23 = *(char *)((int)puVar19 + 1);
      do {
        pcVar23 = pcVar23 + -1;
        puVar19 = puVar20 + 1;
        uVar3 = *puVar20;
        if (uVar3 != 0) {
          iVar10 = (uVar3 & 0xff) * 4 + (uVar3 >> 8);
          iVar16 = iVar16 + iVar10 + 3;
          do {
            pcVar24 = pcVar23;
            puVar1 = puVar19;
            puVar19 = (uint *)((int)puVar19 + 1);
            *pcVar24 = (char)*puVar1;
            iVar10 = iVar10 + -1;
            pcVar23 = pcVar24 + -1;
          } while (iVar10 != 0);
          pcVar23 = pcVar24 + -3;
          uVar17 = uVar3;
        }
        *(uint *)(pcVar23 + 1) = uVar17;
        puVar20 = (uint *)((int)puVar19 + 1);
        *pcVar23 = (char)*puVar19;
        cVar12 = cVar12 + -1;
      } while (cVar12 != '\0');
      puVar19 = (uint *)((int)puVar20 - iVar16);
      for (; iVar16 != 0; iVar16 = iVar16 + -1) {
        puVar1 = puVar19;
        puVar19 = (uint *)((int)puVar19 + 1);
        pcVar2 = pcVar23;
        pcVar23 = pcVar23 + 1;
        *(char *)puVar1 = *pcVar2;
      }
      pcVar23 = pcVar23 + -1;
      bVar11 = (char)uVar8 - 1;
      uVar8 = (uint)bVar11;
    } while (bVar11 != 0);
  }
  uVar6 = DAT_2004_0164;
  iVar16 = (DAT_2004_0162 + uVar7) - *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5);
  iVar10 = iVar16 + -1;
  uVar8 = uVar7;
  if ((iVar10 != 0 && 0 < iVar16) && (uVar8 = uVar7 - iVar10, uVar8 == 0 || (int)uVar7 < iVar10)) {
    return;
  }
  iVar16 = DAT_2004_0162 - *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3);
  if (DAT_2004_0162 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    bVar28 = SCARRY2(uVar8,iVar16);
    uVar8 = uVar8 + iVar16;
    if (uVar8 == 0 || bVar28 != (int)uVar8 < 0) {
      return;
    }
    uVar7 = -iVar16;
    do {
      uVar8 = CONCAT11((char)*puVar18,(char)uVar8);
      iVar16 = (int)puVar18 + 1;
      do {
        cVar12 = (char)uVar7;
        uVar7 = CONCAT11(*(byte *)(iVar16 + 1),cVar12);
        iVar10 = iVar16 + (uint)*(byte *)(iVar16 + 2) + (uint)*(byte *)(iVar16 + 1) * 4;
        iVar16 = iVar10 + 3;
        cVar13 = (char)(uVar8 >> 8) + -1;
        uVar8 = CONCAT11(cVar13,(char)uVar8);
      } while (cVar13 != '\0');
      puVar18 = (uint *)(iVar10 + 4);
      iVar22 = iVar22 + 0x140;
      bVar11 = cVar12 - 1;
      uVar7 = (uint)bVar11;
    } while (bVar11 != 0);
  }
  iVar10 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7) - DAT_2004_0160;
  iVar16 = 0;
  if (iVar10 != 0 && DAT_2004_0160 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7)) {
    DAT_2004_016e = 1;
    uVar14 = uVar14 - iVar10;
    DAT_2004_0160 = DAT_2004_0160 + iVar10;
    iVar15 = iVar15 + iVar10;
    iVar16 = iVar10;
  }
  iVar10 = (DAT_2004_0160 + uVar14) - *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9);
  iVar9 = iVar10 + -1;
  if (iVar9 != 0 && 0 < iVar10) {
    DAT_2004_016e = 1;
    uVar14 = uVar14 - iVar9;
    iVar15 = iVar15 + iVar9;
  }
  if (0 < (int)uVar14) {
    pbVar25 = (byte *)(iVar22 + DAT_2004_0160);
    if ((DAT_2004_015e & 0x4000) == 0) {
      if ((DAT_2004_016e & 1) != 0) {
        do {
          DAT_2004_016c = puVar18;
          DAT_2004_0168 = iVar16;
          DAT_2004_0166 = uVar14;
          pbVar26 = (byte *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 10);
          cVar12 = (char)*DAT_2004_016c;
          pbVar21 = (byte *)((int)DAT_2004_016c + 1);
          DAT_2004_016a = pbVar25;
          do {
            for (uVar14 = (uint)*pbVar21; uVar14 != 0; uVar14 = uVar14 - 1) {
              pbVar4 = pbVar26;
              pbVar26 = pbVar26 + 1;
              *pbVar4 = 0;
            }
            uVar14 = *(uint *)(pbVar21 + 1);
            pbVar21 = pbVar21 + 3;
            for (iVar22 = (uVar14 & 0xff) << 1; iVar22 != 0; iVar22 = iVar22 + -1) {
              pbVar5 = pbVar26;
              pbVar26 = pbVar26 + 2;
              pbVar4 = pbVar21;
              pbVar21 = pbVar21 + 2;
              *(undefined2 *)pbVar5 = *(undefined2 *)pbVar4;
            }
            for (uVar14 = uVar14 >> 8; uVar14 != 0; uVar14 = uVar14 - 1) {
              pbVar5 = pbVar26;
              pbVar26 = pbVar26 + 1;
              pbVar4 = pbVar21;
              pbVar21 = pbVar21 + 1;
              *pbVar5 = *pbVar4;
            }
            cVar12 = cVar12 + -1;
          } while (cVar12 != '\0');
          DAT_2004_016c = (uint *)(pbVar21 + 1);
          for (uVar14 = (uint)*pbVar21; uVar6 = DAT_2004_0164, uVar14 != 0; uVar14 = uVar14 - 1) {
            pbVar4 = pbVar26;
            pbVar26 = pbVar26 + 1;
            *pbVar4 = 0;
          }
          pbVar21 = (byte *)(DAT_2004_0168 + 0xe);
          uVar14 = DAT_2004_0166;
          pbVar25 = DAT_2004_016a;
          do {
            pbVar4 = pbVar21;
            pbVar21 = pbVar21 + 1;
            if (*pbVar4 != 0) {
              *pbVar25 = *pbVar4;
            }
            pbVar25 = pbVar25 + 1;
            uVar14 = uVar14 - 1;
          } while (uVar14 != 0);
          pbVar25 = pbVar25 + iVar15;
          bVar11 = (char)uVar8 - 1;
          uVar8 = (uint)bVar11;
          uVar14 = DAT_2004_0166;
          iVar16 = DAT_2004_0168;
          puVar18 = DAT_2004_016c;
        } while (bVar11 != 0);
        return;
      }
      do {
        cVar12 = (char)*puVar18;
        pbVar21 = (byte *)((int)puVar18 + 1);
        do {
          pbVar25 = pbVar25 + *pbVar21;
          uVar14 = *(uint *)(pbVar21 + 1);
          pbVar21 = pbVar21 + 3;
          for (iVar22 = (uVar14 & 0xff) << 1; iVar22 != 0; iVar22 = iVar22 + -1) {
            pbVar5 = pbVar25;
            pbVar25 = pbVar25 + 2;
            pbVar4 = pbVar21;
            pbVar21 = pbVar21 + 2;
            *(undefined2 *)pbVar5 = *(undefined2 *)pbVar4;
          }
          for (uVar14 = uVar14 >> 8; uVar14 != 0; uVar14 = uVar14 - 1) {
            pbVar5 = pbVar25;
            pbVar25 = pbVar25 + 1;
            pbVar4 = pbVar21;
            pbVar21 = pbVar21 + 1;
            *pbVar5 = *pbVar4;
          }
          cVar12 = cVar12 + -1;
        } while (cVar12 != '\0');
        puVar18 = (uint *)(pbVar21 + 1);
        pbVar25 = pbVar25 + iVar15 + (uint)*pbVar21;
        bVar11 = (char)uVar8 - 1;
        uVar8 = (uint)bVar11;
      } while (bVar11 != 0);
      return;
    }
    if (DAT_2004_016e == 1) {
      do {
        DAT_2004_016c = puVar18;
        DAT_2004_0168 = iVar16;
        DAT_2004_0166 = uVar14;
        pbVar26 = (byte *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 10);
        cVar12 = (char)*DAT_2004_016c;
        pbVar21 = (byte *)((int)DAT_2004_016c + 1);
        DAT_2004_016a = pbVar25;
        do {
          for (uVar14 = (uint)*pbVar21; uVar14 != 0; uVar14 = uVar14 - 1) {
            pbVar4 = pbVar26;
            pbVar26 = pbVar26 + 1;
            *pbVar4 = 0;
          }
          uVar14 = *(uint *)(pbVar21 + 1);
          pbVar21 = pbVar21 + 3;
          for (iVar22 = (uVar14 & 0xff) << 1; iVar22 != 0; iVar22 = iVar22 + -1) {
            pbVar5 = pbVar26;
            pbVar26 = pbVar26 + 2;
            pbVar4 = pbVar21;
            pbVar21 = pbVar21 + 2;
            *(undefined2 *)pbVar5 = *(undefined2 *)pbVar4;
          }
          for (uVar14 = uVar14 >> 8; uVar14 != 0; uVar14 = uVar14 - 1) {
            pbVar5 = pbVar26;
            pbVar26 = pbVar26 + 1;
            pbVar4 = pbVar21;
            pbVar21 = pbVar21 + 1;
            *pbVar5 = *pbVar4;
          }
          cVar12 = cVar12 + -1;
        } while (cVar12 != '\0');
        DAT_2004_016c = (uint *)(pbVar21 + 1);
        for (uVar14 = (uint)*pbVar21; uVar6 = DAT_2004_0164, uVar14 != 0; uVar14 = uVar14 - 1) {
          pbVar4 = pbVar26;
          pbVar26 = pbVar26 + 1;
          *pbVar4 = 0;
        }
        iVar27 = 0x2000;
        pbVar21 = (byte *)(DAT_2004_0168 + 0xe);
        pbVar25 = DAT_2004_016a;
        for (uVar14 = DAT_2004_0166; uVar14 != 0; uVar14 = uVar14 - 1) {
          pbVar5 = pbVar25;
          pbVar25 = pbVar25 + 1;
          pbVar4 = pbVar21;
          pbVar21 = pbVar21 + 1;
          *pbVar5 = *pbVar4;
        }
        pbVar25 = pbVar25 + iVar15;
        bVar11 = (char)uVar8 - 1;
        uVar8 = (uint)bVar11;
        uVar14 = DAT_2004_0166;
        iVar16 = DAT_2004_0168;
        puVar18 = DAT_2004_016c;
      } while (bVar11 != 0);
      return;
    }
    do {
      cVar12 = (char)*puVar18;
      pbVar21 = (byte *)((int)puVar18 + 1);
      do {
        for (uVar14 = (uint)*pbVar21; uVar14 != 0; uVar14 = uVar14 - 1) {
          pbVar4 = pbVar25;
          pbVar25 = pbVar25 + 1;
          *pbVar4 = 0;
        }
        uVar14 = *(uint *)(pbVar21 + 1);
        pbVar21 = pbVar21 + 3;
        for (iVar22 = (uVar14 & 0xff) << 1; iVar22 != 0; iVar22 = iVar22 + -1) {
          pbVar5 = pbVar25;
          pbVar25 = pbVar25 + 2;
          pbVar4 = pbVar21;
          pbVar21 = pbVar21 + 2;
          *(undefined2 *)pbVar5 = *(undefined2 *)pbVar4;
        }
        for (uVar14 = uVar14 >> 8; uVar14 != 0; uVar14 = uVar14 - 1) {
          pbVar5 = pbVar25;
          pbVar25 = pbVar25 + 1;
          pbVar4 = pbVar21;
          pbVar21 = pbVar21 + 1;
          *pbVar5 = *pbVar4;
        }
        cVar12 = cVar12 + -1;
      } while (cVar12 != '\0');
      puVar18 = (uint *)(pbVar21 + 1);
      for (uVar14 = (uint)*pbVar21; uVar14 != 0; uVar14 = uVar14 - 1) {
        pbVar4 = pbVar25;
        pbVar25 = pbVar25 + 1;
        *pbVar4 = 0;
      }
      pbVar25 = pbVar25 + iVar15;
      bVar11 = (char)uVar8 - 1;
      uVar8 = (uint)bVar11;
    } while (bVar11 != 0);
    return;
  }
  return;
}

