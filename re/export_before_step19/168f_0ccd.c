
void __cdecl16far FUN_168f_0ccd(void)

{
  char cVar1;
  uint uVar2;
  undefined2 uVar3;
  undefined2 uVar4;
  uint uVar5;
  uint uStack_8;
  
  DAT_27c4_5e4a = FUN_2004_0008();
  DAT_27c4_2e0c = 0;
  uVar3 = 0;
  DAT_27c4_421e = FUN_238f_000a(13000,0);
  uVar4 = 0;
  DAT_27c4_4220 = uVar3;
  DAT_27c4_4222 = FUN_238f_000a(10,0);
  DAT_27c4_4224 = uVar4;
  FUN_1fb1_0000();
  FUN_2004_06db();
  uVar2 = (int)DAT_27c4_5e6a + (int)DAT_27c4_5e8a + (int)DAT_27c4_5e72;
  uVar5 = (int)uVar2 >> 0xf;
  uStack_8 = 0;
  while( true ) {
    if ((uVar5 <= (uint)((int)uStack_8 >> 0xf)) &&
       (((int)uStack_8 >> 0xf != uVar5 || (uVar2 <= uStack_8)))) break;
    FUN_27b5_0011();
    uStack_8 = uStack_8 + 1;
  }
  uVar3 = 1;
  DAT_27c4_5e82 = FUN_238f_000a(0x1940,1);
  DAT_27c4_5e84 = uVar3;
  DAT_27c4_60cc = FUN_1000_0395(0x238f);
  uVar3 = 0;
  DAT_27c4_4216 = FUN_238f_000a(3000,0);
  uVar4 = 0;
  DAT_27c4_4218 = uVar3;
  DAT_27c4_60a2 = FUN_238f_000a(1000,0);
  uVar3 = 0;
  DAT_27c4_60a4 = uVar4;
  DAT_27c4_60d0 = FUN_238f_000a(1000,0);
  uVar4 = 0;
  DAT_27c4_60d2 = uVar3;
  DAT_27c4_5e5e = FUN_238f_000a(0x300,0);
  uVar3 = 0;
  DAT_27c4_5e60 = uVar4;
  DAT_27c4_60c8 = FUN_238f_000a(0x898,0);
  DAT_27c4_60ca = uVar3;
  FUN_2699_000f(DAT_27c4_5e76,DAT_27c4_5e78,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
  DAT_27c4_59fa = 0x1dbc;
  DAT_27c4_59f8 = 0x490;
  FUN_112a_0329();
  FUN_168f_09a9();
  FUN_1b34_0324(0x13);
  FUN_18dd_1ce6();
  DAT_27c4_2df2 = 0;
  DAT_27c4_2dfa = 0;
  DAT_27c4_2df8 = 0xffff;
  FUN_168f_0f3a();
  FUN_18dd_0154();
  FUN_18dd_0125();
  cVar1 = FUN_168f_0484(1,0);
  FUN_168f_0fd9(0,(int)cVar1);
  FUN_168f_1ef4(0,0xa0,0xbe);
  DAT_27c4_2e6e = 99;
  return;
}

