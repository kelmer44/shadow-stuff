
void __cdecl16far
FUN_168f_18eb(undefined4 param_1,int param_2,int param_3,undefined2 *param_4,undefined2 *param_5)

{
  int iVar1;
  undefined2 uVar2;
  
  uVar2 = (undefined2)((ulong)param_1 >> 0x10);
  iVar1 = (int)param_1;
  if ((*(int *)(iVar1 + 8) == 1) || (*(int *)(iVar1 + 8) == 3)) {
    if (param_2 < *(int *)(iVar1 + 0x24)) {
      *param_4 = 1;
    }
    if (*(int *)(iVar1 + 0x24) < param_2) {
      *param_4 = 0xffff;
    }
  }
  else {
    if (param_3 < *(int *)(iVar1 + 0x26)) {
      *param_5 = 1;
    }
    if (*(int *)(iVar1 + 0x26) < param_3) {
      *param_5 = 0xffff;
    }
  }
  return;
}

