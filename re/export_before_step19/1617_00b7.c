
void __cdecl16far FUN_1617_00b7(int param_1,undefined4 param_2)

{
  int iVar1;
  undefined2 *puVar2;
  undefined2 uVar3;
  
  uVar3 = (undefined2)((ulong)param_2 >> 0x10);
  iVar1 = (int)param_2;
  puVar2 = (undefined2 *)(iVar1 + param_1 * 4);
  FUN_1000_0395(0x1617,iVar1,uVar3,*puVar2,puVar2[1],iVar1,uVar3);
  FUN_1000_0395(0x1000);
  return;
}

