
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far switchD_1000:4c0a::caseD_0(void)

{
  int *piVar1;
  int iVar2;
  char *pcVar3;
  int in_AX;
  undefined2 uVar4;
  undefined2 in_DX;
  int in_BX;
  char *pcVar5;
  int unaff_BP;
  int unaff_SI;
  undefined2 unaff_SS;
  bool in_CF;
  bool in_ZF;
  
  if (in_CF || in_ZF) {
    piVar1 = (int *)(in_BX + unaff_SI + 1);
    *piVar1 = *piVar1 + in_AX;
    uVar4 = FUN_168f_0528(4,*(undefined2 *)(unaff_BP + -0x22),*(undefined2 *)(unaff_BP + -0x20));
    *(undefined2 *)(unaff_BP + -2) = in_DX;
    *(undefined2 *)(unaff_BP + -4) = uVar4;
  }
  uVar4 = FUN_1b34_0d5c(*(undefined2 *)(unaff_BP + 8));
  *(undefined2 *)(unaff_BP + -0x16) = in_DX;
  *(undefined2 *)(unaff_BP + -0x18) = uVar4;
  *(uint *)(unaff_BP + -0x10) = (uint)*(byte *)((int)*(undefined4 *)(unaff_BP + -0x18) + 1);
  *(int *)(unaff_BP + -0x18) = *(int *)(unaff_BP + -0x18) + 2;
  if (*(int *)(unaff_BP + 10) == 0) {
    FUN_2546_00f9();
  }
  else if (*(int *)(unaff_BP + 10) < 0) {
    FUN_207c_0483(-*(int *)(unaff_BP + 10),0,0);
  }
  else if (*(int *)(unaff_BP + 10) < 32000) {
    FUN_207c_0483(*(undefined2 *)(unaff_BP + 10),0,0);
  }
  else if (*(int *)(unaff_BP + 10) == 32000) {
    FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6);
  }
  FUN_24cb_000e(DAT_27c4_59f0,DAT_27c4_59f2);
  pcVar3 = _DAT_27c4_60dc;
  pcVar5 = (char *)_DAT_27c4_60dc;
  *(undefined2 *)(unaff_BP + -0x1a) = (int)((ulong)_DAT_27c4_60dc >> 0x10);
  *(undefined2 *)(unaff_BP + -0x1c) = pcVar5;
  iVar2 = DAT_27c4_3d5a;
  *(int *)(unaff_BP + -0xe) = DAT_27c4_3d5a;
  if (iVar2 != 0) {
    *(int *)(unaff_BP + -0xc) = (int)*pcVar3;
    _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 1);
    if (DAT_27c4_420c != *(int *)(unaff_BP + -0xc)) {
      FUN_1f04_000b(0,1);
      FUN_2436_000c(0x4602,0x27c4,*(undefined2 *)(unaff_BP + -0xc));
      DAT_27c4_420c = *(int *)(unaff_BP + -0xc);
    }
  }
  *(undefined2 *)(unaff_BP + -0x14) = 0;
  while (*(int *)(unaff_BP + -0x14) < *(int *)(unaff_BP + 0xc)) {
    FUN_168f_0000();
    if (DAT_27c4_3d5a != 0) {
      uVar4 = (undefined2)((ulong)*(undefined4 *)(unaff_BP + -0x1c) >> 0x10);
      DAT_27c4_60dc = (char *)*(undefined4 *)(unaff_BP + -0x1c);
      _DAT_27c4_60de = uVar4;
      *(int *)(unaff_BP + -0xe) = DAT_27c4_3d5a;
      DAT_27c4_60dc = (char *)((int)DAT_27c4_60dc + 1);
      *(int *)(unaff_BP + -10) = (int)*DAT_27c4_60dc;
      _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 1);
    }
    *(undefined2 *)(unaff_BP + -6) = 0;
    *(undefined2 *)(unaff_BP + -0x12) = 0;
    while (*(int *)(unaff_BP + -0x12) < *(int *)(unaff_BP + -0x10)) {
      FUN_24cb_000e(DAT_27c4_5e82,DAT_27c4_5e84);
      uVar4 = FUN_1b34_0d75(*(undefined2 *)(unaff_BP + -0x22),*(undefined2 *)(unaff_BP + -0x20),
                            *(undefined2 *)(unaff_BP + -0x18),*(undefined2 *)(unaff_BP + -0x16),
                            *(undefined2 *)(unaff_BP + -0x12),*(undefined2 *)(unaff_BP + -6),0);
      *(undefined2 *)(unaff_BP + -6) = uVar4;
      FUN_168f_0000();
      FUN_1b34_0caf();
      if (*(int *)(unaff_BP + -8) == 1) {
        *(undefined2 *)(unaff_BP + -8) = 2;
        FUN_1d54_0674();
      }
      FUN_2546_0109();
      if ((*(int *)(unaff_BP + -0xe) != 0) &&
         (*(int *)(unaff_BP + -0x12) == *(int *)(unaff_BP + -10))) {
        *(int *)(unaff_BP + -0xc) = (int)*_DAT_27c4_60dc;
        _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 2);
        if (DAT_27c4_2e10 != 0) {
          FUN_1fb1_0036();
        }
        *(int *)(unaff_BP + -0xe) = *(int *)(unaff_BP + -0xe) + -1;
        if (*(int *)(unaff_BP + -0xe) != 0) {
          *(int *)(unaff_BP + -10) = (int)*_DAT_27c4_60dc;
          _DAT_27c4_60dc = (char *)CONCAT22(_DAT_27c4_60de,DAT_27c4_60dc + 1);
        }
      }
      FUN_168f_05d4();
      *(undefined1 *)(unaff_BP + -0x1d) = DAT_27c4_5a06;
      if (*(int *)(unaff_BP + -6) != 0) {
        *(int *)(unaff_BP + -0x12) = *(int *)(unaff_BP + -0x12) + -1;
      }
      if (*(char *)(unaff_BP + -0x1d) == '\x1c') {
        *(undefined2 *)(unaff_BP + -0x12) = *(undefined2 *)(unaff_BP + -0x10);
        *(undefined2 *)(unaff_BP + -0x14) = *(undefined2 *)(unaff_BP + 0xc);
        if (DAT_27c4_3d50 != 0) {
          FUN_168f_1f9f();
        }
      }
      if (*(char *)(unaff_BP + -0x1d) == '\x01') {
        FUN_1dbc_0174();
      }
      *(int *)(unaff_BP + -0x12) = *(int *)(unaff_BP + -0x12) + 1;
    }
    *(int *)(unaff_BP + -0x14) = *(int *)(unaff_BP + -0x14) + 1;
  }
  FUN_238f_0067();
  if (*(int *)(unaff_BP + -8) != 0) {
    FUN_1d54_0674();
  }
  if (DAT_27c4_3d50 != 0) {
    FUN_1b34_077c();
  }
  FUN_1b34_1547();
  FUN_24cb_000e(DAT_27c4_5e82,DAT_27c4_5e84);
  return;
}

