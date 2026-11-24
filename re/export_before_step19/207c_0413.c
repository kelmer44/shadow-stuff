
void __cdecl16far FUN_207c_0413(void)

{
  byte bVar1;
  byte in_DH;
  
  bVar1 = DAT_1fc3_03e2 ^ in_DH;
  if ((bVar1 & 0x10) != 0) {
    uRam000204e8 = uRam000204e8 ^ 0x801;
    uRam000204e0 = uRam000204e0 ^ 0x801;
  }
  if ((bVar1 & 0x80) != 0) {
    uRam000204e2 = uRam000204e2 ^ 0x4867;
  }
  if ((bVar1 & 0x20) != 0) {
    uRam000204ea = uRam000204ea ^ 0x4867;
  }
  DAT_1fc3_03e2 = in_DH;
  return;
}

