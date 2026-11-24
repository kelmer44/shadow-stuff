
void __cdecl16far FUN_210c_06e3(int param_1,int param_2,uint *param_3)

{
  uint *puVar1;
  uint *puVar2;
  int *piVar3;
  char extraout_AH;
  int iVar4;
  uint uVar5;
  uint *puVar6;
  int *piVar7;
  undefined2 unaff_SS;
  undefined2 uVar8;
  
  piVar7 = (int *)((char *)s_Not_Enough_EMS_Memory_27c4_03e2 + 6);
  param_1 = param_1 + *(int *)(param_2 * 2);
  iVar4 = 200;
  do {
    piVar3 = piVar7;
    piVar7 = piVar7 + 1;
    *piVar3 = param_1;
    param_1 = param_1 + 0x140;
    iVar4 = iVar4 + -1;
  } while (iVar4 != 0);
  uVar8 = (undefined2)((ulong)param_3 >> 0x10);
  puVar6 = (uint *)param_3;
  uVar5 = 0;
  do {
    puVar2 = puVar6;
    puVar1 = puVar6 + 1;
    if ((*puVar2 & 0x80) != 0) {
      puVar1 = (uint *)((int)puVar6 + 3);
    }
    puVar6 = (uint *)((int)puVar1 + 1);
    bRam00020739 = (byte)*puVar2 & 0x3c;
    do {
      puVar2 = puVar6;
      puVar6 = (uint *)((int)puVar6 + 1);
      uVar5 = CONCAT11((char)(uVar5 >> 8),(char)*puVar2) & 0xffc0 | 0x12;
      (*(code *)*(undefined2 *)(uVar5 + 0x578))();
    } while (extraout_AH != '\x01');
  } while ((char)*puVar6 != '\0');
  return;
}

