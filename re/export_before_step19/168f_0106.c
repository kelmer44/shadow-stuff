
void __cdecl16far FUN_168f_0106(void)

{
  char *pcVar1;
  undefined2 uVar2;
  undefined4 uStack_8;
  int iStack_4;
  
  uStack_8 = (char *)0x27c43286;
  for (iStack_4 = 0; iStack_4 < 0x14; iStack_4 = iStack_4 + 1) {
    uVar2 = (undefined2)((ulong)uStack_8 >> 0x10);
    pcVar1 = (char *)uStack_8;
    if (((*(int *)(pcVar1 + 2) != 0 || *(int *)(pcVar1 + 4) != 0) && (*uStack_8 == '\0')) &&
       (DAT_27c4_2e5f != iStack_4)) {
      FUN_168f_00c9(iStack_4);
      FUN_238f_0067(*(undefined2 *)(pcVar1 + 2),*(undefined2 *)(pcVar1 + 4));
      (pcVar1 + 4)[0] = '\0';
      (pcVar1 + 4)[1] = '\0';
      (pcVar1 + 2)[0] = '\0';
      (pcVar1 + 2)[1] = '\0';
    }
    uStack_8 = (char *)CONCAT22(uVar2,pcVar1 + 6);
  }
  return;
}

