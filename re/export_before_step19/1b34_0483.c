
void __cdecl16far FUN_1b34_0483(char *param_1)

{
  char *pcVar1;
  int iVar2;
  int iVar3;
  undefined2 uStack_4;
  
  iVar3 = 0;
  uStack_4 = 0;
  DAT_27c4_6088 = (undefined2)((ulong)param_1 >> 0x10);
  DAT_27c4_6086 = (char *)param_1;
  DAT_27c4_5ef0 = 0;
  DAT_27c4_5eee = 0;
  DAT_27c4_3d52 = 0;
  DAT_27c4_60c4 = 0;
  do {
    if (*param_1 == '*') goto LAB_1b34_0525;
    iVar3 = FUN_2529_018e((char *)param_1,param_1._2_2_,iVar3);
    iVar2 = iVar3 % 4;
    DAT_27c4_60c4 = DAT_27c4_60c4 + iVar3 / 4;
    if (DAT_27c4_60c4 < 100) {
      DAT_27c4_60c4 = 100;
    }
    if (DAT_27c4_5eee < iVar3) {
      DAT_27c4_5eee = iVar3;
    }
    pcVar1 = (char *)FUN_1b34_03ab((char *)param_1,param_1._2_2_);
    param_1 = (char *)CONCAT22(iVar2,pcVar1);
    if (iVar3 != 0) {
      DAT_27c4_5ef0 = DAT_27c4_5ef0 + 1;
    }
    uStack_4 = uStack_4 + 1;
  } while ((uStack_4 != 3) || (*param_1 == '*'));
  DAT_27c4_3d52 = 1;
LAB_1b34_0525:
  DAT_27c4_5e56 = (int)((ulong)param_1 >> 0x10);
  DAT_27c4_5e54 = (char *)param_1;
  DAT_27c4_5eee = DAT_27c4_5eee >> 1;
  DAT_27c4_5ef0 = DAT_27c4_5ef0 * DAT_27c4_45fe;
  if (DAT_27c4_2e18 == 0) {
    DAT_27c4_60c4 = DAT_27c4_60c4 >> 1;
  }
  if (DAT_27c4_2e18 == 2) {
    DAT_27c4_60c4 = DAT_27c4_60c4 + (DAT_27c4_60c4 >> 1);
  }
  DAT_27c4_60e8 = DAT_27c4_60c4;
  return;
}

