
void __cdecl16far FUN_168f_16ed(int param_1,int *param_2,uint *param_3,int *param_4,uint *param_5)

{
  undefined4 uStack_6;
  
  param_1 = param_1 * 8;
  uStack_6 = (char *)CONCAT22(0x27c4,(char *)(param_1 + 0x3090));
  *param_2 = *(int *)(param_1 + 0x3094);
  *param_4 = *(int *)(param_1 + 0x3096);
  *param_3 = (uint)*(byte *)(*param_2 + 0x339e);
  if (*param_2 == *param_4) {
    *param_5 = 199;
  }
  else if (*uStack_6 == '\x03') {
    *param_5 = 199;
    *param_3 = 199;
  }
  else {
    *param_5 = (uint)*(byte *)(*param_4 + 0x339e);
  }
  if ((int)*param_5 < (int)*param_3) {
    FUN_168f_001d((uint *)param_3,param_3._2_2_,(uint *)param_5,param_5._2_2_);
  }
  return;
}

