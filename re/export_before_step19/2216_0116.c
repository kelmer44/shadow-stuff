
undefined2 __cdecl16far
FUN_2216_0116(undefined2 param_1,undefined2 param_2,undefined2 param_3,undefined2 param_4)

{
  uint uVar1;
  
  DAT_27c4_5128 = 0;
  do {
    DAT_27c4_512a = 0x1a;
    DAT_27c4_512c = 0x84;
    DAT_27c4_5137 = 1;
    DAT_27c4_513c = param_3;
    DAT_27c4_513e = param_4;
    DAT_27c4_5138 = param_1;
    DAT_27c4_513a = param_2;
    uVar1 = FUN_2216_0008();
    if ((uVar1 & 0x200) != 0) {
      return 0;
    }
    DAT_27c4_5128 = DAT_27c4_5128 + 1;
  } while (DAT_27c4_5128 < 30000);
  return 1;
}

