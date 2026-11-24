
void __cdecl16far FUN_207c_044b(void)

{
  byte bVar1;
  byte in_DH;
  
  bVar1 = DAT_1fc3_03e3 ^ in_DH;
  if ((bVar1 & 0x10) != 0) {
    uRam00020565 = uRam00020565 ^ 0x801;
    uRam00020574 = uRam00020574 ^ 0x801;
  }
  if ((bVar1 & 0x80) != 0) {
    uRam00020567 = uRam00020567 ^ 0x4867;
  }
  if ((bVar1 & 0x20) != 0) {
    uRam00020576 = uRam00020576 ^ 0x4867;
  }
  DAT_1fc3_03e3 = in_DH;
  return;
}

