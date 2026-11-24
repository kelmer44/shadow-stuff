
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16near FUN_256f_000f(void)

{
  int iVar1;
  int iVar2;
  int in_DX;
  undefined2 unaff_SS;
  bool bVar3;
  
  _DAT_1fc3_03db = 0;
  iVar1 = *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 5) + 1;
  iVar2 = iVar1 - in_DX;
  if (iVar2 == 0 || iVar1 < in_DX) {
    return;
  }
  iVar1 = 8;
  if (iVar2 < 8) {
    iVar1 = iVar2;
  }
  iVar2 = in_DX - *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3);
  if (in_DX < *(int *)((char *)s__d_de_Kb_hallado_27c4_018f + 3)) {
    bVar3 = SBORROW2(iVar1,-iVar2);
    iVar1 = iVar1 + iVar2;
    if (iVar1 == 0 || bVar3 != iVar1 < 0) {
      _DAT_1fc3_03db = 0;
      return;
    }
    _DAT_1fc3_03db = iVar2 * -2;
  }
  _DAT_1fc3_03dd = iVar1;
  return;
}

