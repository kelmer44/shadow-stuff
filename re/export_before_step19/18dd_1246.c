
void __cdecl16far FUN_18dd_1246(void)

{
  byte bVar1;
  uint uVar2;
  
  FUN_18dd_027f();
  while( true ) {
    bVar1 = FUN_18dd_022a();
    uVar2 = (uint)bVar1;
    if (uVar2 == 0xff) break;
    FUN_18dd_00be(uVar2);
    ((undefined1 *)&DAT_27c4_3119)[uVar2 * 0x16] =
         ((undefined1 *)&DAT_27c4_3119)[uVar2 * 0x16] & 0xdf;
  }
  return;
}

