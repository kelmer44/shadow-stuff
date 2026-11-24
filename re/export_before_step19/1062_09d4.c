
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void FUN_1062_09d4(void)

{
  int iVar1;
  undefined2 uVar2;
  undefined1 local_52 [80];
  
  DAT_27c4_4284 = 1;
  DAT_27c4_0568 = 1;
  DAT_27c4_42a6 = FUN_2216_006f();
  iVar1 = FUN_2769_0026(DAT_27c4_42a6);
  if (iVar1 == -1) {
    FUN_26b1_000c(0x520,0x27c4);
    FUN_25a8_0006(0xffff);
  }
  FUN_2690_000b(local_52);
  FUN_15d7_003f(0x53d,0x27c4);
  FUN_1062_01c2();
  DAT_27c4_5da4 = 9;
  DAT_27c4_5da2 = 0;
  FUN_1062_05ef();
  FUN_1062_01a1(0,0);
  _DAT_27c4_5d90 = (uint)DAT_27c4_5da8;
  DAT_27c4_5da8 = 0;
  FUN_2282_0485(0,0x40);
  while (DAT_27c4_3d60 == 0) {
    if (DAT_27c4_5a06 == '\x01') {
      DAT_27c4_3d60 = 1;
    }
    if (DAT_27c4_5a06 == '\x1c') {
      FUN_168f_1f9f();
    }
    if (DAT_27c4_5a06 == '\x19') {
      FUN_168f_05d4();
    }
    if ((DAT_27c4_2df8 == 0) && (DAT_27c4_2df2 == 0)) {
      DAT_27c4_3d60 = 1;
    }
    FUN_168f_23cf();
  }
  FUN_112a_0006();
  if (DAT_27c4_2df2 == 5) {
    DAT_27c4_2dfa = 2;
  }
  if (DAT_27c4_2df2 == 9) {
    DAT_27c4_2dfa = 9;
  }
  FUN_2546_00f9();
  FUN_2546_0109();
  DAT_27c4_5da8 = DAT_27c4_5d90;
  FUN_1062_01a1(0,0);
  do {
    if (((DAT_27c4_2df2 == 7) && (DAT_27c4_2df8 == 1)) && (DAT_27c4_0566 == 0)) {
      FUN_2699_000f(DAT_27c4_5e76,DAT_27c4_5e78,DAT_27c4_5d96,DAT_27c4_5d98,0x300);
      FUN_2699_000f(DAT_27c4_5d9a,DAT_27c4_5d9c,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
      FUN_2699_000f(DAT_27c4_5d9a,DAT_27c4_5d9c,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
      FUN_2546_00f9();
      FUN_2546_0109();
      FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
      DAT_27c4_0566 = 1;
    }
    if (((DAT_27c4_2df2 == 2) && (DAT_27c4_2df8 == 0x16)) && (DAT_27c4_0566 == 1)) {
      FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e76,DAT_27c4_5e78,0x300);
      FUN_2699_000f(DAT_27c4_5d96,DAT_27c4_5d98,DAT_27c4_5e5e,DAT_27c4_5e60,0x300);
      FUN_1d54_0674(DAT_27c4_5e76,DAT_27c4_5e78);
      DAT_27c4_0566 = 0;
    }
    if (*(int *)(DAT_27c4_4274 * 2 + 0x3b2a) == 1) {
      FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6,DAT_27c4_5e82,DAT_27c4_5e84);
      uVar2 = FUN_14ce_0524();
      *(undefined2 *)(DAT_27c4_4274 * 2 + 0x3b2a) = uVar2;
      FUN_1b34_1547();
    }
    if (((DAT_27c4_3d54 == 0) && (DAT_27c4_2df2 != 3)) &&
       ((DAT_27c4_2e6d != '\x04' && ((DAT_27c4_3d2e == 0 && (DAT_27c4_3d50 == 0)))))) {
      FUN_112a_38f4();
    }
    else if ((DAT_27c4_5a06 == '\x1c') || (((DAT_27c4_5a0c & 1) != 0 && (DAT_27c4_3d50 != 0)))) {
      FUN_168f_1f9f();
    }
    FUN_168f_23cf();
    if (DAT_27c4_3d4a != 0) {
      do {
        iVar1 = FUN_112a_109f();
      } while (iVar1 == 0);
      FUN_1d54_002c();
      DAT_27c4_3d4a = 0;
    }
    FUN_112a_3873();
  } while( true );
}

