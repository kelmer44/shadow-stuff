
undefined1 __cdecl16far FUN_2516_0056(uint param_1,undefined4 param_2)

{
  uint uVar1;
  int iVar2;
  uint uVar3;
  uint uVar4;
  int iVar5;
  
  iVar5 = (int)((ulong)param_2 >> 0x10);
  uVar4 = (uint)param_2;
  iVar2 = (param_1 & 0xfff) * 4;
  uVar3 = *(uint *)(iVar2 + uVar4);
  uVar1 = uVar3 + uVar4;
  uVar3 = *(int *)(iVar2 + uVar4 + 2) + (uint)CARRY2(uVar3,uVar4);
  return *(undefined1 *)((uVar1 & 0xf) + 1);
}

