
void __cdecl16far FUN_1b34_15f4(void)

{
  int iVar1;
  int iVar2;
  char *pcVar3;
  undefined2 uVar4;
  int iStack_10;
  undefined4 uStack_6;
  
  uStack_6 = (char *)0x27c43090;
  for (iStack_10 = 0; iStack_10 < DAT_27c4_2dfc; iStack_10 = iStack_10 + 1) {
    uVar4 = (undefined2)((ulong)uStack_6 >> 0x10);
    pcVar3 = (char *)uStack_6;
    iVar1 = *(int *)(pcVar3 + 4);
    iVar2 = *(int *)(pcVar3 + 6);
    if (*uStack_6 == '\x03') {
      FUN_2524_000e(iVar1,0xc6,iVar2,199,0x78);
      FUN_24d5_000a(iVar1 + 1,199,iVar2 + -1,199,0x7f);
    }
    uStack_6 = (char *)CONCAT22(uVar4,pcVar3 + 8);
  }
  return;
}

