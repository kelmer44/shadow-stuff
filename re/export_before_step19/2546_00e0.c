
void __cdecl16far FUN_2546_00e0(void)

{
  byte bVar1;
  
  bVar1 = in(0x3da);
  while ((bVar1 & 8) != 0) {
    bVar1 = in(0x3da);
  }
  do {
    bVar1 = in(0x3da);
  } while ((bVar1 & 8) == 0);
  return;
}

