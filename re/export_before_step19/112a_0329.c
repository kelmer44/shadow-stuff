
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_112a_0329(void)

{
  if (*(char *)(DAT_27c4_0564 + 0x6f3) == '\0') {
    DAT_27c4_0564 = DAT_27c4_05c4;
  }
  else {
    DAT_27c4_5a20 = (uint)(DAT_27c4_0564 != 0);
    DAT_27c4_3d50 = 0;
    DAT_27c4_4626 = 0;
    *_DAT_27c4_423a = *(undefined1 *)(DAT_27c4_0564 + 0x6f3);
    FUN_168f_0a35(DAT_27c4_60d0,DAT_27c4_60d2,0,1000,0);
    FUN_168f_0a35(DAT_27c4_60c8,DAT_27c4_60ca,1,0x898,0);
  }
  return;
}

