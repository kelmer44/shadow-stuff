
void __cdecl16far FUN_2735_00be(uint *param_1,uint *param_2)

{
  uint *puVar1;
  uint uVar2;
  uint uVar3;
  uint uVar4;
  undefined2 uVar5;
  uint *puVar6;
  undefined2 uVar7;
  undefined2 uVar8;
  bool bVar9;
  undefined4 uVar10;
  
  uVar7 = (undefined2)((ulong)param_2 >> 0x10);
  uVar3 = ((uint *)param_2)[1];
  uVar4 = *param_2;
  uVar8 = (undefined2)((ulong)param_1 >> 0x10);
  puVar6 = (uint *)param_1;
  uVar2 = *param_1;
  *param_1 = *param_1 + uVar4;
  puVar1 = puVar6 + 1;
  *puVar1 = *puVar1 + uVar3 + (uint)CARRY2(uVar2,uVar4);
  bVar9 = *puVar1 == 0;
  FUN_1000_03f0();
  if (!bVar9) {
    uVar10 = FUN_1000_0395(0x1000);
    uVar5 = (undefined2)((ulong)uVar10 >> 0x10);
    *(undefined2 *)((int)uVar10 + 6) = uVar8;
    *(undefined2 *)((int)uVar10 + 4) = puVar6;
    puVar6 = DAT_27c4_5af4;
    uVar8 = DAT_27c4_5af6;
  }
  DAT_27c4_5af6 = uVar8;
  DAT_27c4_5af4 = puVar6;
  FUN_25ae_001d((uint *)param_2,uVar7);
  return;
}

