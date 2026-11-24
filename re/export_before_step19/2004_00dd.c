
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_00dd(uint param_1,int param_2)

{
  undefined2 *puVar1;
  undefined2 *puVar2;
  ulong uVar3;
  ulong uVar4;
  uint uVar5;
  int iVar6;
  undefined2 *puVar7;
  undefined2 *puVar8;
  undefined2 unaff_SS;
  
  uVar3 = (ulong)_DAT_27c4_59f0 >> 0x10;
  uVar4 = (ulong)_DAT_27c4_5e82 >> 0x10;
  puVar8 = (undefined2 *)((int)_DAT_27c4_59f0 + *(int *)0x0);
  puVar7 = (undefined2 *)(((int)_DAT_27c4_5e82 + *(int *)0x0 + 0x140) - (param_2 + param_1));
  iVar6 = 200;
  uVar5 = param_1 >> 1;
  do {
    for (; uVar5 != 0; uVar5 = uVar5 - 1) {
      puVar2 = puVar8;
      puVar8 = puVar8 + 1;
      puVar1 = puVar7;
      puVar7 = puVar7 + 1;
      *puVar2 = *puVar1;
    }
    puVar7 = (undefined2 *)((int)puVar7 + (0x140 - param_1));
    puVar8 = (undefined2 *)((int)puVar8 + (0x140 - param_1));
    iVar6 = iVar6 + -1;
    uVar5 = param_1 >> 1;
  } while (iVar6 != 0);
  return;
}

