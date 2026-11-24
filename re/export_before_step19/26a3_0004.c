
undefined2 __cdecl16far FUN_26a3_0004(int *param_1)

{
  int iVar1;
  int iVar2;
  int *piVar3;
  int iVar4;
  int iVar5;
  
  iVar5 = (int)((ulong)param_1 >> 0x10);
  piVar3 = (int *)param_1;
  if ((int *)piVar3[9] != piVar3) {
    return 0xffff;
  }
  if (*param_1 < 0) {
    iVar4 = piVar3[3] + *param_1 + 1;
    *param_1 = *param_1 - iVar4;
    iVar2 = piVar3[5];
    iVar1 = piVar3[4];
    piVar3[7] = iVar2;
    piVar3[6] = iVar1;
    iVar2 = FUN_265a_0001((int)(char)piVar3[2],iVar1,iVar2,iVar4);
    if ((iVar2 != iVar4) && ((piVar3[1] & 0x200U) == 0)) {
      piVar3[1] = piVar3[1] | 0x10;
      return 0xffff;
    }
    return 0;
  }
  if ((piVar3[1] & 8U) == 0) {
    if (piVar3[7] != iVar5) {
      return 0;
    }
    if (piVar3[6] != (int)piVar3 + 5) {
      return 0;
    }
  }
  *param_1 = 0;
  if ((piVar3[7] == iVar5) && (piVar3[6] == (int)piVar3 + 5)) {
    iVar2 = piVar3[4];
    piVar3[7] = piVar3[5];
    piVar3[6] = iVar2;
  }
  return 0;
}

