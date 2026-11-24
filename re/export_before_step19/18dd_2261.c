
void __cdecl16far FUN_18dd_2261(void)

{
  byte *pbVar1;
  int iVar2;
  undefined2 in_DX;
  
  if (DAT_27c4_3d50 == 0) {
    pbVar1 = (byte *)((int)DAT_27c4_5e86 + 9);
    *pbVar1 = *pbVar1 & 0xbf;
    if (DAT_27c4_60d4 == 10) {
      if (DAT_27c4_3d34 != -1) {
        ((undefined1 *)&DAT_27c4_2e86)[DAT_27c4_3d34 * 0x34] = 1;
      }
      DAT_27c4_3076 = 0;
      DAT_27c4_3d5c = 1;
    }
    else if (DAT_27c4_3d34 != -1) {
      iVar2 = FUN_18dd_00ac(DAT_27c4_60d4);
      FUN_168f_0f68(iVar2,in_DX,DAT_27c4_3d34);
      *(undefined1 *)(iVar2 + 0x14) = (undefined1)DAT_27c4_60e6;
      *(undefined2 *)(iVar2 + 0xe) = DAT_27c4_60d6;
      DAT_27c4_3d34 = -1;
    }
  }
  else {
    DAT_27c4_60c6 = 1;
  }
  return;
}

