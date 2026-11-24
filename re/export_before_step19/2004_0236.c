
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_0236(int param_1,int param_2)

{
  ulong uVar1;
  int iVar2;
  undefined2 uVar3;
  char cVar4;
  char cVar5;
  int iVar6;
  undefined1 *puVar7;
  undefined1 *puVar8;
  undefined2 *puVar9;
  undefined2 *puVar10;
  undefined2 uVar11;
  undefined2 unaff_SS;
  
  uVar11 = (undefined2)((ulong)_DAT_27c4_59f4 >> 0x10);
  puVar9 = (undefined2 *)_DAT_27c4_59f4;
  uVar1 = (ulong)_DAT_27c4_59f0 >> 0x10;
  iVar2 = param_1 + -0x28;
  if (param_1 < 0x28) {
    iVar2 = 0;
  }
  if (0xef < iVar2) {
    iVar2 = 0xef;
  }
  iVar6 = param_2 + -0x2c;
  if (param_2 < 0x2c) {
    iVar6 = 0;
  }
  if (0x95 < iVar6) {
    iVar6 = 0x95;
  }
  puVar7 = (undefined1 *)((int)_DAT_27c4_59f0 + *(int *)(iVar6 * 2) + iVar2);
  cVar5 = '2';
  do {
    cVar4 = 'P';
    puVar10 = puVar9;
    do {
      puVar8 = puVar7;
      uVar3 = CONCAT11(*puVar8,*puVar8);
      *puVar10 = uVar3;
      puVar10[1] = uVar3;
      puVar10[0xa0] = uVar3;
      puVar10[0xa1] = uVar3;
      puVar10[0x140] = uVar3;
      puVar10[0x141] = uVar3;
      puVar10[0x1e0] = uVar3;
      puVar9 = puVar10 + 0x1e2;
      puVar10[0x1e1] = uVar3;
      puVar10 = puVar10 + 2;
      cVar4 = cVar4 + -1;
      puVar7 = puVar8 + 1;
    } while (cVar4 != '\0');
    puVar7 = puVar8 + 0xf1;
    cVar5 = cVar5 + -1;
  } while (cVar5 != '\0');
  return;
}

