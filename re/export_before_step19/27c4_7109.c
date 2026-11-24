
/* WARNING: Instruction at (ram,0x0002ee11) overlaps instruction at (ram,0x0002ee10)
    */
/* WARNING: Unable to track spacebase fully for stack */
/* WARNING: Removing unreachable block (ram,0x0002ed9d) */
/* WARNING: Removing unreachable block (ram,0x0002eda2) */
/* WARNING: Removing unreachable block (ram,0x0002efbf) */

void FUN_27c4_7109(uint param_1)

{
  uint *puVar1;
  byte *pbVar2;
  char *pcVar3;
  int *piVar4;
  byte bVar5;
  undefined2 uVar6;
  code *pcVar7;
  byte bVar8;
  byte bVar9;
  byte bVar10;
  byte bVar11;
  undefined1 uVar13;
  int iVar12;
  byte bVar14;
  char cVar15;
  uint uVar16;
  int iVar17;
  uint in_DX;
  uint uVar18;
  int in_BX;
  byte *pbVar19;
  undefined1 *puVar20;
  char cVar21;
  int *piVar22;
  uint uVar23;
  int *piVar24;
  int unaff_BP;
  int iVar25;
  int iVar26;
  undefined1 *unaff_SI;
  uint *puVar27;
  char *pcVar28;
  int unaff_DI;
  uint *puVar29;
  uint uVar30;
  undefined2 uVar31;
  undefined2 unaff_SS;
  bool bVar32;
  byte in_AF;
  uint in_stack_00000000;
  undefined1 *puStack_8;
  byte *pbStack_6;
  undefined1 *puStack_4;
  uint uStack_2;
  
  pbVar19 = (byte *)(in_BX + -1);
  puVar1 = (uint *)(unaff_SI + unaff_BP + 2);
  uVar16 = *puVar1;
  *puVar1 = *puVar1 + in_stack_00000000;
  uVar13 = (undefined1)(in_stack_00000000 >> 8);
  uVar16 = CONCAT11(uVar13,((char)in_stack_00000000 - pbVar19[unaff_DI]) -
                           CARRY2(uVar16,in_stack_00000000)) ^ 3;
  cVar15 = (char)uVar16;
  pbVar19[(int)unaff_SI] = pbVar19[(int)unaff_SI] + cVar15;
  *(uint *)(pbVar19 + (int)unaff_SI) = *(uint *)(pbVar19 + (int)unaff_SI) ^ uVar16;
  pbVar19[(int)unaff_SI] = pbVar19[(int)unaff_SI] + cVar15;
  *(uint *)(pbVar19 + (int)unaff_SI) = *(uint *)(pbVar19 + (int)unaff_SI) ^ uVar16;
  pbVar19[(int)unaff_SI] = pbVar19[(int)unaff_SI] + cVar15;
  uStack_2 = CONCAT11(uVar13,cVar15 + '\v');
  out(*unaff_SI,in_DX);
  pbStack_6 = (byte *)(byte *)((long)*(int *)(unaff_SI + 0x4e) * 0x756f);
  if ((byte *)(long)(int)pbStack_6 == (byte *)((long)*(int *)(unaff_SI + 0x4e) * 0x756f)) {
    *(uint *)(pbVar19 + param_1) = *(uint *)(pbVar19 + param_1) ^ param_1;
    uStack_2 = uStack_2 + *(int *)(pbVar19 + (int)pbStack_6);
    puStack_4 = (undefined1 *)&uStack_2;
    cVar15 = (char)&param_1;
    uVar18 = in_DX + 1;
    pbStack_6 = pbStack_6 + -1;
    iVar26 = unaff_BP + 4;
    puVar1 = (uint *)(pbStack_6 + iVar26);
    uVar16 = *puVar1;
    *puVar1 = *puVar1 + uStack_2;
    *(uint *)(pbVar19 + (int)&puStack_8 + 1) =
         (*(int *)(pbVar19 + (int)&puStack_8 + 1) - uStack_2) - (uint)CARRY2(uVar16,uStack_2);
    out(3,uStack_2);
    pbVar19[(int)pbStack_6] = pbVar19[(int)pbStack_6] + (char)uStack_2;
    bVar9 = (byte)(uStack_2 + 1);
    pbVar19[(int)pbStack_6] = pbVar19[(int)pbStack_6] + bVar9;
    pbVar19[(int)pbStack_6] = pbVar19[(int)pbStack_6] + bVar9;
    pbVar19[(int)pbStack_6] = pbVar19[(int)pbStack_6] + bVar9;
    iVar12 = CONCAT11((char)(uStack_2 + 1 >> 8),bVar9 + 10);
    iVar25 = iVar26;
    if (0xf5 < bVar9) {
      out(*(undefined2 *)pbStack_6,uVar18);
      pbStack_6 = pbVar19;
      puStack_4 = (undefined1 *)&uStack_2;
      if (in_DX != 0xfffe) goto LAB_27c4_723d;
      pbStack_6 = (byte *)(*(int *)(unaff_BP + 0x10) * 0x160b);
      puVar20 = (undefined1 *)0x0;
      puStack_4 = (undefined1 *)&uStack_2;
      goto code_r0x0002ee13;
    }
  }
  else {
    uVar18 = in_DX ^ *(uint *)(pbVar19 + (int)pbStack_6);
    puVar20 = (undefined1 *)((uint)pbVar19 | *(uint *)(param_1 + 3));
    pcVar3 = (char *)(unaff_BP + 2 + param_1);
    *pcVar3 = *pcVar3 + (char)&stack0x0001;
    iVar25 = unaff_BP + 4;
    pbVar2 = pbStack_6 + -1 + iVar25;
    *(uint *)pbVar2 = *(int *)pbVar2 + uStack_2;
    iVar12 = CONCAT11(uVar13,pbStack_6[-1]) + *(int *)(puVar20 + (int)pbStack_6);
    cVar21 = (char)((uint)puVar20 >> 8);
    puVar20[iVar25] = puVar20[iVar25] + cVar21;
    cVar15 = (char)iVar12;
    puVar20[(int)pbStack_6] = puVar20[(int)pbStack_6] + cVar15;
    puVar20[iVar25] = puVar20[iVar25] + cVar21;
    puVar20[(int)pbStack_6] = puVar20[(int)pbStack_6] + cVar15;
    puVar20[(int)pbStack_6] = puVar20[(int)pbStack_6] + cVar15;
    pbVar19 = (byte *)((uint)puVar20 | *(uint *)(puVar20 + 0x54));
    *pbVar19 = *pbVar19 + cVar15;
    param_1 = uStack_2;
    puStack_4 = puVar20;
    uStack_2 = uVar18;
code_r0x0002ee13:
    iVar25 = unaff_BP + 3;
    *(int *)(pbStack_6 + iVar25) = *(int *)(pbStack_6 + iVar25) + iVar12;
    bVar9 = (byte)iVar12;
    pbVar19[(int)pbStack_6] = pbVar19[(int)pbStack_6] + bVar9;
    pbVar19[(int)pbStack_6] = pbVar19[(int)pbStack_6] + bVar9;
    uVar16 = (int)&param_1 + 1U | *(uint *)(iVar25 + ((int)puVar20 - 1U));
    out(uVar18,iVar12);
    bVar32 = CARRY1(DAT_27c4_4547,bVar9);
    DAT_27c4_4547 = DAT_27c4_4547 + bVar9;
    bVar8 = ((bVar9 + 5 + bVar32) - (char)*(undefined2 *)(pbVar19 + (int)puVar20)) -
            (0xfa < bVar9 || CARRY1(bVar9 + 5,bVar32));
    pbStack_6[iVar25] = pbStack_6[iVar25] & 0x84;
    pbVar2 = pbStack_6;
    bVar9 = *pbVar2;
    bVar14 = (byte)uVar16;
    *pbVar2 = *pbVar2 + bVar14;
    uVar18 = uVar18 + 1;
    piVar4 = (int *)(iVar25 + ((int)puVar20 - 2U));
    *piVar4 = *piVar4 + (uVar16 - 1) + (uint)CARRY1(bVar9,bVar14);
    pbVar19[(int)(pbStack_6 + 3)] = pbVar19[(int)(pbStack_6 + 3)] | bVar8;
    pbVar19 = pbVar19 + 3;
    cVar15 = bVar14 - 1;
    pbStack_6 = pbStack_6 + -1;
    iVar12 = (bVar8 | 0x49) + 0x7605;
  }
  pbVar19 = pbVar19 + 2;
  iVar26 = iVar25 + 4;
  *pbVar19 = *pbVar19 ^ cVar15 + 2U;
  iVar12 = (byte)(((byte)iVar12 | 0x46) - 2 | 0xb) + 0x1b;
  pbStack_6[iVar25 + 5] = pbStack_6[iVar25 + 5] & 0x84;
LAB_27c4_723d:
  puStack_8 = (undefined1 *)&pbStack_6;
  *pbVar19 = *pbVar19 + (char)iVar12;
  piVar22 = (int *)*(int **)pbVar19;
  iVar12 = *piVar22;
  *(int *)((int)piVar22 + 1) = uVar18 + 1;
  *(int *)((int)piVar22 + -1) = (int)piVar22 + 1;
  *(int *)((int)piVar22 + -1) = iVar26 + 4;
  uVar31 = piVar22[-1];
  *piVar22 = iVar26 + 5;
  iVar25 = iVar26 + 6;
  uVar6 = *(undefined2 *)((int)piVar22 + -1);
  syscall();
  bVar9 = (byte)uVar31 | 0xb | s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0xb];
  *(byte *)(iVar26 + 0xd) = *(byte *)(iVar26 + 0xd) & 0x86;
  bVar32 = CARRY1(s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[4],bVar9);
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[4] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[4] + bVar9;
  *piVar22 = uVar18 + 3;
  piVar22[-1] = iVar25;
  piVar22[-2] = uVar18 + 3;
  piVar22[-3] = 9;
  cVar15 = (char)uVar6 + '\x01' + ((char *)(iVar12 + -3))[iVar25] + bVar32;
  pcVar3 = (char *)(iVar12 + -3);
  *pcVar3 = *pcVar3 + cVar15;
  cVar15 = cVar15 + '\x01';
  piVar22[-3] = iVar26 + 5;
  piVar22[-4] = 9;
  iVar12 = piVar22[-4];
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0xe] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0xe] + cVar15;
  *(int *)((int)piVar22 + -7) = iVar25;
  uVar16 = piVar22[-4];
  uVar31 = piVar22[-3];
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x10] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x10] + cVar15;
  piVar22[-3] = iVar26 + 7;
  iVar25 = *(int *)((int)piVar22 + -7);
  *(undefined2 *)((int)piVar22 + -7) = uVar31;
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] + (char)iVar25;
  *(undefined2 *)((int)piVar22 + -9) = 0xd;
  iVar25 = iVar25 + 1;
  *(undefined2 *)((int)piVar22 + -0xb) = 9;
  bVar9 = (byte)(uVar16 | 0xef0b) | *(byte *)(iVar12 + -3);
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x12] + bVar9;
  *(byte *)(iVar26 + 0x12) = *(byte *)(iVar26 + 0x12) & 0x85;
  *(char *)(iVar26 + 0x12) = *(char *)(iVar26 + 0x12) + bVar9;
  piVar22[-6] = uVar31;
  s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x11] =
       s_Turbo_C___Copyright__c__1988_Bor_27c4_0004[0x11] + (char)iVar25;
  piVar22[-7] = uVar18 + 5;
  piVar22[-8] = 0xc;
  piVar22[-9] = (int)(piVar22 + -8);
  puVar29 = (uint *)(iVar12 + -5);
  uVar16 = CONCAT11((char)((uVar16 | 0xef0b) >> 8),bVar9) | 0x500b | *puVar29;
  *(undefined2 *)((int)piVar22 + -0x13) = unaff_SS;
  bVar8 = (byte)uVar16;
  *(char *)(iVar26 + -0x3fcb) = *(char *)(iVar26 + -0x3fcb) + bVar8;
  pbVar2 = (byte *)(iVar26 + 10 + (int)puVar29);
  bVar9 = *pbVar2;
  *pbVar2 = *pbVar2 + bVar8;
  puVar27 = (uint *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 6);
  piVar4 = (int *)(iVar26 + 0xb + (int)puVar29);
  iVar12 = iVar25 + *piVar4;
  iVar17 = iVar12 + (uint)CARRY1(bVar9,bVar8);
  if (iVar17 == 0 ||
      (SCARRY2(iVar25,*piVar4) != SCARRY2(iVar12,(uint)CARRY1(bVar9,bVar8))) != iVar17 < 0) {
    DAT_27c4_4640._1_1_ = DAT_27c4_4640._1_1_ + (char)iVar17;
    puVar27 = (uint *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 7);
  }
  piVar22[-9] = iVar26 + 10;
  piVar22[-10] = 0xc;
  uVar30 = piVar22[-10];
  piVar22[-10] = uVar16;
  piVar22[-10] = 0xc;
  piVar22[-0xb] = 0x27c4;
  uVar30 = uVar30 | *puVar27;
  *(byte *)(puVar27 + 6) = (byte)puVar27[6] | (byte)(uVar16 - 1);
  puVar1 = (uint *)((int)puVar27 + iVar26 + 0x5a);
  *puVar1 = *puVar1 | uVar16 - 1;
  piVar22[-0xc] = iVar26 + 0xb;
  uVar16 = *(uint *)((int)piVar22 + -0x19);
  *(undefined2 *)((int)piVar22 + -0x19) = 0x27c4;
  pcVar28 = (char *)((uint)puVar27 | s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._10_2_);
  bVar10 = (byte)uVar16;
  pcVar28[0xe] = pcVar28[0xe] | bVar10;
  *(uint *)(pcVar28 + iVar26 + 0x5b) = *(uint *)(pcVar28 + iVar26 + 0x5b) | uVar16;
  *(int *)((int)piVar22 + -0x1b) = iVar26 + 0xc;
  iVar12 = iVar26 + 0xd;
  uVar6 = piVar22[-0xe];
  *(byte *)(iVar12 + uVar30) = *(byte *)(iVar12 + uVar30) | (byte)uVar6;
  out(uVar18 + 5,uVar16);
  piVar22[-0xe] = uVar31;
  *(char *)(iVar12 + uVar30) = *(char *)(iVar12 + uVar30) + bVar10;
  piVar22[-0xf] = uVar16;
  piVar22[-0x10] = 0x10;
  piVar22[-0x11] = 0x27c4;
  uVar23 = (uint)(piVar22 + -0x11) | uVar16;
  *(char *)(uVar30 + 0x10) = *(char *)(uVar30 + 0x10) + (byte)uVar6 + 1;
  *(uint *)(uVar23 - 1) = uVar16;
  *(int *)(uVar23 - 3) = iVar26 + 0xc;
  *(undefined2 *)(uVar23 - 5) = 0x11;
  *(undefined2 *)(uVar23 - 7) = 0x27c4;
  *(undefined2 *)(uVar23 - 9) = 0x11;
  *(int *)(uVar23 - 0xb) = iVar12;
  *(uint *)(uVar23 - 0xd) = uVar23 - 0xb;
  bVar9 = *(byte *)*(undefined2 *)(uVar23 - 0xd);
  bVar14 = bVar10 + *(byte *)*(undefined2 *)(uVar23 - 0xd);
  bVar11 = bVar14 + (0xf6ff < uVar16);
  bVar5 = 9 < (bVar11 & 0xf) | in_AF;
  bVar11 = bVar11 + bVar5 * '\x06';
  *(int *)(uVar23 - 0xd) = iVar26 + 0xe;
  uVar31 = SUB42(s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._13_4_,2);
  piVar24 = (int *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004._13_4_;
  bVar8 = *(byte *)(iVar26 + 0x5a);
  iVar12 = *piVar24;
  *piVar24 = 0x12;
  bVar9 = ((bVar11 + (0x90 < (bVar11 & 0xf0) |
                     (CARRY1(bVar10,bVar9) || CARRY1(bVar14,0xf6ff < uVar16)) |
                     bVar5 * (0xf9 < bVar11)) * '`' | bVar8) - 1 | 5) - pcVar28[0x14];
  pbVar2 = (byte *)(pcVar28 + 2 + iVar26 + 0x10);
  *pbVar2 = *pbVar2 & 0x84;
  pcVar3 = pcVar28 + 2;
  *pcVar3 = *pcVar3 + bVar9;
  pcVar28[0x16] = pcVar28[0x16] | bVar9 | 5;
  pbVar2 = (byte *)(pcVar28 + 3 + iVar26 + 0x10);
  *pbVar2 = *pbVar2 & 0x85;
  pcVar3 = pcVar28 + 3;
  *pcVar3 = *pcVar3 + (bVar9 | 5);
  piVar24[-2] = uVar31;
  pcVar3 = pcVar28 + 2 + iVar26 + -0x7ace;
  *pcVar3 = *pcVar3 + (bVar9 | 5);
  pcVar3 = pcVar28 + 2;
  *pcVar3 = *pcVar3 + (bVar9 | 5);
  *(undefined2 *)((int)piVar24 + -7) = 0x14;
  *(int *)((int)piVar24 + -9) = uVar18 + 8;
  cVar15 = pcVar28[0x15];
  pbVar2 = (byte *)(pcVar28 + 1 + iVar26 + 0x11);
  *pbVar2 = *pbVar2 & 0x85;
  pcVar3 = pcVar28 + 1;
  *pcVar3 = *pcVar3 + (bVar9 | 5) + cVar15;
  *(int *)((int)piVar24 + -0xb) = iVar12 + 2;
  uVar31 = *(undefined2 *)((int)piVar24 + -0xb);
  pcVar28[iVar26 + 0x12] = pcVar28[iVar26 + 0x12] & 0x85;
  *pcVar28 = *pcVar28 + ((byte)uVar31 | 5);
  *(int *)((int)piVar24 + -0xb) = iVar12 + 2;
                    /* WARNING: Does not return */
  pcVar7 = (code *)invalidInstructionException();
  (*pcVar7)();
}

