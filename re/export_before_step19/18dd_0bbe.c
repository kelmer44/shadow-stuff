
void __cdecl16far FUN_18dd_0bbe(void)

{
  byte bVar1;
  int iVar2;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  DAT_27c4_2e1e = ((undefined2 *)&DAT_27c4_2e54)[(uint)bVar1 * 0x1a];
  DAT_27c4_2e20 = ((undefined2 *)&DAT_27c4_2e56)[(uint)bVar1 * 0x1a];
  iVar2 = DAT_27c4_3d46;
  bVar1 = FUN_18dd_022a(DAT_27c4_3d46,(undefined2 *)&DAT_27c4_2e54 + (uint)bVar1 * 0x1a,0x27c4);
  DAT_27c4_3d46 = (uint)bVar1;
  if ((iVar2 != 0) && (bVar1 == 0)) {
    DAT_27c4_3d38 = 1;
  }
  return;
}

