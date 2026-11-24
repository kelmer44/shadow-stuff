
/* WARNING (jumptable): Unable to track spacebase fully for stack */

void FUN_1000_01d0(undefined2 param_1)

{
  char *pcVar1;
  char *pcVar2;
  byte bVar3;
  undefined1 *puVar4;
  uint uVar5;
  int iVar6;
  int extraout_DX;
  int extraout_DX_00;
  uint uVar7;
  int *piVar8;
  char *pcVar9;
  char *pcVar10;
  undefined2 uVar11;
  int unaff_SS;
  bool bVar12;
  undefined1 uVar13;
  uint in_stack_00000000;
  
  uRam000101ca = param_1;
  uRam000101cc = 0x27c4;
  pcVar9 = (char *)(DAT_27c4_0075 + 2);
  uVar5 = 1;
  uVar11 = DAT_27c4_007b;
  uRam000101c8 = in_stack_00000000;
  if (2 < DAT_27c4_007d) {
    uVar5 = 0x7f;
    pcVar10 = pcVar9;
    do {
      if (uVar5 == 0) break;
      uVar5 = uVar5 - 1;
      pcVar1 = pcVar10;
      pcVar10 = pcVar10 + 1;
    } while (*pcVar1 != '\0');
    if (uVar5 == 0) goto LAB_1000_0286;
    uVar5 = uVar5 ^ 0x7f;
    uVar11 = DAT_27c4_0077;
  }
  puVar4 = (undefined1 *)(*(byte *)((int)(undefined2 *)&DAT_27c4_007f + 1) + 2 + uVar5 & 0xfffe);
  pcVar10 = (char *)((int)&param_1 - (int)puVar4);
  uVar7 = uVar5;
  if (puVar4 <= &param_1) {
    while (uVar7 - 1 != 0) {
      pcVar2 = pcVar10;
      pcVar10 = pcVar10 + 1;
      pcVar1 = pcVar9;
      pcVar9 = pcVar9 + 1;
      *pcVar2 = *pcVar1;
      uVar7 = uVar7 - 1;
    }
    bVar12 = false;
    *pcVar10 = '\0';
    uVar13 = uVar7 == 0;
LAB_1000_0242:
    bVar3 = FUN_1000_025e();
    iVar6 = extraout_DX;
    if (bVar12 || (bool)uVar13) {
      do {
        uVar11 = uRam000101cc;
        if (bVar12) {
          pcVar9 = (char *)&param_1;
          iVar6 = uVar5 + iVar6;
          *(uint *)&DAT_27c4_006b = uVar7;
          piVar8 = &param_1 + (uVar7 + 1) * -2;
          if (&param_1 < (undefined1 *)((uVar7 + 1) * 4)) goto LAB_1000_0286;
          *(undefined2 *)&DAT_27c4_006d = piVar8;
          *(int *)&DAT_27c4_006f = unaff_SS;
          goto LAB_1000_02ae;
        }
        bVar3 = FUN_1000_025e();
        iVar6 = extraout_DX_00;
      } while (!bVar12 && !(bool)uVar13);
    }
    if ((bVar3 != 0x20) && (bVar3 != 0xd)) goto code_r0x00010256;
    goto LAB_1000_025a;
  }
LAB_1000_0286:
  FUN_1000_01af();
  return;
code_r0x00010256:
  bVar12 = bVar3 < 9;
  uVar13 = bVar3 == 9;
  if ((bool)uVar13) {
LAB_1000_025a:
    bVar12 = false;
    uVar13 = true;
  }
  goto LAB_1000_0242;
  while( true ) {
    *piVar8 = (int)pcVar9;
    piVar8[1] = unaff_SS;
    piVar8 = piVar8 + 2;
    do {
      pcVar1 = pcVar9;
      pcVar9 = pcVar9 + 1;
      iVar6 = iVar6 + -1;
    } while (iVar6 != 0 && *pcVar1 != '\0');
    if (*pcVar1 != '\0') break;
LAB_1000_02ae:
    if (iVar6 == 0) break;
  }
  *piVar8 = 0;
  piVar8[1] = 0;
                    /* WARNING: Could not recover jumptable at 0x000102c9. Too many branches */
                    /* WARNING: Treating indirect jump as call */
  (*(code *)(ulong)uRam000101c8)();
  return;
}

