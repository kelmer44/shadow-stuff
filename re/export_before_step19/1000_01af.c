
/* WARNING (jumptable): Unable to track spacebase fully for stack */
/* WARNING: Unable to track spacebase fully for stack */

void FUN_1000_01af(void)

{
  byte *pbVar1;
  char *pcVar2;
  char *pcVar3;
  undefined2 uVar4;
  char cVar5;
  byte bVar6;
  undefined1 *puVar7;
  uint uVar8;
  int iVar9;
  int extraout_DX;
  int extraout_DX_00;
  int in_BX;
  int unaff_SI;
  char *pcVar10;
  char *pcVar11;
  char *pcVar12;
  undefined2 uVar13;
  undefined2 unaff_SS;
  bool bVar14;
  undefined1 uVar15;
  undefined2 in_stack_00000000;
  uint auStack_4 [2];
  
  uVar4 = uRam000101c6;
  auStack_4[1] = 0x1be;
  FUN_1000_01a7();
  auStack_4[1] = 3;
  auStack_4[0] = 0x1000;
  cVar5 = FUN_1000_010d();
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar5;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar5;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar5;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar5;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar5;
  uRam000101c8 = auStack_4[1];
  uRam000101cc = uVar4;
  uVar13 = *(undefined2 *)&DAT_27c4_007b;
  pbVar1 = (byte *)((int)(undefined2 *)&DAT_27c4_007f + 1);
  pcVar10 = (char *)(*(int *)&DAT_27c4_0075 + 2);
  uVar8 = 1;
  uRam000101ca = in_stack_00000000;
  if (2 < *(byte *)&DAT_27c4_007d) {
    uVar13 = *(undefined2 *)&DAT_27c4_0077;
    uVar8 = 0x7f;
    pcVar11 = pcVar10;
    do {
      if (uVar8 == 0) break;
      uVar8 = uVar8 - 1;
      pcVar2 = pcVar11;
      pcVar11 = pcVar11 + 1;
    } while (*pcVar2 != '\0');
    if (uVar8 == 0) goto LAB_1000_0286;
    uVar8 = uVar8 ^ 0x7f;
  }
  puVar7 = (undefined1 *)(*pbVar1 + 2 + uVar8 & 0xfffe);
  pcVar11 = &stack0x0000 + -(int)puVar7;
  if (puVar7 <= &stack0x0000) {
    *(uint *)(pcVar11 + -2) = uVar8;
    pcVar12 = pcVar11;
    while (uVar8 - 1 != 0) {
      pcVar3 = pcVar12;
      pcVar12 = pcVar12 + 1;
      pcVar2 = pcVar10;
      pcVar10 = pcVar10 + 1;
      *pcVar3 = *pcVar2;
      uVar8 = uVar8 - 1;
    }
    bVar14 = false;
    *pcVar12 = '\0';
    uVar15 = uVar8 == 0;
LAB_1000_0242:
    *(undefined2 *)(pcVar11 + -4) = 0x245;
    bVar6 = FUN_1000_025e();
    iVar9 = extraout_DX;
    if (bVar14 || (bool)uVar15) {
      do {
        uVar13 = uRam000101cc;
        if (bVar14) {
          iVar9 = *(int *)(pcVar11 + -2) + iVar9;
          *(uint *)&DAT_27c4_006b = uVar8;
          pcVar10 = pcVar11 + (uVar8 + 1) * -4;
          if (pcVar11 < (char *)((uVar8 + 1) * 4)) goto LAB_1000_0286;
          *(undefined2 *)&DAT_27c4_006d = pcVar10;
          *(undefined2 *)&DAT_27c4_006f = unaff_SS;
          goto LAB_1000_02ae;
        }
        *(undefined2 *)(pcVar11 + -4) = 0x24c;
        bVar6 = FUN_1000_025e();
        iVar9 = extraout_DX_00;
      } while (!bVar14 && !(bool)uVar15);
    }
    if ((bVar6 != 0x20) && (bVar6 != 0xd)) goto code_r0x00010256;
    goto LAB_1000_025a;
  }
LAB_1000_0286:
  FUN_1000_01af();
  return;
code_r0x00010256:
  bVar14 = bVar6 < 9;
  uVar15 = bVar6 == 9;
  if ((bool)uVar15) {
LAB_1000_025a:
    bVar14 = false;
    uVar15 = true;
  }
  goto LAB_1000_0242;
  while( true ) {
    *(char **)pcVar10 = pcVar11;
    *(undefined2 *)(pcVar10 + 2) = unaff_SS;
    pcVar10 = pcVar10 + 4;
    do {
      pcVar2 = pcVar11;
      pcVar11 = pcVar11 + 1;
      iVar9 = iVar9 + -1;
    } while (iVar9 != 0 && *pcVar2 != '\0');
    if (*pcVar2 != '\0') break;
LAB_1000_02ae:
    if (iVar9 == 0) break;
  }
  pcVar10[0] = '\0';
  pcVar10[1] = '\0';
  (pcVar10 + 2)[0] = '\0';
  (pcVar10 + 2)[1] = '\0';
                    /* WARNING: Could not recover jumptable at 0x000102c9. Too many branches */
                    /* WARNING: Treating indirect jump as call */
  (*(code *)(ulong)uRam000101c8)();
  return;
}

