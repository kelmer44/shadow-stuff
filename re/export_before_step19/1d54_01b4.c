
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1d54_01b4(char param_1)

{
  undefined2 uVar1;
  undefined2 uStack_4;
  
  for (uStack_4 = 0; uStack_4 < 0x300; uStack_4 = uStack_4 + 1) {
    uVar1 = (undefined2)((ulong)_DAT_27c4_5e76 >> 0x10);
    *(char *)(DAT_27c4_5e5e + uStack_4) =
         *(char *)((int)_DAT_27c4_5e76 + uStack_4) +
         (char)((int)(0x100 - (uint)*(byte *)((int)_DAT_27c4_5e76 + uStack_4)) / 0x10) * param_1;
  }
  FUN_1d54_0674(DAT_27c4_5e5e,DAT_27c4_5e60);
  return;
}

