
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined1 __cdecl16far FUN_236a_0202(void)

{
  undefined1 uVar1;
  
  uRam00000020 = (int)_DAT_1fc3_03e0;
  uRam00000022 = (int)((ulong)_DAT_1fc3_03e0 >> 0x10);
  out(0x43,0x36);
  out(0x40,(char)_DAT_1fc3_03e4);
  uVar1 = (undefined1)((uint)_DAT_1fc3_03e4 >> 8);
  out(0x40,uVar1);
  return uVar1;
}

