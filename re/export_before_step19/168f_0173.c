
void __cdecl16far FUN_168f_0173(undefined4 param_1)

{
  char cVar1;
  int iVar2;
  int iVar3;
  
  cVar1 = *(char *)((int)param_1 + 0xb);
  if (cVar1 != -1) {
    iVar2 = cVar1 * 6;
    if ((*(int *)(iVar2 + 0x3288) != 0 || *(int *)(iVar2 + 0x328a) != 0) &&
       (*(char *)(iVar2 + 0x3286) == '\0')) {
      iVar3 = FUN_168f_0089((int)cVar1);
      if (iVar3 == 0) {
        FUN_168f_00c9((int)cVar1);
        FUN_238f_0067(*(undefined2 *)(iVar2 + 0x3288),*(undefined2 *)(iVar2 + 0x328a));
        *(undefined2 *)(iVar2 + 0x328a) = 0;
        *(undefined2 *)(iVar2 + 0x3288) = 0;
      }
    }
  }
  return;
}

