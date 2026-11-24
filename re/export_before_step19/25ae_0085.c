
int * __cdecl16far FUN_25ae_0085(uint *param_1,uint param_2,int param_3)

{
  uint *puVar1;
  uint uVar2;
  int *piVar3;
  undefined2 uVar4;
  undefined2 uVar5;
  int iVar6;
  bool bVar7;
  int *piVar8;
  undefined4 uVar9;
  
  iVar6 = (int)((ulong)param_1 >> 0x10);
  uVar2 = *param_1;
  *param_1 = *param_1 - param_2;
  puVar1 = (uint *)param_1 + 1;
  *puVar1 = (*puVar1 - param_3) - (uint)(uVar2 < param_2);
  piVar8 = (int *)FUN_1000_0395(0x25ae);
  uVar4 = (undefined2)((ulong)piVar8 >> 0x10);
  piVar3 = (int *)piVar8;
  param_3 = param_3 + (uint)(0xfffe < param_2);
  bVar7 = param_3 == 0;
  piVar3[1] = param_3;
  *piVar8 = param_2 + 1;
  piVar3[3] = iVar6;
  piVar3[2] = (int)(uint *)param_1;
  FUN_1000_03f0();
  if (!bVar7) {
    uVar9 = FUN_1000_0395(0x1000);
    uVar5 = (undefined2)((ulong)uVar9 >> 0x10);
    *(undefined2 *)((int)uVar9 + 6) = uVar4;
    *(int *)((int)uVar9 + 4) = (int)piVar3;
    piVar8 = (int *)CONCAT22(DAT_27c4_5af6,DAT_27c4_5af4);
  }
  DAT_27c4_5af6 = (undefined2)((ulong)piVar8 >> 0x10);
  DAT_27c4_5af4 = (int *)piVar8;
  return piVar3 + 4;
}

