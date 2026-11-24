
void __cdecl16far FUN_14ce_0295(int param_1,int param_2)

{
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  if (param_2 == -1) {
    *(undefined2 *)(param_1 * 2 + 0xa70) = *(undefined2 *)(param_1 * 2 + 0xa40);
    for (uStack_4 = 0; uStack_4 < 0x18; uStack_4 = uStack_4 + 2) {
      for (uStack_6 = 1; uStack_6 < 6; uStack_6 = uStack_6 + 1) {
        FUN_247b_01b0(0x78,0xd7);
        FUN_14ce_0005(uStack_6,param_1,-uStack_4,0);
      }
      FUN_247b_01b0(0,0x13f);
      FUN_14ce_0055();
      FUN_2546_0109();
    }
    for (uStack_6 = 0; uStack_6 < 5; uStack_6 = uStack_6 + 1) {
      *(undefined2 *)(uStack_6 * 0xc + 0xa34 + param_1 * 2) =
           *(undefined2 *)((uStack_6 + 1) * 0xc + 0xa34 + param_1 * 2);
    }
    *(undefined2 *)(param_1 * 2 + 0xa70) = *(undefined2 *)(param_1 * 2 + 0xa40);
  }
  if (param_2 == 1) {
    *(undefined2 *)(param_1 * 2 + 0xa34) = *(undefined2 *)(param_1 * 2 + 0xa64);
    for (uStack_4 = 0; uStack_4 < 0x18; uStack_4 = uStack_4 + 2) {
      for (uStack_6 = 0; uStack_6 < 5; uStack_6 = uStack_6 + 1) {
        FUN_247b_01b0(0x78,0xd7);
        FUN_14ce_0005(uStack_6,param_1,uStack_4,0);
      }
      FUN_247b_01b0(0,0x13f);
      FUN_14ce_0055();
      FUN_2546_0109();
    }
    for (uStack_6 = 5; 0 < uStack_6; uStack_6 = uStack_6 + -1) {
      *(undefined2 *)(uStack_6 * 0xc + 0xa34 + param_1 * 2) =
           *(undefined2 *)((uStack_6 + -1) * 0xc + 0xa34 + param_1 * 2);
    }
    *(undefined2 *)(param_1 * 2 + 0xa34) = *(undefined2 *)(param_1 * 2 + 0xa64);
  }
  return;
}

