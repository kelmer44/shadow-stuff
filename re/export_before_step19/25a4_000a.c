
undefined2 __stdcall16far FUN_25a4_000a(uint param_1)

{
  if ((int)param_1 < 0) {
    if (-param_1 < 0x23 || param_1 == 0xffdd) {
      DAT_27c4_007f = -param_1;
      DAT_27c4_5a84 = 0xffff;
      return 0xffff;
    }
  }
  else if (param_1 < 0x59) goto LAB_25a4_001d;
  param_1 = 0x57;
LAB_25a4_001d:
  DAT_27c4_5a84 = param_1;
  DAT_27c4_007f = (int)*(char *)(param_1 + 0x5a86);
  return 0xffff;
}

