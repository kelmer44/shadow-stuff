
char * __cdecl16far FUN_23ce_0056(ulong param_1)

{
  char *pcVar1;
  int iVar2;
  char cVar3;
  char extraout_DL;
  char *pcVar4;
  uint uVar5;
  bool bVar6;
  
  pcVar4 = (char *)s_place_de_atoi_27c4_59d6;
  uVar5 = (uint)(param_1 >> 0x10);
  iVar2 = (int)param_1;
  if ((param_1 & 0x80000000) != 0) {
    s_place_de_atoi_27c4_59d6[0] = '-';
    pcVar4 = (char *)s_place_de_atoi_27c4_59d6 + 1;
    bVar6 = iVar2 != 0;
    iVar2 = -iVar2;
    uVar5 = -(uint)bVar6 - uVar5;
  }
  if (uVar5 < 10) {
    cVar3 = (char)(CONCAT22(uVar5,iVar2) % 10);
    FUN_23ce_00d7();
    FUN_23ce_00d7();
    FUN_23ce_00d7();
    FUN_23ce_00d7();
    if (extraout_DL != '\0') {
      pcVar1 = pcVar4;
      pcVar4 = pcVar4 + 1;
      *pcVar1 = extraout_DL + '0';
    }
    *pcVar4 = cVar3 + '0';
    pcVar4[1] = '\0';
    return (char *)s_place_de_atoi_27c4_59d6;
  }
  return (char *)s__Overflow__27c4_59e4;
}

