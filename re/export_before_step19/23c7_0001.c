
void __cdecl16far FUN_23c7_0001(char *param_1,char *param_2,char *param_3)

{
  char cVar1;
  char *pcVar2;
  char *pcVar3;
  char *pcStack_a;
  char *pcStack_6;
  
  pcStack_a = param_2;
  pcStack_6 = param_1;
  do {
    pcVar3 = pcStack_6;
    pcVar2 = pcStack_a;
    pcStack_a = (char *)CONCAT22(pcStack_a._2_2_,(char *)pcStack_a + 1);
    cVar1 = *pcVar2;
    pcStack_6 = (char *)CONCAT22(pcStack_6._2_2_,(char *)pcStack_6 + 1);
    *pcVar3 = cVar1;
  } while (cVar1 != '\0');
  pcStack_6 = param_1;
  do {
    pcVar2 = pcStack_6;
    if (*pcStack_6 == '\0') {
      pcStack_a = param_3;
      do {
        pcVar3 = pcStack_6;
        pcVar2 = pcStack_a;
        pcStack_a = (char *)CONCAT22(pcStack_a._2_2_,(char *)pcStack_a + 1);
        cVar1 = *pcVar2;
        pcStack_6 = (char *)CONCAT22(pcStack_6._2_2_,(char *)pcStack_6 + 1);
        *pcVar3 = cVar1;
      } while (cVar1 != '\0');
      return;
    }
    pcStack_6 = (char *)CONCAT22(pcStack_6._2_2_,(char *)pcStack_6 + 1);
  } while (*pcVar2 != '.');
  return;
}

