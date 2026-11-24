
void __cdecl16far
FUN_18dd_000b(undefined2 param_1,undefined2 param_2,int param_3,undefined2 param_4,
             undefined2 param_5,undefined2 param_6,undefined2 param_7)

{
  undefined2 uVar1;
  undefined2 in_DX;
  undefined2 local_a;
  undefined2 uStack_8;
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  uStack_6 = FUN_2315_0031(param_1,param_2,0x3ed);
  param_3 = param_3 >> 0xf;
  uStack_4 = in_DX;
  uVar1 = FUN_1000_0512(0xffff,0xffff);
  FUN_2315_0006(uStack_6,uStack_4,uVar1,param_3);
  FUN_2315_0191(uStack_6,uStack_4,&local_a);
  FUN_2315_0006(uStack_6,uStack_4,local_a,uStack_8,0xffff,0xffff);
  FUN_2315_0191(uStack_6,uStack_4,param_4,param_5,param_6,param_7);
  FUN_2315_022d(uStack_6,uStack_4);
  return;
}

