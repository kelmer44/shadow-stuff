
int __cdecl16far FUN_1b34_03c2(char *param_1,int param_2,int param_3,undefined2 param_4,int param_5)

{
  int iVar1;
  char *pcVar2;
  undefined2 in_DX;
  int iStack_c;
  int iStack_a;
  int iStack_6;
  int iStack_4;
  
  iStack_4 = 0;
  iStack_a = param_2;
  iStack_6 = param_3;
  if (param_3 < 3) {
    iStack_6 = 3;
  }
  do {
    if (*param_1 == '*') {
      return iStack_6;
    }
    if (param_5 == 0) {
      iVar1 = FUN_2529_018e((char *)param_1,param_1._2_2_);
      iStack_c = iVar1 >> 1;
      iStack_a = param_2 - iStack_c;
      if (iStack_a < 3) {
        iStack_a = 3;
      }
      if (0x13c < param_2 + iStack_c) {
        iStack_a = iStack_a - (param_2 + iStack_c + -0x13c);
      }
    }
    if (iStack_c != 0) {
      FUN_1b34_0382((char *)param_1,param_1._2_2_,iStack_a,iStack_6,param_4);
      iStack_6 = iStack_6 + DAT_27c4_45fe;
    }
    pcVar2 = (char *)FUN_1b34_03ab((char *)param_1,param_1._2_2_);
    param_1 = (char *)CONCAT22(in_DX,pcVar2);
    iStack_4 = iStack_4 + 1;
  } while (iStack_4 != 3);
  return iStack_6;
}

