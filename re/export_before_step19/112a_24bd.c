
int __cdecl16far FUN_112a_24bd(void)

{
  int iVar1;
  char cVar2;
  undefined2 uVar3;
  int iVar4;
  int iStack_10;
  int iStack_c;
  int iStack_8;
  
  iStack_10 = 0;
  iStack_8 = -1;
  FUN_112a_001c();
  iVar1 = *(int *)(DAT_27c4_4264 * 2 + 0x3b2a);
  DAT_27c4_5dae = DAT_27c4_5dae + 1;
  FUN_112a_245b(0,iVar1,iVar1);
  uVar3 = DAT_27c4_2e16;
  DAT_27c4_2e16 = 7;
  FUN_1f04_00d9();
  iStack_c = iVar1;
  do {
    if (iStack_10 != 0) {
      FUN_112a_0006();
      FUN_1f04_01d4();
      DAT_27c4_3d50 = 0;
      DAT_27c4_2e16 = uVar3;
      FUN_1f04_00d9();
      if (2 - iStack_10 == 0) {
        FUN_112a_0569(0xb);
      }
      else {
        FUN_1b34_1547();
      }
      DAT_27c4_5dae = DAT_27c4_5dae + -1;
      return 2 - iStack_10;
    }
    FUN_112a_2184(iStack_c,iVar1,0x40);
    FUN_2546_0109();
    do {
      if ((DAT_27c4_0568 == '\x01') || (DAT_27c4_0568 == '\x02')) {
        if (iStack_c != iStack_8) {
          if (iStack_c == 0) {
            FUN_1f04_01d4();
            FUN_112a_001c();
          }
          else {
            FUN_1f04_0428(iStack_c);
          }
        }
        iStack_8 = iStack_c;
        FUN_1f04_0516();
      }
      iVar4 = FUN_1f95_000f(DAT_27c4_5a14,DAT_27c4_5a16,0x848,0x27c4,2,0xffff);
      if (iVar4 == -1) {
        FUN_2282_041b(1,0,0);
      }
      else if (iVar4 == 0) {
        FUN_2282_041b(0,DAT_27c4_00a0,DAT_27c4_00a2);
      }
      else if (iVar4 == 1) {
        FUN_2282_041b(0,DAT_27c4_009c,DAT_27c4_009e);
      }
      FUN_1062_01a1(0,0);
    } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == '\0')) && (DAT_27c4_5a04 == 0));
    cVar2 = '\0';
    if ((DAT_27c4_5a0c & 1) == 0) {
      if (((DAT_27c4_5a0c & 2) != 0) && (iVar4 != -1)) {
        if (iVar4 == 0) {
          if (0 < iStack_c) {
            FUN_112a_001c();
            FUN_112a_245b(1,iStack_c,iVar1);
            FUN_112a_2399(0);
            iStack_c = iStack_c + -1;
            goto LAB_112a_2641;
          }
        }
        else if ((iVar4 == 1) && (iStack_c < iVar1)) {
          FUN_112a_001c();
          FUN_112a_245b(1,iStack_c,iVar1);
          FUN_112a_2399(1);
          iStack_c = iStack_c + 1;
LAB_112a_2641:
          FUN_112a_245b(0,iStack_c,iVar1);
        }
      }
    }
    else {
      cVar2 = '\x01';
    }
    if (cVar2 == '\0') {
      cVar2 = DAT_27c4_5a06;
    }
    if (cVar2 == '\x1c') {
      iStack_10 = 1;
    }
    if (cVar2 == '\x01') {
      iStack_10 = 2;
    }
    if ((DAT_27c4_5a04 & 8) != 0) {
      if (iVar4 == 0) {
        DAT_27c4_5a14 = DAT_27c4_5a14 + 0x72;
      }
      if (iStack_c < iVar1) {
        FUN_112a_001c();
        FUN_112a_245b(1,iStack_c,iVar1);
        FUN_112a_2399(1);
        iStack_c = iStack_c + 1;
        FUN_112a_245b(0,iStack_c,iVar1);
      }
    }
    if ((DAT_27c4_5a04 & 4) != 0) {
      if (iVar4 == 1) {
        DAT_27c4_5a14 = DAT_27c4_5a14 + -0x72;
      }
      if (0 < iStack_c) {
        FUN_112a_001c();
        FUN_112a_245b(1,iStack_c,iVar1);
        FUN_112a_2399(0);
        iStack_c = iStack_c + -1;
        FUN_112a_245b(0,iStack_c,iVar1);
      }
    }
    FUN_112a_0006();
  } while( true );
}

