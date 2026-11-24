
void __cdecl16far FUN_2004_01d8(char *param_1,char *param_2)

{
  char *pcVar1;
  int iVar2;
  char *pcVar3;
  char *pcVar4;
  
  pcVar4 = (char *)param_2;
  pcVar3 = (char *)param_1;
  iVar2 = -0x600;
  do {
    pcVar1 = pcVar3;
    pcVar3 = pcVar3 + 1;
    if (*pcVar1 != '\0') {
      *pcVar4 = *pcVar1;
    }
    pcVar4 = pcVar4 + 1;
    iVar2 = iVar2 + -1;
  } while (iVar2 != 0);
  return;
}

