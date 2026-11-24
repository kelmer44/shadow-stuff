
/* WARNING (jumptable): Unable to track spacebase fully for stack */
/* WARNING: Unable to track spacebase fully for stack */

void FUN_1000_010d(uint param_1,undefined2 param_2)

{
  byte *pbVar1;
  char *pcVar2;
  char *pcVar3;
  code *pcVar4;
  int iVar5;
  undefined2 uVar6;
  char cVar7;
  byte bVar8;
  undefined1 *puVar9;
  uint uVar10;
  int iVar11;
  int extraout_DX;
  int extraout_DX_00;
  int in_BX;
  int unaff_SI;
  char *pcVar12;
  char *pcVar13;
  char *pcVar14;
  undefined2 uVar15;
  undefined2 unaff_SS;
  bool bVar16;
  undefined1 uVar17;
  
  uVar15 = uRam000101c6;
  FUN_1000_0172();
  (*(code *)*(undefined2 *)0x5d7c)(0x1000);
  pcVar4 = (code *)swi(0x21);
  (*pcVar4)();
  uVar6 = uRam000101c6;
  param_1 = 0x1be;
  FUN_1000_01a7();
  param_1 = 3;
  cVar7 = FUN_1000_010d();
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar7;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar7;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar7;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar7;
  *(char *)(in_BX + unaff_SI) = *(char *)(in_BX + unaff_SI) + cVar7;
  uRam000101c8 = param_1;
  uRam000101ca = param_2;
  uRam000101cc = uVar6;
  uVar15 = *(undefined2 *)&DAT_27c4_007b;
  pbVar1 = (byte *)((int)(undefined2 *)&DAT_27c4_007f + 1);
  pcVar12 = (char *)(*(int *)&DAT_27c4_0075 + 2);
  uVar10 = 1;
  if (2 < *(byte *)&DAT_27c4_007d) {
    uVar15 = *(undefined2 *)&DAT_27c4_0077;
    uVar10 = 0x7f;
    pcVar13 = pcVar12;
    do {
      if (uVar10 == 0) break;
      uVar10 = uVar10 - 1;
      pcVar2 = pcVar13;
      pcVar13 = pcVar13 + 1;
    } while (*pcVar2 != '\0');
    if (uVar10 == 0) goto LAB_1000_0286;
    uVar10 = uVar10 ^ 0x7f;
  }
  puVar9 = (undefined1 *)(*pbVar1 + 2 + uVar10 & 0xfffe);
  iVar5 = -(int)puVar9;
  pcVar13 = (char *)((int)&param_2 + iVar5);
  if (puVar9 <= &param_2) {
    *(uint *)((int)&param_1 + iVar5) = uVar10;
    pcVar14 = pcVar13;
    while (uVar10 - 1 != 0) {
      pcVar3 = pcVar14;
      pcVar14 = pcVar14 + 1;
      pcVar2 = pcVar12;
      pcVar12 = pcVar12 + 1;
      *pcVar3 = *pcVar2;
      uVar10 = uVar10 - 1;
    }
    bVar16 = false;
    *pcVar14 = '\0';
    uVar17 = uVar10 == 0;
LAB_1000_0242:
    *(undefined2 *)(&stack0x0000 + iVar5) = 0x245;
    bVar8 = FUN_1000_025e();
    iVar11 = extraout_DX;
    if (bVar16 || (bool)uVar17) {
      do {
        uVar15 = uRam000101cc;
        if (bVar16) {
          iVar11 = *(int *)((int)&param_1 + iVar5) + iVar11;
          *(uint *)&DAT_27c4_006b = uVar10;
          pcVar12 = pcVar13 + (uVar10 + 1) * -4;
          if (pcVar13 < (char *)((uVar10 + 1) * 4)) goto LAB_1000_0286;
          *(undefined2 *)&DAT_27c4_006d = pcVar12;
          *(undefined2 *)&DAT_27c4_006f = unaff_SS;
          goto LAB_1000_02ae;
        }
        *(undefined2 *)(&stack0x0000 + iVar5) = 0x24c;
        bVar8 = FUN_1000_025e();
        iVar11 = extraout_DX_00;
      } while (!bVar16 && !(bool)uVar17);
    }
    if ((bVar8 != 0x20) && (bVar8 != 0xd)) goto code_r0x00010256;
    goto LAB_1000_025a;
  }
LAB_1000_0286:
  FUN_1000_01af();
  return;
code_r0x00010256:
  bVar16 = bVar8 < 9;
  uVar17 = bVar8 == 9;
  if ((bool)uVar17) {
LAB_1000_025a:
    bVar16 = false;
    uVar17 = true;
  }
  goto LAB_1000_0242;
  while( true ) {
    *(char **)pcVar12 = pcVar13;
    *(undefined2 *)(pcVar12 + 2) = unaff_SS;
    pcVar12 = pcVar12 + 4;
    do {
      pcVar2 = pcVar13;
      pcVar13 = pcVar13 + 1;
      iVar11 = iVar11 + -1;
    } while (iVar11 != 0 && *pcVar2 != '\0');
    if (*pcVar2 != '\0') break;
LAB_1000_02ae:
    if (iVar11 == 0) break;
  }
  pcVar12[0] = '\0';
  pcVar12[1] = '\0';
  (pcVar12 + 2)[0] = '\0';
  (pcVar12 + 2)[1] = '\0';
                    /* WARNING: Could not recover jumptable at 0x000102c9. Too many branches */
                    /* WARNING: Treating indirect jump as call */
  (*(code *)(ulong)uRam000101c8)();
  return;
}

