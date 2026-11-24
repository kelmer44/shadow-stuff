
void __cdecl16far FUN_1c9c_004b(int *param_1,int param_2,int param_3)

{
  int *piVar1;
  undefined2 uVar2;
  int iStack_a;
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  iStack_a = (DAT_27c4_2e54 - (uint)DAT_27c4_2e69) + -8;
  iStack_8 = (DAT_27c4_2e56 - (uint)DAT_27c4_2e6a) + -8;
  iStack_6 = (uint)DAT_27c4_2e69 + DAT_27c4_2e54 + 8;
  iStack_4 = DAT_27c4_2e56 + 8;
  if (DAT_27c4_2e5c == 1) {
    iStack_8 = iStack_8 - param_3;
    iStack_4 = DAT_27c4_2e56 + -0xc;
    iStack_a = iStack_a - param_2;
    iStack_6 = iStack_6 + param_2;
  }
  if (DAT_27c4_2e5c == 2) {
    iStack_6 = iStack_6 + param_3;
    iStack_a = iStack_a + 0x19;
    iStack_8 = iStack_8 + -0x20;
  }
  if (DAT_27c4_2e5c == 3) {
    iStack_4 = iStack_4 + param_3;
    iStack_8 = iStack_8 + 0x14;
  }
  if (DAT_27c4_2e5c == 4) {
    iStack_a = iStack_a - param_3;
    iStack_6 = iStack_6 + -0x19;
    iStack_8 = iStack_8 + -0x20;
  }
  if (iStack_a < 0) {
    iStack_a = 0;
  }
  if (0x13f < iStack_6) {
    iStack_6 = 0x13f;
  }
  if (iStack_8 < 0) {
    iStack_8 = 0;
  }
  if (199 < iStack_4) {
    iStack_4 = 199;
  }
  uVar2 = (undefined2)((ulong)param_1 >> 0x10);
  piVar1 = (int *)param_1;
  *param_1 = iStack_a;
  piVar1[1] = iStack_8;
  piVar1[2] = iStack_6;
  piVar1[3] = iStack_4;
  return;
}

