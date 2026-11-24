
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16near FUN_2282_0650(void)

{
  char *pcVar1;
  char *pcVar2;
  ulong uVar3;
  int iVar4;
  int iVar5;
  int iVar6;
  char *pcVar7;
  char *pcVar8;
  
  if ((_DAT_1fc3_03d6 != 0) && (0 < _DAT_1fc3_03d8)) {
    pcVar7 = (char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0x17;
    uVar3 = (ulong)_DAT_1fc3_03da >> 0x10;
    pcVar8 = (char *)_DAT_1fc3_03da;
    iVar4 = 0x140 - _DAT_1fc3_03d8;
    iVar5 = _DAT_1fc3_03d8;
    iVar6 = _DAT_1fc3_03d6;
    do {
      for (; iVar5 != 0; iVar5 = iVar5 + -1) {
        pcVar2 = pcVar8;
        pcVar8 = pcVar8 + 1;
        pcVar1 = pcVar7;
        pcVar7 = pcVar7 + 1;
        *pcVar2 = *pcVar1;
      }
      pcVar8 = pcVar8 + iVar4;
      iVar6 = iVar6 + -1;
      iVar5 = _DAT_1fc3_03d8;
    } while (iVar6 != 0);
  }
  return;
}

