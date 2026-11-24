
void __cdecl16far FUN_1d54_050d(int param_1,int param_2,int param_3,int param_4)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int iStack_4;
  
  if ((param_1 < param_3) && (param_2 < param_4)) {
    FUN_250a_00c2(1);
    for (iStack_4 = 0; iStack_4 < (param_3 - param_1 >> 1) + (param_4 - param_2);
        iStack_4 = iStack_4 + 1) {
      iVar1 = FUN_168f_0762(param_3 - param_1);
      iVar1 = iVar1 + param_1;
      iVar2 = FUN_168f_0762(param_4 - param_2,iVar1);
      iVar2 = iVar2 + param_2;
      FUN_250a_000d(iVar1,iVar2,iVar1,iVar2);
      iVar3 = FUN_168f_0762(2);
      if (iVar3 != 0) {
        FUN_250a_000d(iVar1,iVar2 + -1);
        FUN_250a_000d(iVar1,iVar2 + 1);
        FUN_250a_000d(iVar1 + -1,iVar2);
        FUN_250a_000d(iVar1 + 1,iVar2);
      }
    }
  }
  return;
}

