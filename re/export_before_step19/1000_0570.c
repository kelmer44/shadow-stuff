
/* WARNING: Unable to track spacebase fully for stack */

void __cdecl16far FUN_1000_0570(char *param_1,undefined4 param_2,uint param_3,int param_4)

{
  char *pcVar1;
  undefined2 uVar2;
  code *pcVar3;
  undefined2 *puVar4;
  char cVar5;
  undefined2 uVar6;
  int iVar7;
  undefined2 *puVar8;
  undefined2 unaff_SI;
  char *pcVar9;
  char *pcVar10;
  undefined2 unaff_SS;
  bool bVar11;
  undefined1 local_30 [16];
  undefined1 local_20 [16];
  int local_10;
  undefined2 uStack_e;
  undefined2 uStack_c;
  undefined1 *puStack_a;
  undefined1 *puStack_6;
  
  local_10 = (param_3 >> 4) + param_4;
  uStack_c = (undefined2)((ulong)param_2 >> 0x10);
  uStack_e = (undefined2)param_2;
  puStack_a = local_30;
  pcVar3 = (code *)swi(0x21);
  (*pcVar3)();
  puStack_6 = local_20;
  pcVar3 = (code *)swi(0x21);
  (*pcVar3)();
  uVar2 = *(undefined2 *)&DAT_27c4_007b;
  pcVar9 = (char *)param_1;
  pcVar10 = (char *)((int)(undefined2 *)&DAT_27c4_007f + 1);
  iVar7 = 0x7f;
  do {
    pcVar1 = pcVar9;
    pcVar9 = pcVar9 + 1;
    cVar5 = *pcVar1;
    bVar11 = false;
    if (cVar5 == '\0') goto LAB_1000_05cd;
    pcVar1 = pcVar10;
    pcVar10 = pcVar10 + 1;
    *pcVar1 = cVar5;
    iVar7 = iVar7 + -1;
  } while (iVar7 != 0);
  cVar5 = '\0';
LAB_1000_05cd:
  *pcVar10 = cVar5;
  DAT_1000_056c = (undefined2 *)&stack0xffc8;
  pcVar3 = (code *)swi(0x21);
  DAT_1000_056e = unaff_SS;
  uVar6 = (*pcVar3)();
  uVar2 = DAT_1000_056e;
  puVar4 = DAT_1000_056c;
  puVar8 = DAT_1000_056c + 1;
  *(undefined2 *)((char *)s_Divide_error_Abnormal_program_te_27c4_002f + 1) = *DAT_1000_056c;
  *(undefined2 *)((char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0x2a) = *puVar8;
  if (bVar11) {
    puVar4[3] = uVar6;
    puVar4[2] = 0x1000;
    puVar4[1] = 0x613;
    FUN_25a4_000a();
  }
  else {
    pcVar3 = (code *)swi(0x21);
    (*pcVar3)();
  }
  return;
}

