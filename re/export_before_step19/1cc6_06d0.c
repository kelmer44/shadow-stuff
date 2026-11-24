
int __cdecl16far FUN_1cc6_06d0(undefined2 param_1,int param_2,int param_3,int param_4,int param_5)

{
  int iVar1;
  int iVar2;
  int local_a;
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  local_a = param_2 - param_4;
  iStack_8 = param_3 - param_5;
  iStack_6 = param_2 + param_4;
  iStack_4 = param_3;
  iVar1 = FUN_1cc6_033e(&local_a);
  if (iVar1 == 0) {
    iVar1 = FUN_1cc6_04b7(&local_a);
    if ((iVar1 == 0) && (iVar1 = FUN_1cc6_03f4(param_1,&local_a), iVar1 == 0)) {
      iVar1 = 0;
    }
  }
  else {
    iVar2 = FUN_1cc6_05eb(&local_a);
    if (iVar2 != 0) {
      iVar1 = iVar2;
    }
  }
  return iVar1;
}

