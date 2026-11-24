
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_234f_0170(undefined2 param_1,undefined4 param_2)

{
  code *pcVar1;
  
  if (DAT_1fc3_03d0 != '\0') {
    _DAT_1fc3_03d3 = (undefined2)((ulong)param_2 >> 0x10);
    _DAT_1fc3_03d1 = (undefined2)param_2;
    pcVar1 = (code *)swi(0xf0);
    (*pcVar1)(0x27c4);
  }
  return;
}

