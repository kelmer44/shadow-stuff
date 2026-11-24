
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2735_0136(void)

{
  uint *puVar1;
  uint *puVar2;
  undefined2 uVar3;
  bool bVar4;
  undefined1 uVar5;
  undefined2 uStack_4;
  
  bVar4 = &stack0x0000 == (char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 2;
  FUN_1000_03f0();
  if (bVar4) {
    FUN_25df_0098(DAT_27c4_5af0,DAT_27c4_5af2);
    _DAT_27c4_5af4 = (uint *)0x0;
    DAT_27c4_5af2 = 0;
    DAT_27c4_5af0 = 0;
  }
  else {
    uVar3 = (undefined2)((ulong)_DAT_27c4_5af4 >> 0x10);
    puVar1 = (uint *)*(undefined4 *)((int)_DAT_27c4_5af4 + 4);
    puVar2 = (uint *)puVar1;
    uStack_4 = (undefined2)((ulong)puVar1 >> 0x10);
    uVar5 = (*puVar1 & 1) == 0;
    if ((bool)uVar5) {
      FUN_25ae_001d(puVar2,uStack_4);
      FUN_1000_03f0();
      if ((bool)uVar5) {
        _DAT_27c4_5af4 = (uint *)0x0;
        DAT_27c4_5af2 = 0;
        DAT_27c4_5af0 = 0;
      }
      else {
        _DAT_27c4_5af4 = *(uint **)(puVar2 + 2);
      }
      FUN_25df_0098(puVar2,uStack_4);
    }
    else {
      FUN_25df_0098((int)_DAT_27c4_5af4,uVar3);
      _DAT_27c4_5af4 = puVar1;
    }
  }
  return;
}

