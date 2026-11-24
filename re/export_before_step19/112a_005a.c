
void __cdecl16far FUN_112a_005a(void)

{
  int *piVar1;
  int iVar2;
  uint uVar3;
  
  if (*(int *)(DAT_27c4_4278 * 2 + 0x3b2a) == 0) {
    FUN_168f_0a97(2,0x24,0x5db8,0x27c4);
  }
  iVar2 = FUN_2529_018e(0x5db8,0x27c4);
  uVar3 = 0x140U - iVar2 >> 1;
  FUN_112a_31be(uVar3,0xb4,0x5db9,0x27c4,7,0,uVar3);
  piVar1 = (int *)(DAT_27c4_4278 * 2 + 0x3b2a);
  *piVar1 = *piVar1 + 1;
  return;
}

