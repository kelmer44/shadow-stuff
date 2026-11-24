
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_234f_0061(int param_1,undefined2 param_2,undefined2 param_3)

{
  uint uVar1;
  code *pcVar2;
  int iVar3;
  uint uVar4;
  int iVar5;
  undefined2 uVar6;
  
  if (DAT_1fc3_03d0 != '\0') {
    uRam000200a4 = param_3;
    uVar6 = (undefined2)((ulong)_DAT_1fc3_03d1 >> 0x10);
    iVar3 = (int)_DAT_1fc3_03d1 + *(int *)((int)_DAT_1fc3_03d1 + 0xe);
    uVar4 = 1;
    iVar5 = 0xb;
    uVar1 = *(uint *)(*(int *)(param_1 * 2 + iVar3) + iVar3);
    do {
      if ((uVar1 & uVar4) != 0) {
        pcVar2 = (code *)swi(0xf0);
        (*pcVar2)();
      }
      uVar4 = uVar4 << 1;
      iVar5 = iVar5 + -1;
    } while (iVar5 != 0);
  }
  return;
}

