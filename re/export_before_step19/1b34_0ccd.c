
void __cdecl16far FUN_1b34_0ccd(int param_1)

{
  undefined2 uStack_4;
  
  FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6,DAT_27c4_59f0,DAT_27c4_59f2);
  for (uStack_4 = 0; uStack_4 < 0x140; uStack_4 = uStack_4 + 0x28) {
    if (param_1 == -1) {
      FUN_2004_001b(0x28);
      FUN_2004_0096(0x28,uStack_4);
    }
    else {
      FUN_2004_0059(0x28);
      FUN_2004_00dd(0x28,uStack_4);
    }
    FUN_2546_0109();
    FUN_168f_05d4();
  }
  return;
}

