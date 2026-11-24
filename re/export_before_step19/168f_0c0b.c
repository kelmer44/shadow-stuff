
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_168f_0c0b(int param_1)

{
  int iVar1;
  undefined2 uVar2;
  undefined1 uStack_6;
  undefined1 uStack_4;
  
  uStack_6 = (char)(param_1 / 10) + '0';
  uStack_4 = (char)(param_1 % 10) + '0';
  uVar2 = (undefined2)((ulong)_DAT_27c4_422e >> 0x10);
  iVar1 = (int)_DAT_27c4_422e;
  *(char *)(iVar1 + 1) = uStack_6;
  *(char *)(iVar1 + 2) = uStack_4;
  uVar2 = (undefined2)((ulong)DAT_27c4_4232 >> 0x10);
  iVar1 = (int)DAT_27c4_4232;
  *(char *)(iVar1 + 1) = uStack_6;
  *(char *)(iVar1 + 2) = uStack_4;
  uVar2 = (undefined2)((ulong)_DAT_27c4_4236 >> 0x10);
  iVar1 = (int)_DAT_27c4_4236;
  *(char *)(iVar1 + 1) = uStack_6;
  *(char *)(iVar1 + 2) = uStack_4;
  return;
}

