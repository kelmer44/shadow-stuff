
void FUN_112a_0979(undefined2 param_1,uint param_2,int param_3)

{
  int iVar1;
  uint uVar2;
  int iVar3;
  int iStack_2c;
  int iStack_2a;
  undefined1 local_28 [30];
  int iStack_a;
  int iStack_8;
  int iStack_6;
  uint uStack_4;
  
  iVar3 = 0;
  iStack_2a = 0;
  iStack_a = 0x5f;
  iStack_8 = 0x40;
  iStack_6 = 0xc;
  FUN_2699_000f(param_3 * 0x1e + 0x5c6,0x27c4,local_28);
  *(undefined1 *)(param_3 * 0x1e + 0x5c6) = 0;
  do {
    FUN_24ff_002a(0x5e,param_3 * 0xc + 0x3f,0xe8,param_3 * 0xc + 0x48,0x13);
    FUN_1b34_0324(0x78);
    iVar1 = FUN_2529_018e(param_3 * 0x1e + 0x5c6,0x27c4);
    uStack_4 = 0x87U - iVar1 >> 1;
    FUN_2529_0014(uStack_4 + iStack_a + 1,iStack_6 * param_3 + iStack_8 + 1,DAT_27c4_59f0,
                  DAT_27c4_59f2,param_3 * 0x1e + 0x5c6,0x27c4);
    FUN_1b34_0324(0x77);
    FUN_2529_0014(uStack_4 + iStack_a,iStack_6 * param_3 + iStack_8,DAT_27c4_59f0,DAT_27c4_59f2,
                  param_3 * 0x1e + 0x5c6,0x27c4);
    FUN_2546_0109();
    if ((param_2 == 0x1c) || ((DAT_27c4_5a0c & 2) != 0)) {
      *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0;
      iVar3 = 1;
      break;
    }
    if ((param_2 == 1) || ((DAT_27c4_5a0c & 1) != 0)) {
      FUN_2699_000f(local_28);
      iVar3 = 2;
      break;
    }
    if ((param_2 == 0xe) && (0 < iStack_2a)) {
      iStack_2a = iStack_2a + -1;
      *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0;
      FUN_112a_0006();
    }
    if ((DAT_27c4_5a06 == 0x39) &&
       (uVar2 = FUN_2529_018e(param_3 * 0x1e + 0x5c6,0x27c4), uVar2 < 0x82)) {
      *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0x20;
      iStack_2a = iStack_2a + 1;
      *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0;
      FUN_112a_0006();
    }
    for (iStack_2c = 0; iStack_2c < 0x24; iStack_2c = iStack_2c + 1) {
      if ((((int)*(char *)(iStack_2c + 0x57c) == param_2) && (iStack_2a < 0x1d)) &&
         (uVar2 = FUN_2529_018e(param_3 * 0x1e + 0x5c6,0x27c4), uVar2 < 0x80)) {
        if (iStack_2c < 0x1a) {
          if (((iStack_2c == 0x18) || (iStack_2c == 0x19)) && (DAT_27c4_0564 == 3)) {
            if (iStack_2c == 0x18) {
              *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0x5a;
              iStack_2a = iStack_2a + 1;
            }
            else if (iStack_2c == 0x19) {
              *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0x59;
              iStack_2a = iStack_2a + 1;
            }
          }
          else {
            *(char *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = (char)iStack_2c + 'A';
            iStack_2a = iStack_2a + 1;
          }
        }
        else {
          *(char *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = (char)iStack_2c + '\x16';
          iStack_2a = iStack_2a + 1;
        }
        *(undefined1 *)(param_3 * 0x1e + 0x5c6 + iStack_2a) = 0;
        FUN_112a_0006();
      }
    }
    param_2 = (uint)DAT_27c4_5a06;
  } while (iVar3 == 0);
  FUN_112a_0006(iVar3);
  return;
}

