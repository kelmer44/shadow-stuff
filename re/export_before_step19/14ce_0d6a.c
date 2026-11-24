
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

bool __cdecl16far FUN_14ce_0d6a(void)

{
  bool bVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  undefined2 uVar6;
  undefined2 uVar7;
  int iStack_1c;
  int iStack_1a;
  int iStack_14;
  int iStack_12;
  int iStack_c;
  int iStack_a;
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  iStack_6 = 0x38;
  iStack_4 = 1;
  uVar6 = 0;
  DAT_27c4_5df6 = FUN_238f_000a(0x32,0);
  uVar7 = 0;
  DAT_27c4_5df8 = uVar6;
  DAT_27c4_5dfa = FUN_238f_000a(0x32,0);
  DAT_27c4_5dfc = uVar7;
  FUN_168f_0a97(2,0x27,DAT_27c4_5dfa,uVar7);
  DAT_27c4_5e02 = FUN_1ecd_000a(0x2b3c,0x27c4,0x13);
  DAT_27c4_5e04 = uVar7;
  FUN_14ce_0ab7();
  DAT_27c4_5dfa = DAT_27c4_5dfa + 1;
  iStack_1a = 0;
  iStack_1c = 0;
  while ((iStack_1c < 2 && (iStack_1a != 3))) {
    FUN_168f_0a97(2,iStack_1c + 0x25,DAT_27c4_5df6,DAT_27c4_5df8);
    DAT_27c4_5df6 = DAT_27c4_5df6 + 1;
    _DAT_27c4_5dfe = FUN_168f_0762(0xb);
    DAT_27c4_5e00 = FUN_168f_0762(0x10);
    iVar2 = FUN_168f_0762(3);
    iVar3 = FUN_168f_0762(3);
    for (iStack_c = 0; iStack_c < 3; iStack_c = iStack_c + 1) {
      for (iStack_a = 0; iStack_a < 3; iStack_a = iStack_a + 1) {
        do {
          iVar4 = FUN_168f_0762(0xb);
          iVar5 = FUN_168f_0762(0x10);
          if ((iStack_c == iVar2) && (iStack_a == iVar3)) {
            for (iStack_8 = 0; iStack_8 < 0x16; iStack_8 = iStack_8 + 1) {
              *(undefined2 *)((iStack_a * 3 + iStack_c) * 0x2c + 0x29a2 + iStack_8 * 2) =
                   *(undefined2 *)
                    ((DAT_27c4_5e00 * DAT_27c4_0b5e + _DAT_27c4_5dfe) * 0x2c + 0xb62 + iStack_8 * 2)
              ;
            }
          }
          else {
            for (iStack_8 = 0; iStack_8 < 0x16; iStack_8 = iStack_8 + 1) {
              *(undefined2 *)((iStack_a * 3 + iStack_c) * 0x2c + 0x29a2 + iStack_8 * 2) =
                   *(undefined2 *)((iVar5 * DAT_27c4_0b5e + iVar4) * 0x2c + 0xb62 + iStack_8 * 2);
            }
          }
        } while ((iVar4 == _DAT_27c4_5dfe) && (iVar5 == DAT_27c4_5e00));
      }
    }
    FUN_14ce_0aed(iStack_1c);
    DAT_27c4_6096 = 10;
    FUN_18dd_0942();
    iStack_12 = 0;
    iStack_14 = 0;
    bVar1 = false;
    while (!bVar1) {
      FUN_14ce_0aed(iStack_1c);
      FUN_2524_000e(iStack_14 * 0x30 + 0x56,iStack_12 * 0x30 + 10,iStack_14 * 0x30 + 0x82,
                    iStack_12 * 0x30 + 0x36,iStack_6);
      iStack_6 = iStack_6 + iStack_4;
      if (iStack_6 == 0x3f) {
        iStack_4 = -1;
      }
      if (iStack_6 == 0x38) {
        iStack_4 = 1;
      }
      FUN_2546_0109();
      if (((DAT_27c4_5a04 & 1) != 0) && (0 < iStack_12)) {
        iStack_12 = iStack_12 + -1;
        FUN_112a_0006();
      }
      if (((DAT_27c4_5a04 & 2) != 0) && (iStack_12 < 2)) {
        iStack_12 = iStack_12 + 1;
        FUN_112a_0006();
      }
      if (((DAT_27c4_5a04 & 4) != 0) && (0 < iStack_14)) {
        iStack_14 = iStack_14 + -1;
        FUN_112a_0006();
      }
      if (((DAT_27c4_5a04 & 8) != 0) && (iStack_14 < 2)) {
        iStack_14 = iStack_14 + 1;
        FUN_112a_0006();
      }
      if (DAT_27c4_5a06 == '\x1c') {
        bVar1 = true;
        FUN_112a_0006();
      }
    }
    if ((iStack_14 == iVar2) && (iStack_12 == iVar3)) {
      iStack_1a = 0;
      iStack_1c = iStack_1c + 1;
    }
    else {
      iStack_1a = iStack_1a + 1;
    }
  }
  FUN_238f_0067(DAT_27c4_5e02,DAT_27c4_5e04);
  FUN_112a_0006();
  return iStack_1a == 0;
}

