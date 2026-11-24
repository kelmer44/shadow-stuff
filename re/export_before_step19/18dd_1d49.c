
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_18dd_1d49(undefined2 param_1,undefined2 param_2,undefined2 param_3)

{
  undefined2 *puVar1;
  undefined2 uVar2;
  undefined2 uVar3;
  undefined2 *puVar4;
  
  puVar1 = _DAT_27c4_60a2;
  DAT_27c4_60d4 = param_1;
  DAT_27c4_60b2 = param_2;
  puVar4 = (undefined2 *)_DAT_27c4_60a2;
  puVar4[1] = 0;
  *puVar1 = 4;
  uVar3 = DAT_27c4_60a4;
  FUN_168f_0a97(DAT_27c4_2e16 + 3,DAT_27c4_60b2,puVar4 + 2,DAT_27c4_60a4);
  if (DAT_27c4_0568 == '\0') {
    uVar2 = FUN_18dd_1d03(0,DAT_27c4_60a2,DAT_27c4_60a4);
    FUN_1b34_0483(uVar2,uVar3);
  }
  if (DAT_27c4_0568 == '\x02') {
    FUN_1f04_0428(DAT_27c4_60b2);
  }
  if (DAT_27c4_0568 == '\x01') {
    uVar2 = FUN_18dd_1d03(0,DAT_27c4_60a2,DAT_27c4_60a4);
    FUN_1b34_0483(uVar2,uVar3);
    FUN_1f04_0428(DAT_27c4_60b2);
  }
  DAT_27c4_3d50 = 1;
  DAT_27c4_60a6 = param_3;
  return;
}

