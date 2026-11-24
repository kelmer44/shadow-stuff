
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_001b(int param_1)

{
  undefined2 *puVar1;
  undefined2 *puVar2;
  uint uVar3;
  int iVar4;
  undefined2 *puVar5;
  undefined2 *puVar6;
  undefined2 unaff_SS;
  undefined2 uVar7;
  
  uVar7 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  puVar5 = (undefined2 *)((int)_DAT_27c4_59f0 + *(int *)0x0);
  iVar4 = 200;
  puVar6 = puVar5;
  do {
    puVar6 = (undefined2 *)((int)puVar6 + param_1);
    for (uVar3 = 0x140U - param_1 >> 1; uVar3 != 0; uVar3 = uVar3 - 1) {
      puVar2 = puVar5;
      puVar5 = puVar5 + 1;
      puVar1 = puVar6;
      puVar6 = puVar6 + 1;
      *puVar2 = *puVar1;
    }
    puVar5 = (undefined2 *)((int)puVar5 + param_1);
    iVar4 = iVar4 + -1;
  } while (iVar4 != 0);
  return;
}

