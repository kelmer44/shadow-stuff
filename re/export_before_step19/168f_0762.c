
int __cdecl16far FUN_168f_0762(int param_1)

{
  int iVar1;
  
  if (param_1 < 2) {
    iVar1 = 0;
  }
  else {
    iVar1 = FUN_27b5_0011();
    iVar1 = iVar1 % param_1;
  }
  return iVar1;
}

