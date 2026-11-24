
void __cdecl16far FUN_1cc6_0170(int *param_1,int *param_2,int param_3,int param_4)

{
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  uStack_6 = *param_1;
  uStack_4 = *param_2;
  if (uStack_6 < param_3) {
    uStack_6 = param_3 + 1;
  }
  if (0x13f < uStack_6 + param_3) {
    uStack_6 = 0x13e - param_3;
  }
  if (uStack_4 - param_4 <= (int)(uint)*(byte *)((uStack_6 - param_3) + 0x339e)) {
    uStack_4 = (uint)*(byte *)((uStack_6 - param_3) + 0x339e) + param_4 + 2;
  }
  if (uStack_4 - param_4 <= (int)(uint)*(byte *)(uStack_6 + param_3 + 0x339e)) {
    uStack_4 = (uint)*(byte *)(uStack_6 + param_3 + 0x339e) + param_4 + 2;
  }
  if (199 < uStack_4) {
    uStack_4 = 199;
  }
  *param_1 = uStack_6;
  *param_2 = uStack_4;
  return;
}

