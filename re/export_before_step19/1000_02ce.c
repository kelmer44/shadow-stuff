
void __cdecl16far FUN_1000_02ce(void)

{
  char *pcVar1;
  int iVar2;
  int *piVar3;
  int iVar4;
  int in_DX;
  int *piVar5;
  char *pcVar6;
  
  iVar2 = DAT_27c4_0077;
  pcVar6 = (char *)0x0;
  DAT_27c4_0071 = (int *)FUN_25ae_0008(DAT_27c4_0079);
  DAT_27c4_0073 = in_DX;
  if (DAT_27c4_0071 == (int *)0x0 && in_DX == 0) {
    FUN_1000_01af();
    return;
  }
  iVar4 = -1;
  piVar3 = DAT_27c4_0071;
  do {
    piVar5 = piVar3;
    *piVar5 = (int)pcVar6;
    piVar5[1] = iVar2;
    do {
      if (iVar4 == 0) break;
      iVar4 = iVar4 + -1;
      pcVar1 = pcVar6;
      pcVar6 = pcVar6 + 1;
    } while (*pcVar1 != '\0');
    piVar3 = piVar5 + 2;
    if (*pcVar6 == '\0') {
      piVar5[2] = 0;
      piVar5[3] = 0;
      return;
    }
  } while( true );
}

