
int __cdecl16far FUN_27bd_000e(char *param_1,char *param_2,int param_3)

{
  char *pcVar1;
  char *pcVar2;
  int iVar3;
  char *pcVar4;
  char *pcVar5;
  undefined2 uVar6;
  undefined2 uVar7;
  
  uVar6 = (undefined2)((ulong)param_2 >> 0x10);
  pcVar5 = (char *)param_2;
  iVar3 = param_3;
  pcVar4 = pcVar5;
  if (param_3 != 0) {
    do {
      if (iVar3 == 0) break;
      iVar3 = iVar3 + -1;
      pcVar1 = pcVar4;
      pcVar4 = pcVar4 + 1;
    } while (*pcVar1 != '\0');
    param_3 = param_3 - iVar3;
    uVar7 = (undefined2)((ulong)param_1 >> 0x10);
    pcVar4 = (char *)param_1;
    do {
      if (param_3 == 0) break;
      param_3 = param_3 + -1;
      pcVar2 = pcVar5;
      pcVar5 = pcVar5 + 1;
      pcVar1 = pcVar4;
      pcVar4 = pcVar4 + 1;
    } while (*pcVar1 == *pcVar2);
    param_3 = (uint)(byte)pcVar4[-1] - (uint)(byte)pcVar5[-1];
  }
  return param_3;
}

