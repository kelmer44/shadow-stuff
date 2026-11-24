
undefined2 __cdecl16far FUN_1dbc_0a37(undefined2 param_1,undefined2 param_2)

{
  int iVar1;
  int iVar2;
  int iVar3;
  int iVar4;
  undefined2 uVar5;
  undefined2 uVar6;
  
  FUN_168f_01f2();
  uVar6 = (undefined2)((ulong)DAT_27c4_60cc >> 0x10);
  uVar5 = (undefined2)DAT_27c4_60cc;
  iVar1 = FUN_1000_0451(0xf3e,0,2,0);
  iVar1 = iVar1 << 1;
  FUN_2699_000f(0x2dee,0x27c4,uVar5,uVar6,iVar1);
  FUN_1dbc_06ab(uVar5,uVar6,iVar1);
  iVar3 = iVar1 >> 0xf;
  iVar4 = iVar3;
  iVar2 = FUN_2315_0114(param_1,param_2,uVar5,uVar6,iVar1,iVar3);
  if ((iVar3 == iVar4) && (iVar1 == iVar2)) {
    uVar5 = 1;
  }
  else {
    uVar5 = 0;
  }
  return uVar5;
}

