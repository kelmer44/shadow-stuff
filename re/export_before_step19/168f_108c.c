
void __cdecl16far FUN_168f_108c(undefined4 param_1,int param_2)

{
  int iVar1;
  undefined2 uVar2;
  
  uVar2 = (undefined2)((ulong)param_1 >> 0x10);
  iVar1 = (int)param_1;
  if (((*(int *)(iVar1 + 8) != param_2) && (param_2 != 0)) && (*(int *)(iVar1 + 6) != 2)) {
    *(int *)(iVar1 + 8) = param_2;
    *(undefined2 *)(iVar1 + 6) = 1;
  }
  return;
}

