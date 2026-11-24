
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_04e8(int param_1,int param_2,int param_3,int param_4,undefined1 param_5)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  byte bVar5;
  uint uVar6;
  uint uVar7;
  undefined1 *puVar8;
  uint uVar9;
  uint uVar10;
  undefined2 unaff_SS;
  undefined2 uVar11;
  
  iVar1 = param_1;
  iVar4 = param_4;
  if (param_3 < param_1) {
    iVar1 = param_3;
    param_3 = param_1;
    iVar4 = param_2;
    param_2 = param_4;
  }
  uVar7 = (uint)(iVar1 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7));
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < iVar1) {
    uVar7 = uVar7 | 2;
  }
  if (param_2 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    uVar7 = uVar7 | 4;
  }
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < param_2) {
    uVar7 = uVar7 | 8;
  }
  uVar9 = (uint)(param_3 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7));
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < param_3) {
    uVar9 = uVar9 | 2;
  }
  if (iVar4 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    uVar9 = uVar9 | 4;
  }
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < iVar4) {
    uVar9 = uVar9 | 8;
  }
  iVar2 = param_3;
  iVar3 = iVar4;
  if (uVar7 != 0 || uVar9 != 0) {
    do {
      if ((uVar7 & uVar9) != 0) {
        return;
      }
      uVar10 = uVar7;
      if ((uVar7 == 0) && (uVar10 = uVar9, uVar9 == 0)) {
        uVar10 = uVar7;
      }
      DAT_27c4_4b28 = 8;
      iVar4 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5);
      if ((uVar10 & 8) == 0) {
        iVar4 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3);
        DAT_27c4_4b28 = 4;
        if ((uVar10 & 4) == 0) {
          iVar4 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9);
          DAT_27c4_4b28 = 2;
          if ((uVar10 & 2) == 0) {
            iVar4 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7);
            DAT_27c4_4b28 = 1;
          }
        }
      }
      if ((DAT_27c4_4b28 & 0xc) == 0) {
        DAT_27c4_4b2e =
             (int)(((long)(iVar4 - iVar1) * (long)(iVar3 - param_2)) / (long)(iVar2 - iVar1)) +
             param_2;
        DAT_27c4_4b2c = iVar4;
      }
      else {
        DAT_27c4_4b2c =
             (int)(((long)(iVar4 - param_2) * (long)(iVar2 - iVar1)) / (long)(iVar3 - param_2)) +
             iVar1;
        DAT_27c4_4b2e = iVar4;
      }
      DAT_27c4_4b2a = (uint)(DAT_27c4_4b2c < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7));
      if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < DAT_27c4_4b2c) {
        DAT_27c4_4b2a = DAT_27c4_4b2a | 2;
      }
      if (DAT_27c4_4b2e < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
        DAT_27c4_4b2a = DAT_27c4_4b2a | 4;
      }
      if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < DAT_27c4_4b2e) {
        DAT_27c4_4b2a = DAT_27c4_4b2a | 8;
      }
      param_3 = DAT_27c4_4b2c;
      iVar4 = DAT_27c4_4b2e;
      uVar6 = DAT_27c4_4b2a;
      if (uVar7 == uVar10) {
        iVar1 = DAT_27c4_4b2c;
        param_3 = iVar2;
        iVar4 = iVar3;
        param_2 = DAT_27c4_4b2e;
        uVar7 = DAT_27c4_4b2a;
        uVar6 = uVar9;
      }
      iVar2 = param_3;
      iVar3 = iVar4;
      uVar9 = uVar6;
    } while (uVar7 != 0 || uVar6 != 0);
  }
  uVar7 = param_3 - iVar1;
  uVar9 = iVar4 - param_2;
  if ((uVar9 == 0) && (uVar7 == 0)) {
    return;
  }
  uVar11 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  puVar8 = (undefined1 *)((int)_DAT_27c4_59f0 + iVar1 + *(int *)(param_2 << 1));
  *puVar8 = param_5;
  iVar1 = 0x140;
  if ((int)uVar9 < 0) {
    uVar9 = -uVar9;
    iVar1 = -0x140;
  }
  bVar5 = 2;
  if ((int)uVar9 < (int)uVar7) {
    uVar6 = uVar7 >> 1;
    uVar10 = uVar7;
    do {
      puVar8 = puVar8 + 1;
      uVar6 = uVar6 + uVar9;
      if ((int)uVar7 <= (int)uVar6) {
        uVar6 = uVar6 - uVar7;
        puVar8 = puVar8 + iVar1;
      }
      bVar5 = bVar5 + 1;
      if ((bVar5 & 2) != 0) {
        *puVar8 = param_5;
      }
      uVar10 = uVar10 - 1;
    } while (uVar10 != 0);
  }
  else {
    uVar6 = uVar9 >> 1;
    uVar10 = uVar9;
    do {
      puVar8 = puVar8 + iVar1;
      uVar6 = uVar6 + uVar7;
      if ((int)uVar9 <= (int)uVar6) {
        uVar6 = uVar6 - uVar9;
        puVar8 = puVar8 + 1;
      }
      bVar5 = bVar5 + 1;
      if ((bVar5 & 2) != 0) {
        *puVar8 = param_5;
      }
      uVar10 = uVar10 - 1;
    } while (uVar10 != 0);
  }
  return;
}

