
void __cdecl16far FUN_168f_113b(int *param_1)

{
  uint uVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  int *piVar6;
  undefined2 uVar7;
  int iStack_4;
  
  uVar7 = (undefined2)((ulong)param_1 >> 0x10);
  piVar6 = (int *)param_1;
  uVar1 = piVar6[0x11] & 3;
  iVar2 = piVar6[0x12] - *param_1;
  iVar3 = piVar6[0x13] - piVar6[1];
  iStack_4 = piVar6[4];
  if (uVar1 == 1) {
LAB_168f_118e:
    if (0 < iVar2) {
      iStack_4 = 2;
    }
    if (iVar2 < 0) {
      iStack_4 = 4;
    }
  }
  else if (uVar1 == 0) {
    iVar4 = FUN_168f_0f53(iVar2);
    iVar5 = FUN_168f_0f53(iVar3);
    if (iVar5 < iVar4) goto LAB_168f_118e;
  }
  if (uVar1 != 2) {
    if (uVar1 != 0) goto LAB_168f_11de;
    iVar4 = FUN_168f_0f53(iVar3);
    iVar2 = FUN_168f_0f53(iVar2);
    if (iVar4 <= iVar2) goto LAB_168f_11de;
  }
  if (0 < iVar3) {
    iStack_4 = 3;
  }
  if (iVar3 < 0) {
    iStack_4 = 1;
  }
LAB_168f_11de:
  FUN_168f_108c(piVar6,uVar7,iStack_4);
  return;
}

