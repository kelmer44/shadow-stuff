
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1d54_006e(undefined2 param_1)

{
  char cVar1;
  int iVar2;
  int iVar3;
  
  iVar3 = 0x10;
  iVar2 = FUN_234f_0005(0,0,0x10);
  if ((iVar3 == -1) && (iVar2 == -1)) {
    FUN_1d54_002c();
    cVar1 = FUN_2436_000c(DAT_27c4_423e,_DAT_27c4_4240,param_1,DAT_27c4_421e,DAT_27c4_4220);
    if (cVar1 == '\0') {
      FUN_168f_0263(9,0);
    }
    else {
      DAT_27c4_2e0c = param_1;
      FUN_234f_019a(0,DAT_27c4_421e,DAT_27c4_4220);
      FUN_234f_0005(0,0,0x80);
      FUN_234f_0005(DAT_27c4_2e0e,0,0x2000);
    }
  }
  return;
}

