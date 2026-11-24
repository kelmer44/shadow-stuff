
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2529_011f(uint *param_1,undefined2 param_2)

{
  uRam000200db = (undefined2)((ulong)param_1 >> 0x10);
  FUN_2004_0096 = (uint *)param_1;
  uRam0002008e = (char)FUN_2004_0096[1];
  uRam000200b6 = (uint)*(byte *)((int)FUN_2004_0096 + 3);
  if (*(byte *)((int)FUN_2004_0096 + 3) == 0) {
    uRam000200b6 = FUN_2004_0096[2];
  }
  _DAT_1fc3_03dc = FUN_2004_0096 + 4;
  _DAT_1fc3_03de =
       (int)FUN_2004_0096 +
       (*param_1 & 0xff) * -2 + CONCAT11((char)FUN_2004_0096[3],(char)(FUN_2004_0096[3] >> 8));
  _DAT_1fc3_03e0 = uRam000200db;
  uRam000200dd = param_2;
  uRam000200a7 = (char)param_2;
  return;
}

