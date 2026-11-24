
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_207c_050b(uint param_1,int param_2,int param_3,int *param_4,int param_5)

{
  byte *pbVar1;
  uint *puVar2;
  int *piVar3;
  uint uVar4;
  uint uVar5;
  uint uVar6;
  uint *puVar7;
  int *piVar8;
  undefined2 uVar9;
  undefined2 uVar10;
  
  uVar10 = (undefined2)((ulong)param_4 >> 0x10);
  puVar7 = (uint *)((int)(int *)param_4 +
                   *(int *)((int)(int *)param_4 + (param_1 & 0xfff) * 4 + *param_4) + *param_4);
  uVar4 = *puVar7;
  puVar7 = puVar7 + 1;
  uVar6 = uVar4 >> 8;
  uVar9 = 0x2000;
  if ((byte)((byte)(param_1 >> 8) & 0xa0 | (byte)uVar4) != DAT_1fc3_03e3) {
    uVar9 = 0x207c;
    FUN_207c_044b();
  }
  do {
    piVar8 = (int *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0x27);
    pbVar1 = (byte *)((int)puVar7 + 1);
    _DAT_1fc3_03e0 = (uint)(byte)puVar7[1];
    _DAT_1fc3_03de = (uint)*(byte *)((int)puVar7 + 3);
    uVar4 = *puVar7;
    puVar7 = puVar7 + 2;
    uVar5 = (uint)*pbVar1;
    do {
      puVar2 = puVar7 + 1;
      piVar3 = piVar8 + 1;
      *piVar8 = (int)((ulong)((long)(int)*puVar7 * (long)param_5) >> 8) + param_2;
      puVar7 = puVar7 + 2;
      piVar8 = piVar8 + 2;
      *piVar3 = (int)((ulong)((long)(int)*puVar2 * (long)param_5) >> 8) + param_3;
      uVar5 = uVar5 - 1;
    } while (uVar5 != 0);
    uVar9 = 0x2000;
    (*(code *)*(undefined2 *)((uint)(byte)uVar4 * 2 + 0x15))();
    uVar6 = uVar6 - 1;
  } while (uVar6 != 0);
  return;
}

