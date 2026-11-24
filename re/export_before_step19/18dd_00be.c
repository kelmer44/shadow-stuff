
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_18dd_00be(int param_1)

{
  int iVar1;
  undefined2 uVar2;
  
  uVar2 = (undefined2)((ulong)_DAT_27c4_4216 >> 0x10);
  iVar1 = (int)_DAT_27c4_4216 + *(int *)((int)_DAT_27c4_4216 + param_1 * 2);
  param_1 = param_1 * 0x16;
  *(undefined2 *)(param_1 + 0x3116) = uVar2;
  *(int *)(param_1 + 0x3114) = iVar1;
  *(undefined2 *)(param_1 + 0x3112) = uVar2;
  *(int *)(param_1 + 0x3110) = iVar1;
  *(undefined1 *)(param_1 + 0x3118) = 0;
  ((undefined1 *)&DAT_27c4_3119)[param_1] = 0x20;
  *(undefined2 *)(param_1 + 0x311a) = 0;
  *(undefined2 *)(param_1 + 0x311c) = 0;
  return;
}

