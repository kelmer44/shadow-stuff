
char * __cdecl16far FUN_23ce_0008(uint param_1)

{
  char extraout_DL;
  char *pcVar1;
  
  pcVar1 = (char *)s_place_de_atoi_27c4_59d6;
  if ((param_1 & 0x8000) != 0) {
    s_place_de_atoi_27c4_59d6[0] = '-';
    pcVar1 = (char *)s_place_de_atoi_27c4_59d6 + 1;
  }
  FUN_23ce_00d7();
  FUN_23ce_00d7();
  FUN_23ce_00d7();
  FUN_23ce_00d7();
  *pcVar1 = extraout_DL + '0';
  pcVar1[1] = '\0';
  return (char *)s_place_de_atoi_27c4_59d6;
}

