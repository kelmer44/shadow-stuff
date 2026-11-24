
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far
FUN_207c_06ad(undefined2 param_1,int param_2,int param_3,int *param_4,uint param_5)

{
  uint *puVar1;
  uint uVar2;
  uint uVar3;
  int *piVar4;
  ulong uVar5;
  uint uVar6;
  uint uVar7;
  int *piVar8;
  uint *puVar9;
  uint *puVar10;
  undefined2 uVar11;
  undefined2 uVar12;
  
  uVar11 = 0x207c;
  uVar12 = (undefined2)((ulong)param_4 >> 0x10);
  piVar8 = (int *)((int)(int *)param_4 + *param_4);
  puVar9 = (uint *)((int)piVar8 + *piVar8);
  puVar10 = puVar9 + 1;
  uVar7 = *puVar9 >> 8;
  uVar5 = (ulong)uVar7;
  do {
    piVar8 = (int *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0x27);
    puVar9 = puVar10 + 1;
    uVar2 = *puVar10;
    puVar1 = puVar10 + 2;
    puVar10 = puVar10 + 3;
    _DAT_1fc3_03de = *puVar1;
    if ((int)(param_5 * uVar5 >> 8) <= (int)uVar7) {
      _DAT_1fc3_03de = *puVar9;
    }
    _DAT_1fc3_03e0 = _DAT_1fc3_03de & 0xff;
    _DAT_1fc3_03de = _DAT_1fc3_03de >> 8;
    uVar6 = uVar2 >> 8;
    do {
      uVar3 = puVar10[1];
      puVar9 = puVar10 + 3;
      piVar4 = piVar8 + 1;
      *piVar8 = (int)((ulong)((long)(int)(puVar10[2] - *puVar10) * (long)(int)param_5) >> 8) +
                *puVar10 + param_2;
      puVar10 = puVar10 + 4;
      piVar8 = piVar8 + 2;
      *piVar4 = (int)((ulong)((long)(int)(*puVar9 - uVar3) * (long)(int)param_5) >> 8) + uVar3 +
                param_3;
      uVar6 = uVar6 - 1;
    } while (uVar6 != 0);
    uVar11 = 0x2000;
    (*(code *)*(undefined2 *)((uVar2 & 0xff) * 2 + 0x15))();
    uVar7 = uVar7 - 1;
  } while (uVar7 != 0);
  return;
}

