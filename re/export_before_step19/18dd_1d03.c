
void __cdecl16far FUN_18dd_1d03(int param_1,undefined4 param_2)

{
  undefined2 *puVar1;
  undefined2 uVar2;
  
  uVar2 = (undefined2)((ulong)param_2 >> 0x10);
  puVar1 = (undefined2 *)((int)param_2 + param_1 * 4);
  FUN_1000_0395(0x18dd,(int)param_2,uVar2,*puVar1,puVar1[1]);
  FUN_1000_0395(0x1000);
  return;
}

