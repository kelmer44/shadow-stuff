
void __cdecl16far FUN_18dd_0b81(void)

{
  int iVar1;
  byte bVar2;
  
  FUN_18dd_027f();
  DAT_27c4_2e1e = FUN_18dd_0242();
  bVar2 = FUN_18dd_022a();
  iVar1 = DAT_27c4_3d46;
  DAT_27c4_2e20 = (uint)bVar2;
  bVar2 = FUN_18dd_022a();
  DAT_27c4_3d46 = (uint)bVar2;
  if ((iVar1 != 0) && (bVar2 == 0)) {
    DAT_27c4_3d38 = 1;
  }
  return;
}

