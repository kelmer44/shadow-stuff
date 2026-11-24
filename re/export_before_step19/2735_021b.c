
void __cdecl16far FUN_2735_021b(uint *param_1)

{
  uint *puVar1;
  uint uVar2;
  uint uVar3;
  uint uVar4;
  uint *puVar5;
  undefined2 uVar6;
  uint *puVar7;
  undefined2 uVar8;
  bool bVar9;
  uint *puVar10;
  uint uStack_4;
  
  uVar8 = (undefined2)((ulong)param_1 >> 0x10);
  puVar7 = (uint *)param_1;
  uVar2 = *param_1;
  *param_1 = *param_1 - 1;
  puVar7[1] = puVar7[1] - (uint)(uVar2 == 0);
  puVar10 = (uint *)FUN_1000_0395(0x2735);
  uVar6 = (undefined2)((ulong)puVar10 >> 0x10);
  puVar5 = *(uint **)(puVar7 + 2);
  uStack_4 = (uint)((ulong)puVar5 >> 0x10);
  bVar9 = (*puVar5 & 1) == 0;
  if (bVar9) {
    FUN_1000_03f0();
    if (!bVar9) {
      uVar3 = puVar7[1];
      uVar4 = *param_1;
      uVar2 = *puVar5;
      *puVar5 = *puVar5 + uVar4;
      puVar1 = (uint *)puVar5 + 1;
      *puVar1 = *puVar1 + uVar3 + (uint)CARRY2(uVar2,uVar4);
      ((uint *)puVar10)[3] = uStack_4;
      ((uint *)puVar10)[2] = (uint)(uint *)puVar5;
      param_1 = puVar5;
      goto LAB_2735_02bb;
    }
  }
  FUN_2735_001f(puVar7,uVar8);
LAB_2735_02bb:
  if ((*puVar10 & 1) == 0) {
    FUN_2735_00be((uint *)param_1,param_1._2_2_,puVar10);
  }
  return;
}

