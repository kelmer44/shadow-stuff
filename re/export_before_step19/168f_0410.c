
int __cdecl16far FUN_168f_0410(undefined2 param_1,undefined2 param_2,undefined2 param_3)

{
  int iVar1;
  int in_DX;
  
  iVar1 = FUN_1ecd_000a(param_1,param_2,param_3);
  if (iVar1 == 0 && in_DX == 0) {
    FUN_168f_01f2(iVar1,in_DX);
    iVar1 = FUN_1ecd_000a(param_1,param_2,param_3);
    if (iVar1 == 0 && in_DX == 0) {
      FUN_1dbc_065e(iVar1,in_DX);
      iVar1 = FUN_1ecd_000a(param_1,param_2,param_3);
      if (iVar1 == 0 && in_DX == 0) {
        FUN_168f_0332(1,iVar1,in_DX);
      }
    }
  }
  return iVar1;
}

