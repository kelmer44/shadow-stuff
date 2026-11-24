
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_250a_000d(int param_1,int param_2)

{
  undefined2 unaff_SS;
  
  if ((((*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 7) <= param_1) &&
       (param_1 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 9))) &&
      (param_2 <= *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5))) &&
     (*(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3) <= param_2)) {
    *(undefined1 *)((int)_DAT_27c4_59f0 + param_1 + *(int *)(param_2 << 1)) = DAT_1fc3_03dc;
  }
  return;
}

