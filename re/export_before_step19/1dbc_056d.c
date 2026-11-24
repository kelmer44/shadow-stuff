
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1dbc_056d(void)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int *piVar4;
  int iVar5;
  undefined2 uVar6;
  undefined4 uStack_e;
  uint uStack_6;
  
  uStack_e = (int *)0x27c43110;
  for (uStack_6 = 0; uStack_6 < DAT_27c4_2e02; uStack_6 = uStack_6 + 1) {
    iVar5 = (int)((ulong)_DAT_27c4_4216 >> 0x10);
    iVar3 = (int)_DAT_27c4_4216 + *(int *)((int)_DAT_27c4_4216 + uStack_6 * 2);
    uVar6 = (undefined2)((ulong)uStack_e >> 0x10);
    piVar4 = (int *)uStack_e;
    iVar1 = piVar4[2];
    iVar2 = *uStack_e;
    piVar4[3] = iVar5;
    piVar4[2] = iVar3 + (iVar1 - iVar2);
    piVar4[1] = iVar5;
    *uStack_e = iVar3;
    uStack_e = (int *)CONCAT22(uVar6,piVar4 + 0xb);
  }
  return;
}

