
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_24d5_023e(int param_1,int param_2,int param_3,undefined1 param_4)

{
  undefined2 *puVar1;
  uint uVar2;
  uint uVar3;
  undefined2 *puVar4;
  undefined2 uVar5;
  undefined2 unaff_SS;
  
  if ((param_1 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9)) &&
     (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7) <= param_3)) {
    if (param_1 < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7)) {
      param_1 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7);
    }
    if (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9) < param_3) {
      param_3 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9);
    }
    if ((*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3) <= param_2) &&
       (param_2 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5))) {
      uVar2 = (param_3 - param_1) + 1;
      uVar5 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
      puVar4 = (undefined2 *)((int)_DAT_27c4_59f0 + *(int *)(param_2 << 1) + param_1);
      for (uVar3 = uVar2 >> 1; uVar3 != 0; uVar3 = uVar3 - 1) {
        puVar1 = puVar4;
        puVar4 = puVar4 + 1;
        *puVar1 = CONCAT11(param_4,param_4);
      }
      for (uVar2 = uVar2 & 1; uVar2 != 0; uVar2 = uVar2 - 1) {
        puVar1 = puVar4;
        puVar4 = (undefined2 *)((int)puVar4 + 1);
        *(undefined1 *)puVar1 = param_4;
      }
    }
  }
  return;
}

