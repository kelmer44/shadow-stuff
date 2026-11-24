
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_0322(int param_1,int param_2)

{
  undefined2 *puVar1;
  int iVar2;
  int iVar3;
  undefined1 *puVar4;
  undefined1 *puVar5;
  undefined2 *puVar6;
  undefined2 uVar7;
  undefined2 unaff_SS;
  undefined2 uVar8;
  
  uVar7 = (undefined2)((ulong)_DAT_27c4_59f4 >> 0x10);
  puVar6 = (undefined2 *)_DAT_27c4_59f4;
  uVar8 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  iVar2 = param_1 + -0x50;
  if (param_1 < 0x50) {
    iVar2 = 0;
  }
  if (0x9f < iVar2) {
    iVar2 = 0x9f;
  }
  iVar3 = param_2 + -0x50;
  if (param_2 < 0x50) {
    iVar3 = 0;
  }
  if (99 < iVar3) {
    iVar3 = 99;
  }
  puVar4 = (undefined1 *)((int)_DAT_27c4_59f0 + *(int *)(iVar3 * 2) + iVar2);
  iVar2 = 100;
  do {
    iVar3 = 0xa0;
    do {
      puVar5 = puVar4;
      puVar1 = puVar6;
      puVar6 = puVar6 + 1;
      *puVar1 = CONCAT11(*puVar5,*puVar5);
      iVar3 = iVar3 + -1;
      puVar4 = puVar5 + 1;
    } while (iVar3 != 0);
    iVar3 = 0xa0;
    puVar5 = puVar5 + -0x9f;
    do {
      puVar4 = puVar5;
      puVar1 = puVar6;
      puVar6 = puVar6 + 1;
      *puVar1 = CONCAT11(*puVar4,*puVar4);
      iVar3 = iVar3 + -1;
      puVar5 = puVar4 + 1;
    } while (iVar3 != 0);
    puVar4 = puVar4 + 0xa1;
    iVar2 = iVar2 + -1;
  } while (iVar2 != 0);
  return;
}

