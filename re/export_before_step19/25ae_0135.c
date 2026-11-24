
int * __cdecl16far FUN_25ae_0135(uint param_1,int param_2)

{
  int *piVar1;
  int *piVar2;
  int in_DX;
  undefined4 uStack_6;
  
  piVar1 = (int *)FUN_25df_00df(param_1,param_2);
  uStack_6 = (int *)CONCAT22(in_DX,piVar1);
  if ((in_DX == -1) && (piVar1 == (int *)0xffff)) {
    piVar2 = (int *)0x0;
  }
  else {
    piVar1[3] = DAT_27c4_5af6;
    piVar1[2] = (int)DAT_27c4_5af4;
    piVar1[1] = param_2 + (uint)(0xfffe < param_1);
    *uStack_6 = param_1 + 1;
    piVar2 = piVar1 + 4;
    DAT_27c4_5af4 = piVar1;
    DAT_27c4_5af6 = in_DX;
  }
  return piVar2;
}

