
int __cdecl16far FUN_112a_2998(void)

{
  int iVar1;
  undefined2 unaff_SS;
  int local_414 [510];
  int iStack_18;
  int iStack_16;
  int iStack_14;
  int iStack_12;
  int iStack_10;
  int iStack_e;
  uint uStack_c;
  int iStack_a;
  char cStack_7;
  uint uStack_6;
  int iStack_4;
  
  iStack_18 = 0;
  iStack_16 = 0;
  iStack_12 = 10;
  iStack_10 = 0;
  iStack_e = 0;
  iStack_a = 0;
  uStack_c = 0;
  cStack_7 = '\0';
  FUN_112a_001c();
  DAT_27c4_5dae = DAT_27c4_5dae + 1;
  FUN_1062_01a1(0,0x40);
  if (DAT_27c4_5dae == 1) {
    FUN_24cb_000e(DAT_27c4_59f4,DAT_27c4_59f6,DAT_27c4_5e82,DAT_27c4_5e84);
  }
  FUN_1062_01a1(0,0);
  FUN_112a_0006();
  for (iStack_14 = 0; iStack_14 < 0xff; iStack_14 = iStack_14 + 1) {
    if ((DAT_27c4_4210 != 0) && (iStack_14 == DAT_27c4_4210)) {
      DAT_27c4_055e = iStack_14;
      DAT_27c4_4210 = 0;
    }
    if (0 < (int)((undefined2 *)&DAT_27c4_392a)[iStack_14]) {
      local_414[iStack_18 * 2] = ((undefined2 *)&DAT_27c4_392a)[iStack_14];
      local_414[iStack_18 * 2 + 1] = iStack_14;
      if (iStack_14 == DAT_27c4_055e) {
        if (iStack_18 < 5) {
          iStack_e = 0;
        }
        else {
          iStack_e = iStack_18 + -5;
        }
        iStack_10 = iStack_18;
      }
      iStack_18 = iStack_18 + 1;
    }
  }
  if (iStack_18 == 0) {
    FUN_112a_27da(0,local_414);
    FUN_2546_0109();
    do {
    } while (DAT_27c4_5a06 == 0);
    FUN_112a_0006();
    iStack_16 = 0;
  }
  else {
    while (iStack_16 == 0) {
      do {
        if (iStack_18 - iStack_e < 10) {
          iVar1 = iStack_18 - iStack_e;
        }
        else {
          iVar1 = 10;
        }
        iStack_4 = FUN_1f95_000f(DAT_27c4_5a14,DAT_27c4_5a16,0x76c,0x27c4,iVar1 + 2,0xffff);
        if (-1 < iStack_4) {
          iStack_10 = iStack_4 + iStack_e;
        }
        FUN_112a_27da(iStack_18,local_414);
        cStack_7 = cStack_7 + '\x01';
        FUN_2546_0109();
      } while (((DAT_27c4_5a0c == 0) && (DAT_27c4_5a06 == 0)) && (DAT_27c4_5a04 == 0));
      uStack_6 = 0;
      if ((DAT_27c4_5a0c & 1) == 0) {
        if (((DAT_27c4_5a0c & 2) != 0) && (iStack_4 != -1)) {
          if (iStack_4 == -3) {
            if (iStack_10 <= iStack_e) {
              if (iStack_e < 1) goto LAB_112a_2bdf;
              iStack_e = iStack_e + -1;
            }
            iStack_10 = iStack_10 + -1;
          }
          else if (iStack_4 == -2) {
            if ((iStack_12 + -1 <= iStack_10 - iStack_e) || (iStack_18 + -1 <= iStack_10)) {
              if (iStack_18 <= iStack_e + iStack_12) goto LAB_112a_2bdf;
              iStack_e = iStack_e + 1;
            }
            iStack_10 = iStack_10 + 1;
          }
          else if (iStack_4 != -1) {
            uStack_6 = 0x16;
          }
        }
      }
      else {
        uStack_6 = 1;
      }
LAB_112a_2bdf:
      if ((DAT_27c4_5a04 & 2) != 0) {
        if ((iStack_10 - iStack_e < iStack_12 + -1) && (iStack_10 < iStack_18 + -1)) {
          if ((-1 < iStack_4) && (iStack_e + iStack_4 == iStack_10)) {
            DAT_27c4_5a16 =
                 DAT_27c4_5a16 +
                 (*(int *)((iStack_4 + 3) * 10 + 0x76e) - *(int *)((iStack_4 + 2) * 10 + 0x76e));
          }
        }
        else {
          if (iStack_18 <= iStack_e + iStack_12) goto LAB_112a_2c5b;
          iStack_e = iStack_e + 1;
        }
        iStack_10 = iStack_10 + 1;
      }
LAB_112a_2c5b:
      if ((DAT_27c4_5a04 & 1) != 0) {
        if (iStack_e < iStack_10) {
          if ((-1 < iStack_4) && (iStack_e + iStack_4 == iStack_10)) {
            DAT_27c4_5a16 =
                 DAT_27c4_5a16 -
                 (*(int *)((iStack_4 + 3) * 10 + 0x76e) - *(int *)((iStack_4 + 2) * 10 + 0x76e));
          }
        }
        else {
          if (iStack_e < 1) goto LAB_112a_2cc0;
          iStack_e = iStack_e + -1;
        }
        iStack_10 = iStack_10 + -1;
      }
LAB_112a_2cc0:
      if (uStack_6 == 0) {
        uStack_6 = (uint)DAT_27c4_5a06;
      }
      if (uStack_6 == 1) {
        iStack_16 = 2;
      }
      else {
        if (uStack_6 == 0x16) {
          for (iStack_14 = 0; iStack_14 < 0xff; iStack_14 = iStack_14 + 1) {
            if (((undefined2 *)&DAT_27c4_392a)[iStack_14] == 2) {
              ((undefined2 *)&DAT_27c4_392a)[iStack_14] = 1;
            }
          }
          DAT_27c4_055e = local_414[iStack_10 * 2 + 1];
          ((undefined2 *)&DAT_27c4_392a)[DAT_27c4_055e] = 2;
        }
        else {
          if (uStack_6 != 0x1c) goto LAB_112a_2d86;
          for (iStack_14 = 0; iStack_14 < 0xff; iStack_14 = iStack_14 + 1) {
            if (((undefined2 *)&DAT_27c4_392a)[iStack_14] == 2) {
              ((undefined2 *)&DAT_27c4_392a)[iStack_14] = 1;
            }
          }
          DAT_27c4_055e = local_414[iStack_10 * 2 + 1];
        }
        iStack_16 = 1;
      }
LAB_112a_2d86:
      for (; ((DAT_27c4_5a04 & 3) != 0 &&
             ((iStack_a < 6 || ((iStack_a == 6 && (uStack_c < 0x1a80)))))); uStack_c = uStack_c + 1)
      {
        iStack_a = iStack_a + (uint)(0xfffe < uStack_c);
      }
      if ((iStack_a < 7) && ((iStack_a < 6 || (uStack_c < 0x1698)))) {
        FUN_112a_0006();
        iStack_a = 0;
        uStack_c = 0;
      }
      if (DAT_27c4_5a04 == 0) {
        iStack_a = 0;
        uStack_c = 0;
      }
      cStack_7 = cStack_7 + '\x01';
    }
    iStack_16 = 2 - iStack_16;
  }
  if (iStack_16 == 0) {
    FUN_112a_0569(4);
  }
  else {
    FUN_1b34_1547();
  }
  DAT_27c4_5dae = DAT_27c4_5dae + -1;
  return iStack_16;
}

