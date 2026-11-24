
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

char * __cdecl16far FUN_2784_0000(char *param_1)

{
  char *pcVar1;
  uint uVar2;
  int iVar3;
  int iVar4;
  char *pcVar5;
  char *pcVar6;
  char *pcVar7;
  int iVar8;
  int iVar9;
  int iVar10;
  bool bVar11;
  undefined4 *puStack_6;
  
  iVar8 = (int)((ulong)param_1 >> 0x10);
  pcVar6 = (char *)param_1;
  if (iVar8 != 0 || pcVar6 != (char *)0x0) {
    uVar2 = 0xffff;
    pcVar7 = pcVar6;
    do {
      if (uVar2 == 0) break;
      uVar2 = uVar2 - 1;
      pcVar1 = pcVar7;
      pcVar7 = pcVar7 + 1;
    } while (*pcVar1 != '\0');
    iVar3 = ~uVar2 - 1;
    if (iVar3 != 0) {
      iVar9 = (int)((ulong)_DAT_27c4_0071 >> 0x10);
      puStack_6 = (undefined4 *)_DAT_27c4_0071;
      if (iVar9 != 0 || puStack_6 != (undefined4 *)0x0) {
        while( true ) {
          pcVar1 = (char *)*puStack_6;
          iVar10 = (int)((ulong)pcVar1 >> 0x10);
          pcVar7 = (char *)pcVar1;
          if ((iVar10 == 0 && pcVar7 == (char *)0x0) || (*pcVar1 == '\0')) break;
          if ((*param_1 == *pcVar1) &&
             (bVar11 = pcVar7[iVar3] == '=', iVar4 = iVar3, pcVar5 = pcVar6, bVar11)) {
            do {
              if (iVar4 == 0) break;
              pcVar1 = pcVar7;
              pcVar7 = pcVar7 + 1;
              bVar11 = *pcVar5 == *pcVar1;
              iVar4 = iVar4 + -1;
              pcVar5 = pcVar5 + 1;
            } while (bVar11);
            if (bVar11) {
              return pcVar7 + 1;
            }
          }
          puStack_6 = puStack_6 + 1;
        }
      }
    }
  }
  return (char *)0x0;
}

