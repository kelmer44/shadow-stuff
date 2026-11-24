
void __cdecl16far FUN_112a_245b(int param_1,undefined2 param_2,undefined2 param_3)

{
  undefined2 uStack_4;
  
  FUN_112a_001c();
  if (param_1 == 0) {
    for (uStack_4 = 0x48; 0x40 < uStack_4; uStack_4 = uStack_4 + -2) {
      FUN_112a_2184(param_2,param_3,uStack_4);
      FUN_2546_0109();
    }
  }
  else {
    for (uStack_4 = 0x40; uStack_4 < 0x48; uStack_4 = uStack_4 + 2) {
      FUN_112a_2184(param_2,param_3,uStack_4);
      FUN_2546_0109();
    }
  }
  return;
}

