
void __cdecl16far FUN_168f_01f2(void)

{
  int iVar1;
  char *pcVar2;
  undefined2 uVar3;
  undefined4 uStack_8;
  int iStack_4;
  
  uStack_8 = (char *)0x27c43286;
  for (iStack_4 = 0; iStack_4 < 0x14; iStack_4 = iStack_4 + 1) {
    uVar3 = (undefined2)((ulong)uStack_8 >> 0x10);
    pcVar2 = (char *)uStack_8;
    if ((*(int *)(pcVar2 + 2) != 0 || *(int *)(pcVar2 + 4) != 0) && (*uStack_8 == '\0')) {
      iVar1 = FUN_168f_0089(iStack_4);
      if (iVar1 == 0) {
        FUN_168f_00c9(iStack_4);
        FUN_238f_0067(*(undefined2 *)(pcVar2 + 2),*(undefined2 *)(pcVar2 + 4));
        (pcVar2 + 4)[0] = '\0';
        (pcVar2 + 4)[1] = '\0';
        (pcVar2 + 2)[0] = '\0';
        (pcVar2 + 2)[1] = '\0';
      }
    }
    uStack_8 = (char *)CONCAT22(uVar3,pcVar2 + 6);
  }
  return;
}

