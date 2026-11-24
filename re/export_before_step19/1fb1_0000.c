
void __cdecl16far FUN_1fb1_0000(void)

{
  code *pcVar1;
  uint uVar2;
  
  uVar2 = uRam000003c6 | uRam000003c4;
  if (uVar2 != 0) {
    uVar2 = 0;
    if (((char *)*(int *)(uRam000003c4 + 2) ==
         (char *)s_No_Sample_for_the_following_Text_27c4_4642 + 7) &&
       (*(int *)(uRam000003c4 + 4) == 0x4d47)) {
      pcVar1 = (code *)swi(0xf1);
      uVar2 = (*pcVar1)();
    }
  }
  DAT_27c4_4664 = uVar2;
  return;
}

