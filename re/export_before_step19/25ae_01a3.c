
int * __cdecl16far FUN_25ae_01a3(uint param_1,int param_2)

{
  int *piVar1;
  int in_DX;
  undefined4 uStack_6;
  
  piVar1 = (int *)FUN_25df_00df(param_1,param_2);
  uStack_6 = (int *)CONCAT22(in_DX,piVar1);
  if ((in_DX == -1) && (piVar1 == (int *)0xffff)) {
    piVar1 = (int *)0x0;
  }
  else {
    DAT_27c4_5af0 = piVar1;
    DAT_27c4_5af2 = in_DX;
    DAT_27c4_5af4 = piVar1;
    DAT_27c4_5af6 = in_DX;
    piVar1[1] = param_2 + (uint)(0xfffe < param_1);
    *uStack_6 = param_1 + 1;
    piVar1 = piVar1 + 4;
  }
  return piVar1;
}

