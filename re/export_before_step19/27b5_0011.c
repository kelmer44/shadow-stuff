
uint __cdecl16far FUN_27b5_0011(void)

{
  uint uVar1;
  
  uVar1 = FUN_1000_0411();
  DAT_27c4_5d6c = DAT_27c4_5d6c + (0xfffe < uVar1);
  DAT_27c4_5d6a = uVar1 + 1;
  return DAT_27c4_5d6c & 0x7fff;
}

