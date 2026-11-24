
uint __cdecl16far FUN_1cc6_05eb(int *param_1,int param_2)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  undefined2 uVar5;
  char *pcStack_18;
  uint uStack_14;
  int local_c;
  int local_a;
  int local_8;
  int local_6;
  int iStack_4;
  
  iStack_4 = 0;
  pcStack_18 = (char *)0x27c43090;
  uVar5 = (undefined2)((ulong)param_1 >> 0x10);
  iVar1 = *param_1;
  iVar2 = ((int *)param_1)[1];
  iVar3 = ((int *)param_1)[2];
  uStack_14 = 0;
  do {
    if (DAT_27c4_2dfc <= (int)uStack_14) {
      return 0;
    }
    if (*pcStack_18 == param_2) {
      FUN_168f_16ed(uStack_14,&local_c);
      if ((param_2 == 1) || (param_2 == 3)) {
        iVar4 = iVar3;
        if (local_c <= iVar1) goto joined_r0x0001d2c5;
      }
      else {
        if ((((param_2 == 2) && (local_a <= iVar2)) && (iVar2 <= local_6)) && (local_c <= iVar3)) {
          iStack_4 = 1;
        }
        if (((param_2 == 4) && (local_a <= iVar2)) && (iVar4 = iVar1, iVar2 <= local_6)) {
joined_r0x0001d2c5:
          if (iVar4 <= local_8) {
            iStack_4 = 1;
          }
        }
      }
      if (iStack_4 != 0) {
        return uStack_14 | 0x400;
      }
    }
    pcStack_18 = (char *)CONCAT22(pcStack_18._2_2_,(char *)pcStack_18 + 8);
    uStack_14 = uStack_14 + 1;
  } while( true );
}

