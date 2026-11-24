
uint __cdecl16far FUN_238d_0004(void)

{
  int iVar1;
  bool bVar2;
  
  iVar1 = 0x10;
  do {
    bVar2 = (int)DAT_27c4_59b0 < 0;
    DAT_27c4_59b0 =
         DAT_27c4_59b0 << 1 | (uint)((int)((DAT_27c4_59b2 << 1 ^ DAT_27c4_59b2) << 1) < 0);
    DAT_27c4_59b2 = DAT_27c4_59b2 << 1 | (uint)bVar2;
    iVar1 = iVar1 + -1;
  } while (iVar1 != 0);
  return DAT_27c4_59b0;
}

