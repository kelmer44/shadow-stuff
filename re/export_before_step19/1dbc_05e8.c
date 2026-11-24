
void __cdecl16far FUN_1dbc_05e8(void)

{
  undefined2 uVar1;
  undefined2 in_DX;
  char *pcVar2;
  undefined2 uVar3;
  undefined4 uStack_8;
  int iStack_4;
  
  uStack_8 = (char *)0x27c43286;
  for (iStack_4 = 0; iStack_4 < 0x14; iStack_4 = iStack_4 + 1) {
    uVar3 = (undefined2)((ulong)uStack_8 >> 0x10);
    pcVar2 = (char *)uStack_8;
    if ((*uStack_8 == '\0') && (*(int *)(pcVar2 + 2) != 0 || *(int *)(pcVar2 + 4) != 0)) {
      uVar1 = FUN_168f_0410(DAT_27c4_422e,DAT_27c4_4230,(int)pcVar2[1]);
      *(undefined2 *)(pcVar2 + 4) = in_DX;
      *(undefined2 *)(pcVar2 + 2) = uVar1;
    }
    else {
      uVar1 = FUN_168f_03c6((int)*uStack_8);
      *(undefined2 *)(pcVar2 + 4) = in_DX;
      *(undefined2 *)(pcVar2 + 2) = uVar1;
    }
    uStack_8 = (char *)CONCAT22(uVar3,pcVar2 + 6);
  }
  return;
}

