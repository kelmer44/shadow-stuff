
int __cdecl16far FUN_2615_00e3(int *param_1)

{
  int iVar1;
  int iVar2;
  
  iVar1 = FUN_26a3_0004((int *)param_1,param_1._2_2_);
  if (iVar1 == 0) {
    iVar1 = FUN_2675_0003((int)(char)((int *)param_1)[2],0,0,1);
    if (0 < *param_1) {
      iVar2 = FUN_2615_0007((int *)param_1,param_1._2_2_);
      iVar1 = iVar1 - iVar2;
    }
  }
  else {
    iVar1 = -1;
  }
  return iVar1;
}

