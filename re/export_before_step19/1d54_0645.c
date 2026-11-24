
void __cdecl16far FUN_1d54_0645(undefined4 param_1,int param_2)

{
  undefined2 uVar1;
  undefined2 uStack_4;
  
  uVar1 = (undefined2)((ulong)param_1 >> 0x10);
  uStack_4 = *(int *)((int)param_1 + 0x1a) - param_2;
  if (uStack_4 < 0) {
    uStack_4 = 0;
  }
  *(int *)((int)param_1 + 0x1a) = uStack_4;
  return;
}

