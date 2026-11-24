
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_24ff_002a(int param_1,int param_2,int param_3,int param_4,undefined2 param_5)

{
  undefined2 *puVar1;
  undefined1 uVar2;
  uint uVar3;
  int iVar4;
  uint uVar5;
  undefined2 *puVar6;
  undefined2 uVar7;
  undefined2 unaff_SS;
  
  uVar7 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  _DAT_1fc3_03d8 = param_5;
  if (param_1 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7)) {
    param_1 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7);
  }
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < param_3) {
    param_3 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9);
  }
  if (param_2 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    param_2 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3);
  }
  if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) < param_4) {
    param_4 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5);
  }
  if ((param_1 < param_3) && (param_2 < param_4)) {
    uVar5 = (param_3 - param_1) + 1;
    iVar4 = (param_4 - param_2) + 1;
    puVar6 = (undefined2 *)((int)_DAT_27c4_59f0 + *(int *)(param_2 * 2) + param_1);
    uVar2 = (undefined1)param_5;
    do {
      for (uVar3 = uVar5 >> 1 & 0xff; uVar3 != 0; uVar3 = uVar3 - 1) {
        puVar1 = puVar6;
        puVar6 = puVar6 + 1;
        *puVar1 = CONCAT11(uVar2,uVar2);
      }
      for (uVar3 = uVar5 & 1; uVar3 != 0; uVar3 = uVar3 - 1) {
        puVar1 = puVar6;
        puVar6 = (undefined2 *)((int)puVar6 + 1);
        *(undefined1 *)puVar1 = uVar2;
      }
      puVar6 = (undefined2 *)((int)puVar6 + (0x140 - uVar5));
      iVar4 = iVar4 + -1;
    } while (iVar4 != 0);
  }
  return;
}

