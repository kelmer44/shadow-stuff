
undefined2 __cdecl16far FUN_234f_00b3(void)

{
  code *pcVar1;
  undefined2 uVar2;
  
  if ((((int)uRam000003c0 != 0 || uRam000003c0._2_2_ != 0) &&
      ((char *)*(int *)((int)uRam000003c0 + 2) ==
       (char *)s_No_Sample_for_the_following_Text_27c4_4642 + 7)) &&
     (*(int *)((int)uRam000003c0 + 4) == 0x4d47)) {
    DAT_1fc3_03d0 = 1;
    FUN_236a_016f(0x108,0x2000);
    pcVar1 = (code *)swi(0xf0);
    (*pcVar1)();
    pcVar1 = (code *)swi(0xf0);
    uVar2 = (*pcVar1)();
    return uVar2;
  }
  return 0;
}

