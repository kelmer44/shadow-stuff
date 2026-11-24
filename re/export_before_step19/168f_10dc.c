
undefined2 __cdecl16far FUN_168f_10dc(int param_1,int param_2,int param_3,int param_4)

{
  int iVar1;
  int iVar2;
  undefined2 uStack_4;
  
  iVar1 = FUN_168f_0f53(param_3 - param_1);
  iVar1 = iVar1 >> 1;
  iVar2 = FUN_168f_0f53(param_4 - param_2);
  if (iVar2 < iVar1) {
    if (param_3 - param_1 < 1) {
      uStack_4 = 4;
    }
    else {
      uStack_4 = 2;
    }
  }
  else if (param_4 - param_2 < 1) {
    uStack_4 = 1;
  }
  else {
    uStack_4 = 3;
  }
  return uStack_4;
}

