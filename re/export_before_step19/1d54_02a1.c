
void __cdecl16far
FUN_1d54_02a1(undefined2 param_1,undefined2 param_2,int param_3,undefined2 param_4)

{
  undefined2 uStack_8;
  undefined2 uStack_4;
  
  DAT_27c4_5e62 = param_1;
  DAT_27c4_5e64 = param_2;
  DAT_27c4_5e68 = param_3;
  uStack_8 = 0x5ef2;
  for (uStack_4 = 0; uStack_4 < DAT_27c4_5e68; uStack_4 = uStack_4 + 1) {
    FUN_1d54_0243(uStack_8,0x27c4);
    uStack_8 = uStack_8 + 8;
  }
  DAT_27c4_60ac = param_4;
  return;
}

