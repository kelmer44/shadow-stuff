
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_24d5_000a(int param_1,int param_2,int param_3,int param_4,undefined1 param_5)

{
  undefined1 *puVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  uint uVar6;
  uint uVar7;
  uint uVar8;
  uint uVar9;
  undefined1 *puVar10;
  undefined2 unaff_SS;
  undefined2 uVar11;
  
  iVar3 = param_1;
  iVar5 = param_4;
  if (param_3 < param_1) {
    iVar3 = param_3;
    param_3 = param_1;
    iVar5 = param_2;
    param_2 = param_4;
  }
  uVar11 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  if (iVar5 == param_2) {
    if ((iVar3 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9)) &&
       (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7) <= param_3)) {
      if (iVar3 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7)) {
        iVar3 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7);
      }
      if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < param_3) {
        param_3 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9);
      }
      if ((*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3) <= param_2) &&
         (param_2 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5))) {
        puVar10 = (undefined1 *)((int)_DAT_27c4_59f0 + *(int *)(param_2 << 1) + iVar3);
        for (iVar3 = (param_3 - iVar3) + 1; iVar3 != 0; iVar3 = iVar3 + -1) {
          puVar1 = puVar10;
          puVar10 = puVar10 + 1;
          *puVar1 = param_5;
        }
      }
    }
    return;
  }
  uVar7 = (uint)(iVar3 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7));
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < iVar3) {
    uVar7 = uVar7 | 2;
  }
  if (param_2 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    uVar7 = uVar7 | 4;
  }
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < param_2) {
    uVar7 = uVar7 | 8;
  }
  uVar8 = (uint)(param_3 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7));
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < param_3) {
    uVar8 = uVar8 | 2;
  }
  if (iVar5 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    uVar8 = uVar8 | 4;
  }
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < iVar5) {
    uVar8 = uVar8 | 8;
  }
  iVar2 = param_3;
  iVar4 = iVar5;
  if (uVar7 != 0 || uVar8 != 0) {
    do {
      if ((uVar7 & uVar8) != 0) {
        return;
      }
      uVar9 = uVar7;
      if ((uVar7 == 0) && (uVar9 = uVar8, uVar8 == 0)) {
        uVar9 = uVar7;
      }
      DAT_27c4_5a3c = 8;
      iVar5 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5);
      if ((uVar9 & 8) == 0) {
        iVar5 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3);
        DAT_27c4_5a3c = 4;
        if ((uVar9 & 4) == 0) {
          iVar5 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9);
          DAT_27c4_5a3c = 2;
          if ((uVar9 & 2) == 0) {
            iVar5 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7);
            DAT_27c4_5a3c = 1;
          }
        }
      }
      if ((DAT_27c4_5a3c & 0xc) == 0) {
        DAT_27c4_5a42 =
             (int)(((long)(iVar5 - iVar3) * (long)(iVar4 - param_2)) / (long)(iVar2 - iVar3)) +
             param_2;
        DAT_27c4_5a40 = iVar5;
      }
      else {
        DAT_27c4_5a40 =
             (int)(((long)(iVar5 - param_2) * (long)(iVar2 - iVar3)) / (long)(iVar4 - param_2)) +
             iVar3;
        DAT_27c4_5a42 = iVar5;
      }
      DAT_27c4_5a3e = (uint)(DAT_27c4_5a40 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7));
      if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < DAT_27c4_5a40) {
        DAT_27c4_5a3e = DAT_27c4_5a3e | 2;
      }
      if (DAT_27c4_5a42 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
        DAT_27c4_5a3e = DAT_27c4_5a3e | 4;
      }
      if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < DAT_27c4_5a42) {
        DAT_27c4_5a3e = DAT_27c4_5a3e | 8;
      }
      param_3 = DAT_27c4_5a40;
      iVar5 = DAT_27c4_5a42;
      uVar6 = DAT_27c4_5a3e;
      if (uVar7 == uVar9) {
        iVar3 = DAT_27c4_5a40;
        param_3 = iVar2;
        iVar5 = iVar4;
        param_2 = DAT_27c4_5a42;
        uVar7 = DAT_27c4_5a3e;
        uVar6 = uVar8;
      }
      iVar2 = param_3;
      iVar4 = iVar5;
      uVar8 = uVar6;
    } while (uVar7 != 0 || uVar6 != 0);
  }
  uVar7 = param_3 - iVar3;
  uVar8 = iVar5 - param_2;
  if ((uVar8 == 0) && (uVar7 == 0)) {
    return;
  }
  puVar10 = (undefined1 *)((int)_DAT_27c4_59f0 + iVar3 + *(int *)(param_2 << 1));
  *puVar10 = param_5;
  iVar3 = 0x140;
  if ((int)uVar8 < 0) {
    uVar8 = -uVar8;
    iVar3 = -0x140;
  }
  if ((int)uVar8 < (int)uVar7) {
    uVar6 = uVar7 >> 1;
    uVar9 = uVar7;
    do {
      puVar10 = puVar10 + 1;
      uVar6 = uVar6 + uVar8;
      if ((int)uVar7 <= (int)uVar6) {
        uVar6 = uVar6 - uVar7;
        puVar10 = puVar10 + iVar3;
      }
      *puVar10 = param_5;
      uVar9 = uVar9 - 1;
    } while (uVar9 != 0);
  }
  else {
    uVar6 = uVar8 >> 1;
    uVar9 = uVar8;
    do {
      puVar10 = puVar10 + iVar3;
      uVar6 = uVar6 + uVar7;
      if ((int)uVar8 <= (int)uVar6) {
        uVar6 = uVar6 - uVar8;
        puVar10 = puVar10 + 1;
      }
      *puVar10 = param_5;
      uVar9 = uVar9 - 1;
    } while (uVar9 != 0);
  }
  return;
}

