
void __cdecl16far FUN_1d54_0243(int *param_1)

{
  int iVar1;
  int *piVar2;
  undefined2 uVar3;
  
  iVar1 = FUN_168f_0762(0xb);
  *param_1 = iVar1 + DAT_27c4_5e62 + -5;
  iVar1 = FUN_168f_0762(6);
  uVar3 = (undefined2)((ulong)param_1 >> 0x10);
  piVar2 = (int *)param_1;
  piVar2[1] = iVar1 + DAT_27c4_5e64 + -3;
  iVar1 = FUN_168f_0762(3);
  piVar2[3] = iVar1 + -1;
  iVar1 = FUN_168f_0762(7);
  piVar2[2] = -(iVar1 + 1);
  return;
}

