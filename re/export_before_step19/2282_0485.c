
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2282_0485(undefined4 param_1)

{
  if ((int)((ulong)param_1 >> 0x10) == 0) {
    if (DAT_1fc3_03ea != -1) {
      _DAT_1fc3_03de = 0;
      _DAT_1fc3_03d2 = DAT_27c4_5a14;
      _DAT_1fc3_03e0 = 0;
      _DAT_1fc3_03d4 = DAT_27c4_5a16;
      _DAT_1fc3_03e4 = 0;
      DAT_1fc3_03ea = -1;
    }
    return;
  }
  if ((DAT_1fc3_03ea != '\0') && (DAT_1fc3_03ea = '\0', DAT_27c4_59f6 == _DAT_1fc3_03e4)) {
    FUN_2282_0650();
  }
  return;
}

