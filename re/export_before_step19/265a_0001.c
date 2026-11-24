
/* WARNING: Removing unreachable block (ram,0x0002668b) */
/* WARNING: Removing unreachable block (ram,0x000266ee) */

int __cdecl16far FUN_265a_0001(int param_1,char *param_2,int param_3)

{
  char *pcVar1;
  uint *puVar2;
  char *pcVar3;
  char cVar4;
  char *pcVar5;
  int iVar6;
  int iVar7;
  undefined2 unaff_SS;
  char *pcStack_90;
  undefined2 uVar8;
  int iStack_8c;
  char *pcStack_88;
  char local_84 [130];
  
  if (param_3 + 1U < 2) {
    param_3 = 0;
  }
  else if ((*(uint *)(param_1 * 2 + 0x5c8e) & 0x8000) == 0) {
    puVar2 = (uint *)(param_1 * 2 + 0x5c8e);
    *puVar2 = *puVar2 & 0xfdff;
    pcStack_88 = param_2;
    iStack_8c = param_3;
    _pcStack_90 = (char *)CONCAT22(unaff_SS,local_84);
    while (pcVar5 = pcStack_88, iStack_8c != 0) {
      iStack_8c = iStack_8c + -1;
      pcStack_88 = (char *)CONCAT22(pcStack_88._2_2_,(char *)pcStack_88 + 1);
      cVar4 = *pcVar5;
      if (cVar4 == '\n') {
        *_pcStack_90 = '\r';
        uVar8 = (undefined2)((ulong)_pcStack_90 >> 0x10);
        _pcStack_90 = (char *)CONCAT22(uVar8,pcStack_90 + 1);
      }
      *_pcStack_90 = cVar4;
      pcVar3 = pcStack_90 + 1;
      uVar8 = (undefined2)((ulong)_pcStack_90 >> 0x10);
      _pcStack_90 = (char *)CONCAT22(uVar8,pcVar3);
      pcVar1 = local_84;
      if ((pcVar3 >= pcVar1) && ((pcVar3 < pcVar1 || (0x7f < (uint)((int)pcVar3 - (int)pcVar1))))) {
        iVar6 = FUN_2670_0007(param_1,local_84);
        if (iVar6 != (int)pcVar3 - (int)local_84) {
          return ((param_3 - iStack_8c) + iVar6) - ((int)pcVar3 - (int)local_84);
        }
        _pcStack_90 = (char *)CONCAT22(unaff_SS,local_84);
      }
    }
    iVar6 = (int)pcStack_90 - (int)local_84;
    if ((iVar6 != 0) && (iVar7 = FUN_2670_0007(param_1,local_84), iVar7 != iVar6)) {
      param_3 = (param_3 + iVar7) - iVar6;
    }
  }
  else {
    param_3 = FUN_2670_0007(param_1,(char *)param_2,param_2._2_2_,param_3);
  }
  return param_3;
}

