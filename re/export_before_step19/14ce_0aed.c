
void __cdecl16far FUN_14ce_0aed(void)

{
  int iVar1;
  int iVar2;
  undefined2 uVar3;
  int iVar4;
  undefined2 unaff_SS;
  int iStack_10;
  int iStack_e;
  int iStack_c;
  char local_4 [2];
  
  FUN_1000_0550(0x2b32,0x27c4,local_4,unaff_SS);
  FUN_207c_0483(0,0,0,DAT_27c4_5e02,DAT_27c4_5e04);
  iVar1 = FUN_2529_018e(DAT_27c4_5df6,DAT_27c4_5df8);
  FUN_112a_31be((0x140 - iVar1) / 2,0xa0,DAT_27c4_5df6,DAT_27c4_5df8,0xc1,0x5d);
  iVar1 = FUN_2529_018e(DAT_27c4_5dfa,DAT_27c4_5dfc);
  iVar2 = (300 - iVar1) / 2;
  iVar4 = (300 - iVar1) % 2;
  local_4[0] = DAT_27c4_5dfe + 'A';
  FUN_112a_31be(iVar2,0xb4,DAT_27c4_5dfa,DAT_27c4_5dfc,0xc1,0x5d);
  FUN_112a_31be(iVar2 + iVar1 + 10,0xb4,local_4);
  uVar3 = FUN_23ce_0008(DAT_27c4_5e00 + 1,0xc1,0x5d);
  FUN_112a_31be(iVar2 + iVar1 + 0x14,0xb4,uVar3,iVar4);
  for (iStack_10 = 0; iStack_10 < 3; iStack_10 = iStack_10 + 1) {
    for (iStack_e = 0; iStack_e < 3; iStack_e = iStack_e + 1) {
      FUN_247b_01b0(iStack_10 * 0x30 + 0x58,iStack_10 * 0x30 + 0x80);
      FUN_247b_01c3(iStack_e * 0x30 + 0xc,iStack_e * 0x30 + 0x34);
      for (iStack_c = 1; iStack_c <= *(int *)((iStack_e * 3 + iStack_10) * 0x2c + 0x29a2);
          iStack_c = iStack_c + 1) {
        FUN_207c_0483(*(undefined2 *)
                       ((iStack_e * 3 + iStack_10) * 0x2c + 0x29a2 + ((iStack_c + -1) * 3 + 3) * 2),
                      *(int *)((iStack_e * 3 + iStack_10) * 0x2c + 0x29a2 +
                              ((iStack_c + -1) * 3 + 1) * 2) + iStack_10 * 0x30 + 0x58,
                      *(int *)((iStack_e * 3 + iStack_10) * 0x2c + 0x29a2 +
                              ((iStack_c + -1) * 3 + 2) * 2) + iStack_e * 0x30 + 0xc,DAT_27c4_5e02,
                      DAT_27c4_5e04);
      }
    }
  }
  FUN_247b_01b0(0,0x13f);
  FUN_247b_01c3(0,199);
  return;
}

