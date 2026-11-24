
bool __cdecl16far FUN_25a8_0039(undefined2 param_1,undefined2 param_2)

{
  int iVar1;
  bool bVar2;
  
  bVar2 = DAT_27c4_5aee != 0x20;
  if (bVar2) {
    iVar1 = DAT_27c4_5aee * 4;
    *(undefined2 *)(iVar1 + 0x6308) = param_2;
    *(undefined2 *)(iVar1 + 0x6306) = param_1;
    DAT_27c4_5aee = DAT_27c4_5aee + 1;
  }
  return !bVar2;
}

