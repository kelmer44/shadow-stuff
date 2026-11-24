
/* WARNING: Removing unreachable block (ram,0x0001e114) */
/* WARNING: Removing unreachable block (ram,0x0001e11b) */
/* WARNING: Removing unreachable block (ram,0x0001e11f) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined2 __cdecl16far FUN_1dbc_0490(undefined2 param_1,undefined2 param_2)

{
  undefined2 uVar1;
  undefined2 in_DX;
  
  if (DAT_27c4_461e == 0) {
    DAT_27c4_461e = 1;
    FUN_2216_01b4();
    DAT_27c4_4280 = 0xff;
    return 1;
  }
  DAT_27c4_461e = 0;
  _DAT_27c4_59f0 = _DAT_27c4_59f4;
  FUN_1dbc_008d(0x6e,0x55,0xd2,0x73,0x9c);
  FUN_1b34_0324(0);
  uVar1 = FUN_18dd_1d03(1,DAT_27c4_60d0,DAT_27c4_60d2);
  FUN_2529_0014(0x78,0x5a,DAT_27c4_59f4,DAT_27c4_59f6,uVar1,in_DX);
  FUN_2529_0014(0x86,0x68,DAT_27c4_59f4,DAT_27c4_59f6,param_1,param_2);
  do {
  } while( true );
}

