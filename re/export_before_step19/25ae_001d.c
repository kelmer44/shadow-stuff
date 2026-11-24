
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_25ae_001d(undefined4 param_1)

{
  int iVar1;
  undefined2 uVar2;
  int iVar3;
  int iVar4;
  undefined2 uVar5;
  bool bVar6;
  
  bVar6 = &stack0x0000 == (char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 2;
  uVar5 = (undefined2)((ulong)param_1 >> 0x10);
  iVar3 = (int)param_1;
  _DAT_27c4_5afa = *(undefined2 *)(iVar3 + 0xe);
  DAT_27c4_5af8 = *(int *)(iVar3 + 0xc);
  FUN_1000_03f0();
  uVar2 = _DAT_27c4_5afa;
  iVar1 = DAT_27c4_5af8;
  if (bVar6) {
    DAT_27c4_5af8 = 0;
    _DAT_27c4_5afa = 0;
  }
  else {
    iVar4 = (int)*(undefined4 *)(iVar3 + 8);
    uVar5 = (undefined2)((ulong)*(undefined4 *)(iVar3 + 8) >> 0x10);
    *(undefined2 *)(DAT_27c4_5af8 + 10) = uVar5;
    *(int *)(iVar1 + 8) = iVar4;
    iVar1 = DAT_27c4_5af8;
    *(undefined2 *)(iVar4 + 0xe) = _DAT_27c4_5afa;
    *(int *)(iVar4 + 0xc) = iVar1;
  }
  return;
}

