
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined2 __cdecl16far FUN_2282_041b(int param_1,undefined2 *param_2)

{
  undefined2 *puVar1;
  char *pcVar2;
  undefined4 uVar3;
  undefined2 uVar4;
  int iVar5;
  undefined2 uVar6;
  undefined2 *puVar7;
  char *pcVar8;
  undefined2 uVar9;
  
  uVar9 = 0x2000;
  uVar4 = _DAT_1fc3_03e6;
  if ((char)param_1 != -1) {
    if (param_1 == 0) {
      puVar7 = (undefined2 *)param_2;
      pcVar8 = (char *)s_Memoria_convenzionale_insufficie_27c4_0218 + 3;
      for (iVar5 = 0x100; iVar5 != 0; iVar5 = iVar5 + -1) {
        pcVar2 = pcVar8;
        pcVar8 = pcVar8 + 2;
        puVar1 = puVar7;
        puVar7 = puVar7 + 1;
        *(undefined2 *)pcVar2 = *puVar1;
      }
      uVar6 = 0x21b;
      _DAT_1fc3_03e8 = uVar9;
    }
    else {
      uVar3 = *(undefined4 *)((param_1 + -1) * 4 + 0x5978);
      uVar6 = (undefined2)uVar3;
      uVar9 = _DAT_1fc3_03e6;
      _DAT_1fc3_03e8 = (int)((ulong)uVar3 >> 0x10);
    }
    uVar4 = uVar9;
    _DAT_1fc3_03e6 = uVar6;
    if (DAT_1fc3_03ea == -1) {
      _DAT_1fc3_03de = 0xffff;
      _DAT_1fc3_03e0 = 0xffff;
    }
  }
  return uVar4;
}

