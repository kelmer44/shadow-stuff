
void __cdecl16far FUN_1cc6_0222(undefined4 param_1)

{
  int iVar1;
  undefined2 uVar2;
  
  uVar2 = (undefined2)((ulong)param_1 >> 0x10);
  iVar1 = (int)param_1;
  if (((*(uint *)(iVar1 + 0x22) & 3) != 0) && ((*(uint *)(iVar1 + 0x22) & 4) == 0)) {
    *(undefined2 *)(iVar1 + 0x28) = *(undefined2 *)(iVar1 + 0x24);
    *(undefined2 *)(iVar1 + 0x2a) = *(undefined2 *)(iVar1 + 0x26);
    *(uint *)(iVar1 + 0x22) = *(uint *)(iVar1 + 0x22) | 4;
  }
  return;
}

