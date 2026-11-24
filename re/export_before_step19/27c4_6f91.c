
/* WARNING: Instruction at (ram,0x0002ee11) overlaps instruction at (ram,0x0002ee10)
    */
/* WARNING: Unable to track spacebase fully for stack */
/* WARNING: Removing unreachable block (ram,0x0002ed9d) */
/* WARNING: Removing unreachable block (ram,0x0002eda2) */
/* WARNING: Removing unreachable block (ram,0x0002efbf) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void switchD_2000:6f00::caseD_0(uint param_1)

{
  byte *pbVar1;
  uint *puVar2;
  int *piVar3;
  char *pcVar4;
  byte bVar5;
  undefined2 uVar6;
  code *pcVar7;
  undefined4 uVar8;
  byte bVar9;
  char cVar10;
  byte bVar11;
  byte bVar12;
  byte bVar13;
  int in_AX;
  int iVar14;
  char *pcVar15;
  undefined1 uVar18;
  uint uVar16;
  int iVar17;
  char cVar19;
  byte bVar20;
  int in_DX;
  uint extraout_DX;
  uint uVar21;
  int in_BX;
  int iVar22;
  int *piVar23;
  int iVar24;
  int iVar25;
  byte *pbVar26;
  uint uVar27;
  int iVar28;
  int *piVar29;
  uint *puVar30;
  uint *puVar31;
  uint *puVar32;
  uint uVar33;
  uint *puVar34;
  int *piVar35;
  int *piVar36;
  int *piVar37;
  uint uVar38;
  int *piVar39;
  int unaff_BP;
  char *pcVar40;
  int iVar41;
  byte *unaff_SI;
  byte *pbVar42;
  byte *pbVar43;
  uint *puVar44;
  char *unaff_DI;
  uint *puVar45;
  undefined2 unaff_ES;
  undefined2 uVar46;
  undefined2 unaff_SS;
  byte in_CF;
  bool bVar47;
  byte in_AF;
  byte in_TF;
  byte in_IF;
  byte in_NT;
  undefined1 auStack_e [2];
  char *pcStack_c;
  undefined1 auStack_a [2];
  char *pcStack_8;
  undefined4 uStack_4;
  int iStack_2;
  
  piVar23 = &iStack_2;
  iVar14 = in_AX + *(int *)(unaff_DI + 1) + (uint)in_CF;
  bVar20 = (char)in_DX + 2;
  iVar17 = CONCAT11((char)((uint)iVar14 >> 8),(((byte)iVar14 ^ 1) & unaff_DI[0xb01]) - *unaff_DI);
  _auStack_a = CONCAT13(pcStack_8._1_1_,0x27c400);
  _DAT_3000_0162 = unaff_DI + (int)_DAT_3000_0162;
  pbVar1 = unaff_SI + unaff_BP + 3;
  bVar11 = *pbVar1;
  *pbVar1 = *pbVar1 + bVar20;
  iVar14 = in_DX + 3;
  _auStack_e = CONCAT21(iVar17,auStack_e[0]);
  uVar8 = _auStack_e;
  iVar22 = in_BX + 1;
  pcVar40 = (char *)(unaff_BP + 7);
  pcVar15 = (char *)s_adlibm_com_27c4_2bf8 + (iVar17 - (uint)CARRY1(bVar11,bVar20)) + 7;
  *(char **)(unaff_SI + iVar22) = pcVar15 + *(int *)(unaff_SI + iVar22);
  cVar10 = (char)iVar22;
  *pcVar40 = *pcVar40 + cVar10;
  *pcVar40 = *pcVar40 + cVar10;
  pbVar1 = unaff_SI;
  bVar11 = (byte)pcVar15;
  bVar47 = CARRY1(*pbVar1,bVar11);
  *pbVar1 = *pbVar1 + bVar11;
  pcStack_c = SUB42(uVar8,2);
  pbVar43 = unaff_SI + 1;
  out(*unaff_SI,iVar14);
  if (auStack_e == (undefined1  [2])0x1) {
LAB_27c4_7048:
    pcStack_c = (char *)0x27c5;
    bVar11 = bVar11 ^ *(byte *)(in_BX + 0x27c6);
    piVar23 = (int *)CONCAT11((char)((uint)iVar22 >> 8),cVar10 + *(char *)(in_BX + 0x27c6));
    *(byte **)(pcVar40 + 0x27c7) = pbVar43 + *(int *)(pcVar40 + 0x27c7);
    pbVar1 = (byte *)((int)piVar23 + (int)pbVar43);
    bVar20 = *pbVar1;
    *pbVar1 = *pbVar1 + bVar11;
    param_1 = CONCAT11((char)((uint)pcVar15 >> 8),bVar11) + (uint)CARRY1(bVar20,bVar11);
  }
  else {
    if (bVar47) {
      pcVar40 = (char *)(unaff_BP + 8);
      iVar14 = in_DX + 4;
      goto LAB_27c4_7048;
    }
    uVar18 = in(iVar14);
    *(undefined1 *)0x27c4 = uVar18;
    if (!bVar47 && iVar22 != -1) {
      if (!bVar47) {
        piVar3 = (int *)((int)&iStack_2 + ((uint)(auStack_a + 2) | (uint)pcStack_c));
        *piVar3 = *piVar3 + param_1;
      }
                    /* WARNING: Does not return */
      pcVar7 = (code *)invalidInstructionException();
      (*pcVar7)();
    }
    pcVar4 = (char *)((int)&stack0x0000 * 2 + -10);
    *pcVar4 = *pcVar4 + (char)param_1;
    iVar14 = (int)(CONCAT12((char)((ulong)uStack_4 >> 0x18),in_AX) >> 8);
    pcVar40 = pcStack_8;
    pbVar43 = auStack_a + 2;
  }
  *pcStack_c = *pcStack_c + (char)iVar14;
  bVar20 = (byte)param_1;
  *(char *)((int)piVar23 + (int)pbVar43) = *(char *)((int)piVar23 + (int)pbVar43) + bVar20;
  *(char *)((int)piVar23 + (int)pbVar43) = *(char *)((int)piVar23 + (int)pbVar43) + bVar20;
  iVar24 = CONCAT11((char)((uint)piVar23 >> 8),(byte)piVar23 | *(byte *)((int)piVar23 + 0x46));
  out(*(undefined2 *)pbVar43,iVar14);
  pbVar42 = pbVar43 + 3;
  out(pbVar43[2],iVar14);
  *(undefined2 *)(pcVar40 + (int)pcStack_c + 0x68) =
       *(undefined2 *)(pcVar40 + (int)pcStack_c + 0x68);
  iVar28 = *(int *)(pcVar40 + 0x74) * 0xb0d;
  *(int *)(pcVar40 + (int)pbVar42) = *(int *)(pcVar40 + (int)pbVar42) + 0x800;
  *(int *)(iVar28 + -3) = iVar14;
  iVar17 = *(int *)(iVar28 + -3);
  pcVar40 = pcVar40 + 1;
  uVar46 = *(undefined2 *)(iVar28 + -1);
  *(int *)(iVar28 + -1) = iVar24;
  puVar2 = (uint *)(pcVar40 + (int)pbVar42);
  uVar16 = *puVar2;
  *puVar2 = *puVar2 + param_1;
  *(int *)(iVar24 + iVar17) = (*(int *)(iVar24 + iVar17) - param_1) - (uint)CARRY2(uVar16,param_1);
  pcVar40[(int)pbVar42] = bVar20;
  pbVar1 = pbVar42 + iVar24;
  bVar11 = *pbVar1;
  *pbVar1 = *pbVar1 + bVar20;
  bVar20 = bVar20 + CARRY1(bVar11,bVar20);
  pbVar1 = pbVar42 + iVar24;
  bVar11 = *pbVar1;
  *pbVar1 = *pbVar1 + bVar20;
  bVar20 = bVar20 + CARRY1(bVar11,bVar20);
  iVar25 = CONCAT11((char)(param_1 >> 8),bVar20);
  pbVar42[iVar24] = pbVar42[iVar24] + bVar20;
  pbVar1 = (byte *)(pcVar40 + (int)pbVar42);
  bVar11 = *pbVar1;
  *pbVar1 = *pbVar1 + (byte)uVar46;
  iVar17 = *(int *)(iVar28 + -1);
  out(*(undefined2 *)(pbVar43 + 4),iVar14);
  pbVar42 = pbVar43 + 7;
  out(pbVar43[6],iVar14);
  puVar2 = (uint *)(pcVar40 + iVar17 + 0x6c);
  *puVar2 = *puVar2 + (uint)CARRY1(bVar11,(byte)uVar46) * ((bVar20 & 3) - (*puVar2 & 3));
  piVar29 = (int *)(*(int *)(pcVar40 + iVar17 + 0x6b) * 0xb0d);
  uVar18 = (undefined1)((uint)pcVar40 >> 8);
  bVar9 = (char)pcVar40 + pbVar42[iVar24];
  uVar16 = CONCAT11(uVar18,bVar9);
  pbVar1 = (byte *)(iVar25 + iVar17 + 0x4c);
  *pbVar1 = *pbVar1 | bVar9;
  piVar29[-1] = iVar14;
  iVar22 = piVar29[-1];
  pcVar40 = (char *)(iVar24 + -1);
  iVar41 = iVar25 + 1;
  iVar17 = *piVar29;
  *piVar29 = (int)pcVar40;
  puVar2 = (uint *)(pbVar42 + iVar41);
  bVar47 = CARRY2(*puVar2,uVar16);
  *puVar2 = *puVar2 + uVar16;
  pbVar1 = (byte *)(pcVar40 + iVar22);
  bVar11 = *pbVar1;
  bVar20 = *pbVar1;
  bVar5 = *pbVar1 - bVar9;
  *pbVar1 = bVar5 - bVar47;
  puVar31 = (uint *)(piVar29 + -1);
  piVar29[-1] = (uint)(in_NT & 1) * 0x4000 |
                (uint)(SBORROW1(bVar20,bVar9) != SBORROW1(bVar5,bVar47)) * 0x800 |
                (uint)(in_IF & 1) * 0x200 | (uint)(in_TF & 1) * 0x100 |
                (uint)((char)*pbVar1 < '\0') * 0x80 | (uint)(*pbVar1 == 0) * 0x40 |
                (uint)(in_AF & 1) * 0x10 | (uint)((POPCOUNT(*pbVar1) & 1U) == 0) * 4 |
                (uint)(bVar11 < bVar9 || bVar5 < bVar47);
  cVar10 = bVar9 + pcVar40[(int)pbVar42];
  cVar19 = (char)((uint)iVar14 >> 8);
  *pcVar40 = *pcVar40 + cVar19;
  pcVar40[(int)pbVar42] = pcVar40[(int)pbVar42] + cVar10;
  *pcVar40 = *pcVar40 + cVar19;
  pcVar40[(int)pbVar42] = pcVar40[(int)pbVar42] + cVar10;
  pcVar40[(int)pbVar42] = pcVar40[(int)pbVar42] + cVar10;
  puVar2 = (uint *)(iVar24 + 0x45);
  *puVar2 = *puVar2 | (uint)pcVar40;
  uVar16 = *puVar2;
  out(*(undefined2 *)pbVar42,iVar14);
  pbVar42 = pbVar43 + 10;
  out(pbVar43[9],iVar14);
  *(undefined2 *)(pbVar42 + iVar25 + 0x70) = *(undefined2 *)(pbVar42 + iVar25 + 0x70);
  if ((int)uVar16 < 0) {
    *(int *)(iVar41 + iVar22) = *(int *)(iVar41 + iVar22) + iVar17;
    cVar19 = pcVar40[(int)(pbVar43 + 0xc)];
    piVar29[-2] = iVar14;
    *(int *)((int)piVar29 + -5) = iVar14;
    *(int *)((int)piVar29 + -7) = (int)piVar29 + -5;
    pbVar42 = pbVar43 + 0xb;
    uVar16 = CONCAT11(uVar18,cVar10 + cVar19) | 0xc84f;
    uVar18 = (undefined1)(uVar16 >> 8);
    bVar11 = (char)uVar16 + pbVar42[iVar24];
    pbVar1 = (byte *)(iVar25 + iVar22 + 0x50);
    *pbVar1 = *pbVar1 | bVar11;
    *(int *)((int)piVar29 + -9) = iVar14;
    iVar41 = iVar25 + 4;
    iVar17 = *(int *)((int)piVar29 + -7);
    *(int *)(pbVar42 + iVar41) = *(int *)(pbVar42 + iVar41) + CONCAT11(uVar18,bVar11);
    *(undefined2 *)((int)piVar29 + -7) = unaff_SS;
    iVar25 = iVar24 + -1 + iVar14 + -1;
    cVar10 = bVar11 + pbVar42[iVar25];
    cVar19 = (char)((uint)iVar17 >> 8);
    pbVar42[iVar41] = pbVar42[iVar41] + cVar19;
    pbVar42[iVar25] = pbVar42[iVar25] + cVar10;
    pbVar42[iVar41] = pbVar42[iVar41] + cVar19;
    pbVar42[iVar25] = pbVar42[iVar25] + cVar10;
    *pbVar42 = *pbVar42 + cVar10;
    unaff_ES = *(undefined2 *)((int)piVar29 + -7);
    iVar22 = *(int *)((int)piVar29 + -5);
    puVar30 = (uint *)((int)piVar29 + -3);
    uVar16 = iVar17 + 1;
    pcVar40 = (char *)(iVar25 + -1);
    if ((int)pcVar40 < 0) {
      pcVar40[iVar22] = pcVar40[iVar22] + (char)uVar16;
      *(undefined2 *)((int)piVar29 + -5) = CONCAT11(uVar18,cVar10 + '\x06');
      *(int *)((int)piVar29 + -7) = (int)piVar29 + -5;
      *(int *)((int)piVar29 + -9) = iVar14 + -1;
      puVar31 = (uint *)(piVar29 + -4);
      goto LAB_27c4_70fd;
    }
  }
  else {
LAB_27c4_70fd:
    pbVar42 = pbVar42 + 1;
    pcVar40 = pcVar40 + -1;
    iVar41 = iVar41 + 2;
    uVar16 = *puVar31;
    puVar30 = puVar31 + 1;
  }
  *(uint *)(iVar41 + iVar22) = *(uint *)(iVar41 + iVar22) | uVar16;
  puVar32 = (uint *)((int)puVar30 + -2);
  *(undefined2 *)((int)puVar30 + -2) = 0xed47;
  FUN_27c4_7109();
  uVar27 = *puVar32;
  *puVar32 = (uint)(puVar32 + 1);
  pbVar26 = (byte *)(pcVar40 + -1);
  iVar14 = *puVar32;
  puVar2 = (uint *)(pbVar42 + iVar41 + 2);
  uVar16 = *puVar2;
  *puVar2 = *puVar2 + uVar27;
  uVar18 = (undefined1)(uVar27 >> 8);
  uVar16 = CONCAT11(uVar18,((char)uVar27 - pbVar26[iVar22]) - CARRY2(uVar16,uVar27)) ^ 3;
  cVar10 = (char)uVar16;
  pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + cVar10;
  *(uint *)(pbVar26 + (int)pbVar42) = *(uint *)(pbVar26 + (int)pbVar42) ^ uVar16;
  pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + cVar10;
  *(uint *)(pbVar26 + (int)pbVar42) = *(uint *)(pbVar26 + (int)pbVar42) ^ uVar16;
  pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + cVar10;
  iVar17 = CONCAT11(uVar18,cVar10 + '\v');
  uVar16 = puVar32[1];
  out(*pbVar42,extraout_DX);
  pbVar43 = (byte *)(byte *)((long)*(int *)(pbVar42 + 0x4e) * 0x756f);
  if ((byte *)(long)(int)pbVar43 == (byte *)((long)*(int *)(pbVar42 + 0x4e) * 0x756f)) {
    *(uint *)(pbVar26 + uVar16) = *(uint *)(pbVar26 + uVar16) ^ uVar16;
    uVar33 = (uint)(puVar32 + 2) | (uint)pbVar43;
    uVar27 = iVar17 + *(int *)(pbVar26 + (int)pbVar43);
    *(undefined2 *)(uVar33 - 2) = 0x27c4;
    *(uint *)(uVar33 - 4) = uVar27;
    *(undefined2 *)(uVar33 - 6) = pbVar26;
    *(uint *)(uVar33 - 6) = uVar33 - 4;
    piVar35 = (int *)(uVar33 - 8);
    piVar36 = (int *)(uVar33 - 8);
    *(undefined2 *)(uVar33 - 8) = pbVar26;
    *(uint *)(uVar33 - 10) = uVar33 - 8;
    iVar17 = *(int *)(uVar33 - 10);
    uVar21 = extraout_DX + 1;
    *(uint *)(uVar33 - 10) = uVar21;
    pbVar42 = pbVar43 + -1;
    iVar22 = iVar41 + 4;
    puVar2 = (uint *)(pbVar42 + iVar22);
    uVar16 = *puVar2;
    *puVar2 = *puVar2 + uVar27;
    *(uint *)(pbVar26 + iVar17 + -1) =
         (*(int *)(pbVar26 + iVar17 + -1) - uVar27) - (uint)CARRY2(uVar16,uVar27);
    out(3,uVar27);
    pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + (char)uVar27;
    bVar11 = (byte)(uVar27 + 1);
    pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + bVar11;
    pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + bVar11;
    pbVar26[(int)pbVar42] = pbVar26[(int)pbVar42] + bVar11;
    iVar17 = CONCAT11((char)(uVar27 + 1 >> 8),bVar11 + 10);
    if (0xf5 < bVar11) {
      pbVar43 = pbVar43 + 1;
      out(*(undefined2 *)pbVar42,uVar21);
      if (*(int *)(uVar33 - 10) != -1) goto LAB_27c4_723d;
      pbVar43 = (byte *)(*(int *)(iVar41 + 0x10) * 0x160b);
      unaff_ES = *(undefined2 *)(uVar33 - 8);
      puVar34 = (uint *)(uVar33 - 6);
      iVar25 = 0;
      goto code_r0x0002ee13;
    }
  }
  else {
    uVar21 = extraout_DX ^ *(uint *)(pbVar26 + (int)pbVar43);
    uVar27 = (uint)pbVar26 | *(uint *)(uVar16 + 3);
    pcVar4 = (char *)(iVar41 + 2 + uVar16);
    *pcVar4 = *pcVar4 + (char)iVar14 + -1;
    puVar32[1] = iVar17;
    *puVar32 = uVar27;
    iVar25 = *puVar32;
    *puVar32 = iVar17;
    puVar32[-1] = uVar21;
    puVar32[-2] = uVar27;
    iVar22 = iVar41 + 4;
    puVar34 = puVar32 + -3;
    puVar32[-3] = (uint)(puVar32 + -2);
    pbVar1 = pbVar43 + -1 + iVar22;
    *(int *)pbVar1 = *(int *)pbVar1 + iVar17;
    iVar17 = CONCAT11(uVar18,pbVar43[-1]) + *(int *)(pbVar43 + uVar27);
    cVar19 = (char)(uVar27 >> 8);
    *(char *)(iVar22 + iVar25) = *(char *)(iVar22 + iVar25) + cVar19;
    cVar10 = (char)iVar17;
    pbVar43[uVar27] = pbVar43[uVar27] + cVar10;
    *(char *)(iVar22 + iVar25) = *(char *)(iVar22 + iVar25) + cVar19;
    pbVar43[uVar27] = pbVar43[uVar27] + cVar10;
    pbVar43[uVar27] = pbVar43[uVar27] + cVar10;
    pbVar26 = (byte *)(uVar27 | *(uint *)(uVar27 + 0x54));
    *pbVar26 = *pbVar26 + cVar10;
code_r0x0002ee13:
    *(int *)((int)puVar34 + -2) = iVar17;
    *(undefined2 *)((int)puVar34 + -4) = pbVar26;
    iVar22 = iVar41 + 3;
    *(int *)(pbVar43 + iVar22) = *(int *)(pbVar43 + iVar22) + iVar17;
    bVar11 = (byte)iVar17;
    pbVar26[(int)pbVar43] = pbVar26[(int)pbVar43] + bVar11;
    pbVar26[(int)pbVar43] = pbVar26[(int)pbVar43] + bVar11;
    uVar16 = iVar14 + 1U | *(uint *)(iVar22 + iVar25 + -1);
    out(uVar21,iVar17);
    *(undefined2 *)((int)puVar34 + -6) = unaff_ES;
    bVar47 = CARRY1(DAT_27c4_4547,bVar11);
    DAT_27c4_4547 = DAT_27c4_4547 + bVar11;
    *(uint *)((int)puVar34 + -8) = uVar21;
    *(int *)((int)puVar34 + -10) = iVar22;
    *(uint *)((int)puVar34 + -0xc) = uVar21;
    iVar14 = (CONCAT11((char)((uint)iVar17 >> 8),bVar11 + 5 + bVar47) - *(int *)(pbVar26 + iVar25))
             - (uint)(0xfa < bVar11 || CARRY1(bVar11 + 5,bVar47));
    pbVar43[iVar22] = pbVar43[iVar22] & 0x84;
    pbVar1 = pbVar43;
    bVar11 = *pbVar1;
    *pbVar1 = *pbVar1 + (byte)uVar16;
    uVar21 = uVar21 + 1;
    *(int *)((int)puVar34 + -0xe) = iVar22;
    *(int *)((int)puVar34 + -0x11) = iVar14;
    *(int *)((int)puVar34 + -0x13) = iVar41 + 2;
    *(undefined2 *)((int)puVar34 + -0x15) = pbVar26 + 2;
    piVar3 = (int *)(iVar22 + iVar25 + -2);
    *piVar3 = *piVar3 + (uVar16 - 1) + (uint)CARRY1(bVar11,(byte)uVar16);
    pbVar1 = pbVar26 + 2 + (int)(pbVar43 + 1);
    bVar11 = (byte)iVar14;
    *pbVar1 = *pbVar1 | bVar11;
    pbVar26 = pbVar26 + 3;
    *(uint *)((int)puVar34 + -0x16) = uVar21;
    *(int *)((int)puVar34 + -0x18) = iVar22;
    *(undefined2 *)((int)puVar34 + -0x1a) = pbVar26;
    *(undefined1 **)(undefined1 *)((int)puVar34 + -0x1c) = (undefined1 *)((int)puVar34 + -0x1a);
    *(undefined1 **)(undefined1 *)((int)puVar34 + -0x1e) = (undefined1 *)((int)puVar34 + -0x1c);
    iVar14 = uVar16 - 1;
    pbVar42 = pbVar43 + -1;
    iVar17 = (bVar11 | 0x49) + 0x7605;
    *(undefined2 *)((int)puVar34 + -0x20) = pbVar42;
    piVar35 = (int *)*(undefined1 **)pbVar26;
  }
  *piVar35 = iVar22 + 2;
  pbVar26 = pbVar26 + 2;
  piVar35[-1] = (int)pbVar26;
  piVar35[-2] = iVar22 + 3;
  piVar36 = piVar35 + -3;
  piVar35[-3] = (int)pbVar42;
  iVar22 = iVar22 + 4;
  pbVar43 = pbVar42 + 1;
  *pbVar26 = *pbVar26 ^ (char)iVar14 + 2U;
  iVar17 = (byte)(((byte)iVar17 | 0x46) - 2 | 0xb) + 0x1b;
  pbVar43[iVar22] = pbVar43[iVar22] & 0x84;
LAB_27c4_723d:
  *pbVar26 = *pbVar26 + (char)iVar17;
  *(int **)(undefined1 *)((int)piVar36 + -2) = piVar36;
  *(undefined2 *)((int)piVar36 + -4) = pbVar26;
  *(undefined2 *)((int)piVar36 + -6) = pbVar43;
  *(int *)((int)piVar36 + -8) = iVar22 + 1;
  piVar37 = (int *)*(int **)pbVar26;
  iVar14 = *piVar37;
  *(int *)((int)piVar37 + 1) = uVar21 + 1;
  *(int *)((int)piVar37 + -1) = (int)piVar37 + 1;
  *(int *)((int)piVar37 + -1) = iVar22 + 4;
  uVar46 = piVar37[-1];
  *piVar37 = iVar22 + 5;
  iVar17 = iVar22 + 6;
  uVar6 = *(undefined2 *)((int)piVar37 + -1);
  syscall();
  bVar11 = (byte)uVar46 | 0xb | s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0xb];
  *(byte *)(iVar22 + 0xd) = *(byte *)(iVar22 + 0xd) & 0x86;
  bVar47 = CARRY1(s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[4],bVar11);
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[4] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[4] + bVar11;
  *piVar37 = uVar21 + 3;
  piVar37[-1] = iVar17;
  piVar37[-2] = uVar21 + 3;
  piVar37[-3] = 9;
  cVar10 = (char)uVar6 + '\x01' + ((char *)(iVar14 + -3))[iVar17] + bVar47;
  pcVar4 = (char *)(iVar14 + -3);
  *pcVar4 = *pcVar4 + cVar10;
  cVar10 = cVar10 + '\x01';
  piVar37[-3] = iVar22 + 5;
  piVar37[-4] = 9;
  iVar14 = piVar37[-4];
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0xe] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0xe] + cVar10;
  *(int *)((int)piVar37 + -7) = iVar17;
  uVar16 = piVar37[-4];
  uVar46 = piVar37[-3];
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x10] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x10] + cVar10;
  piVar37[-3] = iVar22 + 7;
  iVar17 = *(int *)((int)piVar37 + -7);
  *(undefined2 *)((int)piVar37 + -7) = uVar46;
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] + (char)iVar17;
  *(undefined2 *)((int)piVar37 + -9) = 0xd;
  iVar17 = iVar17 + 1;
  *(undefined2 *)((int)piVar37 + -0xb) = 9;
  bVar11 = (byte)(uVar16 | 0xef0b) | *(byte *)(iVar14 + -3);
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] + bVar11;
  *(byte *)(iVar22 + 0x12) = *(byte *)(iVar22 + 0x12) & 0x85;
  *(char *)(iVar22 + 0x12) = *(char *)(iVar22 + 0x12) + bVar11;
  piVar37[-6] = uVar46;
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x11] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x11] + (char)iVar17;
  piVar37[-7] = uVar21 + 5;
  piVar37[-8] = 0xc;
  piVar37[-9] = (int)(piVar37 + -8);
  puVar45 = (uint *)(iVar14 + -5);
  uVar16 = CONCAT11((char)((uVar16 | 0xef0b) >> 8),bVar11) | 0x500b | *puVar45;
  *(undefined2 *)((int)piVar37 + -0x13) = unaff_SS;
  bVar20 = (byte)uVar16;
  *(char *)(iVar22 + -0x3fcb) = *(char *)(iVar22 + -0x3fcb) + bVar20;
  pbVar1 = (byte *)(iVar22 + 10 + (int)puVar45);
  bVar11 = *pbVar1;
  *pbVar1 = *pbVar1 + bVar20;
  puVar44 = (uint *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 6);
  piVar3 = (int *)(iVar22 + 0xb + (int)puVar45);
  iVar14 = iVar17 + *piVar3;
  iVar25 = iVar14 + (uint)CARRY1(bVar11,bVar20);
  if (iVar25 == 0 ||
      (SCARRY2(iVar17,*piVar3) != SCARRY2(iVar14,(uint)CARRY1(bVar11,bVar20))) != iVar25 < 0) {
    DAT_27c4_4640._1_1_ = DAT_27c4_4640._1_1_ + (char)iVar25;
    puVar44 = (uint *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 7);
  }
  piVar37[-9] = iVar22 + 10;
  piVar37[-10] = 0xc;
  uVar27 = piVar37[-10];
  piVar37[-10] = uVar16;
  piVar37[-10] = 0xc;
  piVar37[-0xb] = 0x27c4;
  uVar27 = uVar27 | *puVar44;
  *(byte *)(puVar44 + 6) = (byte)puVar44[6] | (byte)(uVar16 - 1);
  puVar2 = (uint *)((int)puVar44 + iVar22 + 0x5a);
  *puVar2 = *puVar2 | uVar16 - 1;
  piVar37[-0xc] = iVar22 + 0xb;
  uVar16 = *(uint *)((int)piVar37 + -0x19);
  *(undefined2 *)((int)piVar37 + -0x19) = 0x27c4;
  pcVar40 = (char *)((uint)puVar44 | s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._10_2_);
  bVar12 = (byte)uVar16;
  pcVar40[0xe] = pcVar40[0xe] | bVar12;
  *(uint *)(pcVar40 + iVar22 + 0x5b) = *(uint *)(pcVar40 + iVar22 + 0x5b) | uVar16;
  *(int *)((int)piVar37 + -0x1b) = iVar22 + 0xc;
  iVar14 = iVar22 + 0xd;
  uVar6 = piVar37[-0xe];
  *(byte *)(iVar14 + uVar27) = *(byte *)(iVar14 + uVar27) | (byte)uVar6;
  out(uVar21 + 5,uVar16);
  piVar37[-0xe] = uVar46;
  *(char *)(iVar14 + uVar27) = *(char *)(iVar14 + uVar27) + bVar12;
  piVar37[-0xf] = uVar16;
  piVar37[-0x10] = 0x10;
  piVar37[-0x11] = 0x27c4;
  uVar38 = (uint)(piVar37 + -0x11) | uVar16;
  *(char *)(uVar27 + 0x10) = *(char *)(uVar27 + 0x10) + (byte)uVar6 + 1;
  *(uint *)(uVar38 - 1) = uVar16;
  *(int *)(uVar38 - 3) = iVar22 + 0xc;
  *(undefined2 *)(uVar38 - 5) = 0x11;
  *(undefined2 *)(uVar38 - 7) = 0x27c4;
  *(undefined2 *)(uVar38 - 9) = 0x11;
  *(int *)(uVar38 - 0xb) = iVar14;
  *(uint *)(uVar38 - 0xd) = uVar38 - 0xb;
  bVar11 = *(byte *)*(undefined2 *)(uVar38 - 0xd);
  bVar5 = bVar12 + *(byte *)*(undefined2 *)(uVar38 - 0xd);
  bVar13 = bVar5 + (0xf6ff < uVar16);
  bVar9 = 9 < (bVar13 & 0xf) | in_AF;
  bVar13 = bVar13 + bVar9 * '\x06';
  *(int *)(uVar38 - 0xd) = iVar22 + 0xe;
  uVar46 = SUB42(s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._13_4_,2);
  piVar39 = (int *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._13_4_;
  bVar20 = *(byte *)(iVar22 + 0x5a);
  iVar14 = *piVar39;
  *piVar39 = 0x12;
  bVar11 = ((bVar13 + (0x90 < (bVar13 & 0xf0) |
                      (CARRY1(bVar12,bVar11) || CARRY1(bVar5,0xf6ff < uVar16)) |
                      bVar9 * (0xf9 < bVar13)) * '`' | bVar20) - 1 | 5) - pcVar40[0x14];
  pbVar1 = (byte *)(pcVar40 + 2 + iVar22 + 0x10);
  *pbVar1 = *pbVar1 & 0x84;
  pcVar4 = pcVar40 + 2;
  *pcVar4 = *pcVar4 + bVar11;
  pcVar40[0x16] = pcVar40[0x16] | bVar11 | 5;
  pbVar1 = (byte *)(pcVar40 + 3 + iVar22 + 0x10);
  *pbVar1 = *pbVar1 & 0x85;
  pcVar4 = pcVar40 + 3;
  *pcVar4 = *pcVar4 + (bVar11 | 5);
  piVar39[-2] = uVar46;
  pcVar4 = pcVar40 + 2 + iVar22 + -0x7ace;
  *pcVar4 = *pcVar4 + (bVar11 | 5);
  pcVar4 = pcVar40 + 2;
  *pcVar4 = *pcVar4 + (bVar11 | 5);
  *(undefined2 *)((int)piVar39 + -7) = 0x14;
  *(int *)((int)piVar39 + -9) = uVar21 + 8;
  cVar10 = pcVar40[0x15];
  pbVar1 = (byte *)(pcVar40 + 1 + iVar22 + 0x11);
  *pbVar1 = *pbVar1 & 0x85;
  pcVar4 = pcVar40 + 1;
  *pcVar4 = *pcVar4 + (bVar11 | 5) + cVar10;
  *(int *)((int)piVar39 + -0xb) = iVar14 + 2;
  uVar46 = *(undefined2 *)((int)piVar39 + -0xb);
  pcVar40[iVar22 + 0x12] = pcVar40[iVar22 + 0x12] & 0x85;
  *pcVar40 = *pcVar40 + ((byte)uVar46 | 5);
  *(int *)((int)piVar39 + -0xb) = iVar14 + 2;
                    /* WARNING: Does not return */
  pcVar7 = (code *)invalidInstructionException();
  (*pcVar7)();
}

