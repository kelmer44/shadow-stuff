
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_230e_0004(undefined2 param_1)

{
  code *pcVar1;
  undefined2 in_BX;
  undefined2 unaff_ES;
  
  FUN_2004_001b = param_1;
  pcVar1 = (code *)swi(0x21);
  (*pcVar1)();
  pcVar1 = (code *)swi(0x21);
  _DAT_1fc3_03d0 = in_BX;
  _DAT_1fc3_03d2 = unaff_ES;
  (*pcVar1)();
  return;
}

