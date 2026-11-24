
uint __cdecl16far FUN_168f_0484(int param_1,undefined2 param_2)

{
  int iVar1;
  undefined2 uVar2;
  undefined2 uVar3;
  uint uStack_4;
  
  uStack_4 = FUN_168f_0045(param_1,param_2);
  if (uStack_4 == 0xffff) {
    uStack_4 = FUN_168f_038b();
    if (uStack_4 == 0xffff) {
      FUN_168f_01f2();
      uStack_4 = FUN_168f_038b();
    }
  }
  uVar3 = (undefined2)((ulong)uStack_4 * 6 >> 0x10);
  iVar1 = (int)((ulong)uStack_4 * 6);
  *(undefined1 *)(iVar1 + 0x3286) = (undefined1)param_1;
  *(undefined1 *)(iVar1 + 0x3287) = (undefined1)param_2;
  if (param_1 == 0) {
    if (*(int *)(iVar1 + 0x3288) == 0 && *(int *)(iVar1 + 0x328a) == 0) {
      uVar2 = FUN_168f_0410(DAT_27c4_422e,DAT_27c4_4230,param_2);
      *(undefined2 *)(iVar1 + 0x328a) = uVar3;
      *(undefined2 *)(iVar1 + 0x3288) = uVar2;
    }
  }
  else {
    uVar2 = FUN_168f_03c6(param_1);
    *(undefined2 *)(iVar1 + 0x328a) = uVar3;
    *(undefined2 *)(iVar1 + 0x3288) = uVar2;
  }
  return uStack_4 & 0xff;
}

