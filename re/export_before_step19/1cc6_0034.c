
void __cdecl16far FUN_1cc6_0034(int *param_1,int *param_2,int param_3,int param_4)

{
  int iVar1;
  int local_a;
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  if (*param_1 < param_3) {
    *param_1 = param_3 + 1;
  }
  if (0x13f < *param_1 + param_3) {
    *param_1 = 0x13e - param_3;
  }
  local_a = *param_1 - param_3;
  iStack_8 = *param_2 - param_4;
  iStack_6 = *param_1 + param_3;
  iStack_4 = *param_2;
  iVar1 = FUN_1cc6_05eb(&local_a);
  if ((((iVar1 == 0) && (iVar1 = FUN_1cc6_05eb(&local_a), iVar1 == 0)) &&
      (iVar1 = FUN_1cc6_05eb(&local_a), iVar1 == 0)) &&
     (iVar1 = FUN_1cc6_05eb(&local_a), iVar1 == 0)) {
    if (*param_2 - param_4 <= (int)(uint)*(byte *)((*param_1 - param_3) + 0x339e)) {
      *param_2 = (uint)*(byte *)((*param_1 - param_3) + 0x339e) + param_4 + 2;
    }
    if (*param_2 - param_4 <= (int)(uint)*(byte *)(*param_1 + param_3 + 0x339e)) {
      *param_2 = (uint)*(byte *)(*param_1 + param_3 + 0x339e) + param_4 + 2;
    }
    if (199 < *param_2) {
      *param_2 = 199;
    }
  }
  return;
}

