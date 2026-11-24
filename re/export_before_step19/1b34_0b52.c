
void __cdecl16far FUN_1b34_0b52(void)

{
  int *piVar1;
  undefined2 in_DX;
  undefined4 uStack_a;
  int iStack_6;
  int iStack_4;
  
  piVar1 = (int *)FUN_18dd_00ac(DAT_27c4_60d4);
  uStack_a = (int *)CONCAT22(in_DX,piVar1);
  if (piVar1[0xf] == -1) {
    iStack_6 = *uStack_a;
    iStack_4 = piVar1[1] - (DAT_27c4_5ef0 + 0x32);
  }
  else {
    iStack_6 = piVar1[0xf];
    iStack_4 = piVar1[0x10];
  }
  if (DAT_27c4_420e == 0) {
    FUN_1b34_0563(iStack_6 - (DAT_27c4_5eee + DAT_27c4_4600),iStack_4 - DAT_27c4_4600,
                  iStack_6 + DAT_27c4_5eee + DAT_27c4_4600,iStack_4 + DAT_27c4_5ef0);
  }
  FUN_1b34_03c2(DAT_27c4_6086,DAT_27c4_6088,iStack_6 + 1,iStack_4,DAT_27c4_60a6,0);
  DAT_27c4_60c4 = DAT_27c4_60c4 + -1;
  if ((DAT_27c4_0568 == '\0') && (DAT_27c4_60c4 < 1)) {
    DAT_27c4_3d50 = DAT_27c4_3d52;
    if (DAT_27c4_3d52 == 0) {
      FUN_1b34_077c();
    }
    else {
      FUN_1b34_0483(DAT_27c4_5e54,DAT_27c4_5e56);
    }
  }
  if ((DAT_27c4_0568 == '\x01') && (DAT_27c4_60c4 < 1)) {
    DAT_27c4_3d50 = DAT_27c4_3d52;
    if (DAT_27c4_3d52 == 0) {
      if ((DAT_27c4_427e == 0) && (DAT_27c4_4626 == '\0')) {
        FUN_1b34_077c();
      }
      else {
        DAT_27c4_60c4 = 2;
        DAT_27c4_3d50 = 1;
      }
    }
    else {
      FUN_1b34_0483(DAT_27c4_5e54,DAT_27c4_5e56);
    }
  }
  if ((DAT_27c4_0568 == '\x02') && (DAT_27c4_60c4 < 1)) {
    DAT_27c4_3d50 = DAT_27c4_3d52;
    if (DAT_27c4_3d52 == 0) {
      if ((DAT_27c4_427e == 0) && (DAT_27c4_4626 == '\0')) {
        FUN_1b34_077c();
      }
    }
    else {
      FUN_1b34_0483(DAT_27c4_5e54,DAT_27c4_5e56);
    }
  }
  return;
}

