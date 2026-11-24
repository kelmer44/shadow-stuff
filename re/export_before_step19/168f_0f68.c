
void __cdecl16far FUN_168f_0f68(undefined4 param_1,undefined2 param_2)

{
  long lVar1;
  int iVar2;
  undefined2 uVar3;
  int iVar4;
  undefined2 uVar5;
  
  uVar5 = (undefined2)((ulong)param_1 >> 0x10);
  iVar4 = (int)param_1;
  if (*(char *)(iVar4 + 0xb) == -1) {
    *(undefined2 *)(iVar4 + 0x12) = 0;
  }
  else {
    lVar1 = (ulong)(uint)(int)*(char *)(iVar4 + 0xb) * 6;
    uVar3 = (undefined2)((ulong)lVar1 >> 0x10);
    iVar2 = (int)lVar1;
    iVar2 = FUN_1b34_0d5c(param_2,*(undefined2 *)(iVar2 + 0x3288),*(undefined2 *)(iVar2 + 0x328a));
    *(uint *)(iVar4 + 0x12) = (uint)*(byte *)(iVar2 + 1);
  }
  *(undefined2 *)(iVar4 + 0xe) = 0;
  *(undefined2 *)(iVar4 + 0xc) = param_2;
  *(undefined1 *)(iVar4 + 0x14) = 0xff;
  return;
}

