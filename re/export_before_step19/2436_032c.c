
undefined2 __cdecl16far FUN_2436_032c(undefined2 param_1,undefined2 param_2,int param_3)

{
  int in_DX;
  undefined1 local_1d8 [50];
  undefined2 local_1a6;
  undefined2 uStack_1a4;
  int iStack_1a2;
  int iStack_1a0;
  undefined1 local_19e [4];
  undefined2 uStack_19a;
  int local_192;
  int iStack_190;
  undefined1 local_18e [396];
  
  FUN_23c7_0001(local_1d8);
  iStack_1a2 = FUN_2315_0031(local_1d8);
  if (in_DX == 0 && iStack_1a2 == 0) {
    uStack_19a = 0xffff;
  }
  else {
    iStack_1a0 = in_DX;
    FUN_2315_0006(iStack_1a2,in_DX,(param_3 + 1) * 4,0,0xffff,0xffff);
    FUN_2315_0191(iStack_1a2,iStack_1a0,&local_1a6);
    FUN_2315_0006(iStack_1a2,iStack_1a0,local_1a6,uStack_1a4,0xffff,0xffff);
    FUN_2315_0191(iStack_1a2,iStack_1a0,&local_192);
    if (local_192 != 0 || iStack_190 != 0) {
      FUN_2315_0191(iStack_1a2,iStack_1a0,local_18e);
    }
    FUN_2315_0191(iStack_1a2,iStack_1a0,local_19e);
    FUN_2315_022d(iStack_1a2,iStack_1a0);
  }
  return uStack_19a;
}

