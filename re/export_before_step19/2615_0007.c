
int FUN_2615_0007(int *param_1)

{
  char *pcVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  undefined2 uVar5;
  char *pcStack_6;
  
  iVar4 = *param_1;
  uVar5 = (undefined2)((ulong)param_1 >> 0x10);
  if ((((int *)param_1)[1] & 0x40U) == 0) {
    pcStack_6 = *(char **)((int *)param_1 + 6);
    iVar2 = iVar4;
    while (pcVar1 = pcStack_6, iVar3 = iVar2 + -1, iVar2 != 0) {
      pcStack_6 = (char *)CONCAT22(pcStack_6._2_2_,(char *)pcStack_6 + 1);
      iVar2 = iVar3;
      if (*pcVar1 == '\n') {
        iVar4 = iVar4 + 1;
      }
    }
  }
  return iVar4;
}

