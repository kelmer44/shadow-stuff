
void __cdecl16far FUN_1b34_0f1e(void)

{
  int iVar1;
  int iVar2;
  int iVar3;
  
  if (DAT_27c4_3d40 != 0) {
    iVar1 = DAT_27c4_2e56 + -0x23;
    if (DAT_27c4_5e90 == 1) {
      iVar1 = DAT_27c4_2e56 + -0x24;
    }
    iVar3 = DAT_27c4_2e54;
    if (DAT_27c4_5e90 == 2) {
      iVar3 = DAT_27c4_2e54 + 4;
    }
    if (DAT_27c4_5e90 == 3) {
      iVar1 = iVar1 + 1;
    }
    if (DAT_27c4_5e90 == 4) {
      iVar3 = iVar3 + -5;
    }
    iVar2 = FUN_168f_0762(3,7,iVar3,iVar1);
    iVar2 = FUN_168f_0762(3,iVar2 + DAT_27c4_6082 + -1);
    FUN_2004_04e8(iVar3,iVar1,iVar2 + DAT_27c4_5eec + -1);
  }
  return;
}

