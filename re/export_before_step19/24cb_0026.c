
void __cdecl16far
FUN_24cb_0026(undefined4 param_1,int param_2,undefined4 param_3,int param_4,int param_5)

{
  undefined2 *puVar1;
  undefined2 *puVar2;
  uint uVar3;
  undefined2 *puVar4;
  undefined2 *puVar5;
  undefined2 unaff_SS;
  
  puVar4 = (undefined2 *)((int)param_1 + *(int *)(param_2 << 1));
  puVar5 = (undefined2 *)((int)param_3 + *(int *)(param_4 << 1));
  for (uVar3 = (uint)(param_5 * 0x140) >> 1; uVar3 != 0; uVar3 = uVar3 - 1) {
    puVar2 = puVar5;
    puVar5 = puVar5 + 1;
    puVar1 = puVar4;
    puVar4 = puVar4 + 1;
    *puVar2 = *puVar1;
  }
  return;
}

