
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1c9c_0130(int param_1)

{
  uint uVar1;
  int iVar2;
  undefined4 uStack_14;
  undefined1 local_e [8];
  undefined2 uStack_6;
  undefined2 uStack_4;
  
  DAT_27c4_3d40 = 0;
  if (DAT_27c4_2e28 != 0xf) {
    FUN_1c9c_004b(local_e);
    uVar1 = FUN_1cc6_0572(local_e);
    if (uVar1 != 0) {
      DAT_27c4_3d40 = 1;
      iVar2 = (uVar1 & 0xff) * 8;
      uStack_14 = (undefined2 *)CONCAT22(0x27c4,(undefined2 *)(iVar2 + 0x32fe));
      DAT_27c4_5e90 = DAT_27c4_2e5c;
      DAT_27c4_5eec = *(undefined2 *)(iVar2 + 0x3302);
      DAT_27c4_6082 = *(int *)(iVar2 + 0x3304) + -6;
      if (*(char *)(iVar2 + 0x3301) == '\0') {
        uStack_4 = (undefined2)((ulong)_DAT_27c4_60c8 >> 0x10);
        uStack_6 = (undefined2)_DAT_27c4_60c8;
      }
      else {
        uStack_4 = (undefined2)((ulong)_DAT_27c4_60a2 >> 0x10);
        uStack_6 = (undefined2)_DAT_27c4_60a2;
      }
      if ((param_1 != 0) && ((DAT_27c4_3d54 == 0 || (DAT_27c4_3d50 == 0)))) {
        FUN_1c9c_000c(*uStack_14,0x14,uStack_6,uStack_4);
      }
    }
  }
  return;
}

