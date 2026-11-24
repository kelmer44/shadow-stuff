
int __cdecl16far FUN_238f_000a(undefined4 param_1)

{
  code *pcVar1;
  int iVar2;
  bool bVar3;
  
  if (((int)param_1 == -1) && ((int)((ulong)param_1 >> 0x10) == -1)) {
    iVar2 = -1;
    pcVar1 = (code *)swi(0x21);
    (*pcVar1)();
    return iVar2 << 4;
  }
  bVar3 = false;
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  if (!bVar3) {
    return 0;
  }
  return 0;
}

