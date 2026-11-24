
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_0059(int param_1)

{
  undefined2 *puVar1;
  undefined2 *puVar2;
  uint uVar3;
  int iVar4;
  uint uVar5;
  undefined2 *puVar6;
  undefined2 *puVar7;
  undefined2 uVar8;
  
  uVar8 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  puVar6 = (undefined2 *)((int)_DAT_27c4_59f0 + -0x602);
  puVar7 = (undefined2 *)((int)puVar6 - param_1);
  uVar5 = 0x140U - param_1 >> 1;
  iVar4 = 200;
  uVar3 = uVar5;
  do {
    for (; uVar3 != 0; uVar3 = uVar3 - 1) {
      puVar2 = puVar6;
      puVar6 = puVar6 + -1;
      puVar1 = puVar7;
      puVar7 = puVar7 + -1;
      *puVar2 = *puVar1;
    }
    puVar7 = (undefined2 *)((int)puVar7 - param_1);
    puVar6 = (undefined2 *)((int)puVar6 - param_1);
    iVar4 = iVar4 + -1;
    uVar3 = uVar5;
  } while (iVar4 != 0);
  return;
}

