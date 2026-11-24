
char * __cdecl16far FUN_1b34_03ab(char *param_1)

{
  char *pcVar1;
  char *pcVar2;
  
  do {
    pcVar2 = param_1;
    pcVar1 = (char *)param_1 + 1;
    param_1 = (char *)CONCAT22(param_1._2_2_,pcVar1);
  } while (*pcVar2 != '\0');
  return pcVar1;
}

