
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far
FUN_207c_059f(uint param_1,undefined2 param_2,undefined2 param_3,int *param_4,byte param_5)

{
  byte *pbVar1;
  uint *puVar2;
  int *piVar3;
  uint uVar4;
  long lVar5;
  uint uVar6;
  uint uVar7;
  uint *puVar8;
  int *piVar9;
  undefined2 uVar10;
  undefined2 uVar11;
  
  uRam00020661 = param_2;
  uRam00020688 = param_3;
  uRam0002064c = *(undefined2 *)((uint)param_5 * 2 + 0x4b34);
  uRam0002063b = *(undefined2 *)((uint)(byte)(param_5 + 0x40) * 2 + 0x4b34);
  uVar11 = (undefined2)((ulong)param_4 >> 0x10);
  puVar8 = (uint *)((int)(int *)param_4 +
                   *(int *)((int)(int *)param_4 + (param_1 & 0xfff) * 4 + *param_4) + *param_4);
  uVar4 = *puVar8;
  puVar8 = puVar8 + 1;
  uVar7 = uVar4 >> 8;
  uVar10 = 0x2000;
  uRam00020669 = uRam0002063b;
  uRam00020676 = uRam0002064c;
  if ((byte)((byte)(param_1 >> 8) & 0xa0 | (byte)uVar4) != DAT_1fc3_03e3) {
    uVar10 = 0x207c;
    FUN_207c_044b();
  }
  do {
    piVar9 = (int *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0x27);
    pbVar1 = (byte *)((int)puVar8 + 1);
    _DAT_1fc3_03e0 = (uint)(byte)puVar8[1];
    _DAT_1fc3_03de = (uint)*(byte *)((int)puVar8 + 3);
    uVar4 = *puVar8;
    puVar8 = puVar8 + 2;
    uVar6 = (uint)*pbVar1;
    do {
      puVar2 = puVar8 + 1;
      _DAT_1fc3_03da = *puVar8;
      puVar8 = puVar8 + 2;
      _DAT_1fc3_03dc = *puVar2;
      lVar5 = (long)(int)_DAT_1fc3_03da * 0x1234 + (long)(int)_DAT_1fc3_03dc * -0x1234;
      piVar3 = piVar9 + 1;
      *piVar9 = (((int)((ulong)lVar5 >> 0x10) << 1 | (uint)((int)lVar5 < 0)) << 1 |
                (uint)((int)((uint)(byte)((char)((ulong)lVar5 >> 8) << 1) << 8) < 0)) + 0x1234;
      lVar5 = (long)(int)_DAT_1fc3_03da * 0x1234 + (long)(int)_DAT_1fc3_03dc * 0x1234;
      piVar9 = piVar9 + 2;
      *piVar3 = (((int)((ulong)lVar5 >> 0x10) << 1 | (uint)((int)lVar5 < 0)) << 1 |
                (uint)((int)((uint)(byte)((char)((ulong)lVar5 >> 8) << 1) << 8) < 0)) + 0x1234;
      uVar6 = uVar6 - 1;
    } while (uVar6 != 0);
    uVar10 = 0x2000;
    (*(code *)*(undefined2 *)((uint)(byte)uVar4 * 2 + 0x15))();
    uVar7 = uVar7 - 1;
  } while (uVar7 != 0);
  return;
}

