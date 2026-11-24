
void __cdecl16far FUN_1062_012b(void)

{
  int local_12 [8];
  
  DAT_27c4_5da6 = 2;
  local_12[0] = 0;
  FUN_278e_000f(0x33,local_12);
  if (local_12[0] == 0) {
    DAT_27c4_5da8 = '\0';
  }
  else {
    DAT_27c4_5da8 = '\x01';
    local_12[0] = 0x20;
    FUN_278e_000f(0x33,local_12);
  }
  if (DAT_27c4_5da8 == '\x01') {
    DAT_27c4_5da6 = DAT_27c4_5da6 | 1;
    FUN_223e_0334();
    FUN_2282_04ed();
  }
  else {
    FUN_223e_0303();
  }
  return;
}

