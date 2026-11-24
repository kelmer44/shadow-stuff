
void __cdecl16far FUN_14ce_0072(int param_1,int param_2)

{
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  if (param_2 == -1) {
    *(undefined2 *)(param_1 * 0xc + 0xa3e) = *(undefined2 *)(param_1 * 0xc + 0xa36);
    for (uStack_4 = 0; uStack_4 < 0x18; uStack_4 = uStack_4 + 2) {
      for (uStack_6 = 1; uStack_6 < 6; uStack_6 = uStack_6 + 1) {
        FUN_247b_01c3(0x3c,0x9c);
        FUN_14ce_0005(param_1,uStack_6,0,-uStack_4);
      }
      FUN_247b_01c3(0,0x140);
      FUN_14ce_0055();
      FUN_2546_0109();
    }
    for (uStack_6 = 0; uStack_6 < 5; uStack_6 = uStack_6 + 1) {
      *(undefined2 *)(param_1 * 0xc + 0xa34 + uStack_6 * 2) =
           *(undefined2 *)(param_1 * 0xc + 0xa34 + (uStack_6 + 1) * 2);
    }
    *(undefined2 *)(param_1 * 0xc + 0xa3e) = *(undefined2 *)(param_1 * 0xc + 0xa36);
  }
  if (param_2 == 1) {
    *(undefined2 *)(param_1 * 0xc + 0xa34) = *(undefined2 *)(param_1 * 0xc + 0xa3c);
    for (uStack_4 = 0; uStack_4 < 0x18; uStack_4 = uStack_4 + 2) {
      for (uStack_6 = 0; uStack_6 < 5; uStack_6 = uStack_6 + 1) {
        FUN_247b_01c3(0x3c,0x9c);
        FUN_14ce_0005(param_1,uStack_6,0,uStack_4);
      }
      FUN_247b_01c3(0,0x140);
      FUN_14ce_0055();
      FUN_2546_0109();
    }
    for (uStack_6 = 5; 0 < uStack_6; uStack_6 = uStack_6 + -1) {
      *(undefined2 *)(param_1 * 0xc + 0xa34 + uStack_6 * 2) =
           *(undefined2 *)(param_1 * 0xc + 0xa34 + (uStack_6 + -1) * 2);
    }
    *(undefined2 *)(param_1 * 0xc + 0xa34) = *(undefined2 *)(param_1 * 0xc + 0xa3c);
  }
  return;
}

