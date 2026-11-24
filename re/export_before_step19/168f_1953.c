
void __cdecl16far FUN_168f_1953(int param_1,int *param_2,uint *param_3)

{
  if ((int)*param_3 < 1) {
    if ((0x7fff < *param_3) && (*param_3 = *param_3 - (int)DAT_27c4_2e2a, -1 < (int)*param_3)) {
      *param_3 = 0xffff;
    }
  }
  else {
    *param_3 = *param_3 + (int)DAT_27c4_2e2a;
    if ((int)*param_3 < 1) {
      *param_3 = 1;
    }
  }
  if (DAT_27c4_2df8 == DAT_27c4_2dfa) {
    if (param_1 == 1) {
      *param_2 = *param_2 + DAT_27c4_2e24;
    }
    if (param_1 == 2) {
      *param_3 = *param_3 + DAT_27c4_2e26;
    }
    if (param_1 == 3) {
      *param_2 = *param_2 - DAT_27c4_2e24;
    }
    if (param_1 == 4) {
      *param_3 = *param_3 - DAT_27c4_2e26;
    }
  }
  return;
}

