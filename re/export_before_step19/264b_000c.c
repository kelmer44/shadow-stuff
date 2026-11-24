
int __cdecl16far FUN_264b_000c(int param_1,char *param_2,int param_3)

{
  uint *puVar1;
  char cVar2;
  char *pcVar3;
  int iVar4;
  char *pcVar5;
  char *pcVar6;
  char *pcVar7;
  undefined2 uVar8;
  char local_3;
  
  if ((param_3 + 1U < 2) || ((*(uint *)(param_1 * 2 + 0x5c8e) & 0x200) != 0)) {
    iVar4 = 0;
  }
  else {
    do {
      iVar4 = FUN_2658_0001(param_1,(char *)param_2,param_2._2_2_,param_3);
      if (iVar4 + 1U < 2) {
        return iVar4;
      }
      pcVar6 = (char *)param_2;
      pcVar3 = (char *)param_2;
      if ((*(uint *)(param_1 * 2 + 0x5c8e) & 0x8000) != 0) {
        return iVar4;
      }
      do {
        while( true ) {
          pcVar7 = pcVar3;
          cVar2 = *pcVar6;
          pcVar5 = (char *)param_2;
          if (cVar2 == '\x1a') {
            FUN_2675_0003(param_1,-iVar4,-(uint)(iVar4 != 0),2);
            puVar1 = (uint *)(param_1 * 2 + 0x5c8e);
            *puVar1 = *puVar1 | 0x200;
            goto LAB_264b_00c5;
          }
          if (cVar2 == '\r') break;
          *pcVar7 = cVar2;
          iVar4 = iVar4 + -1;
          pcVar6 = pcVar6 + 1;
          pcVar3 = pcVar7 + 1;
          if (iVar4 == 0) goto LAB_264b_009b;
        }
        iVar4 = iVar4 + -1;
        pcVar6 = pcVar6 + 1;
        pcVar3 = pcVar7;
      } while (iVar4 != 0);
      uVar8 = param_2._2_2_;
      FUN_2658_0001(param_1,&local_3);
      *pcVar7 = local_3;
LAB_264b_009b:
      pcVar7 = pcVar7 + 1;
    } while (pcVar7 == pcVar5);
LAB_264b_00c5:
    iVar4 = (int)pcVar7 - (int)pcVar5;
  }
  return iVar4;
}

