
/* WARNING: Control flow encountered bad instruction data */

uint __cdecl16far FUN_112a_0569(int param_1,undefined2 param_2,int param_3)

{
  byte bVar1;
  int iVar2;
  uint uVar3;
  int iVar4;
  uint uVar5;
  int iVar6;
  int iVar7;
  int iVar8;
  uint in_CX;
  uint uVar9;
  undefined2 in_DX;
  undefined2 uVar10;
  int iVar11;
  uint uVar12;
  uint uVar13;
  int iVar14;
  int unaff_SI;
  undefined2 uVar15;
  int unaff_SS;
  bool bVar16;
  uint uStack_2c;
  int iStack_2a;
  int iStack_26;
  byte abStack_24 [12];
  undefined4 uStack_18;
  uint uStack_14;
  undefined1 *puStack_12;
  undefined2 uStack_a;
  undefined1 uStack_8;
  byte bStack_7;
  undefined2 uStack_6;
  int in_stack_0000fffc;
  
  uVar3 = param_1 - 4;
  if (7 < uVar3) {
    return uVar3;
  }
  uVar15 = 0x1000;
  switch(uVar3) {
  case 1:
    return in_CX >> 8 & 0xf;
  case 2:
    if (((int)uVar3 < 0 || uVar3 * 2 == 0) || (CONCAT11(uStack_6._1_1_,(undefined1)uStack_6) < 3)) {
      if ((uStack_a._1_1_ < '\0') &&
         ((-in_stack_0000fffc != CONCAT11(uStack_a._1_1_,(undefined1)uStack_a) &&
           in_stack_0000fffc <= -CONCAT11(uStack_a._1_1_,(undefined1)uStack_a) &&
          (2 < CONCAT11(uStack_6._1_1_,(undefined1)uStack_6))))) {
        uVar3 = 4;
      }
      else {
        uVar3 = 0;
      }
    }
    else {
      uVar3 = 2;
    }
    return uVar3;
  case 3:
    in(in_DX);
    iStack_2a = 0;
    uStack_2c = 0;
    DAT_27c4_420c = 0xffff;
    if (DAT_27c4_3d2a == '\0') {
      DAT_27c4_608a = 0;
      DAT_27c4_4628 = 0;
      FUN_1f04_000b(0,1,2,3);
      iVar11 = 0;
      iVar4 = FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,abStack_24);
      iVar2 = (int)&uStack_a + 1;
      uVar3 = CONCAT11(uStack_8,uStack_a._1_1_);
      uVar5 = uVar3 + 0x1f;
      uVar12 = (uint)bStack_7 + (uint)(0xffe0 < uVar3);
      DAT_27c4_427e = (uint)(abStack_24[0] != 0);
      if ((uVar12 != 0) && ((1 < uVar12 || (uVar3 != 0xffe1)))) {
        if ((uVar12 < 2) && ((uVar12 != 1 || (uVar5 < 0xffe0)))) {
          abStack_24[0] = 2;
        }
        else if ((uVar12 < 3) && ((uVar12 != 2 || (uVar5 < 0xffbf)))) {
          abStack_24[0] = 3;
        }
        else {
          abStack_24[0] = 4;
        }
      }
      bVar1 = abStack_24[0];
      DAT_27c4_629c = (uint)abStack_24[0];
      for (iStack_26 = 0; (iStack_26 < (int)(uint)bVar1 || (iStack_26 == 0));
          iStack_26 = iStack_26 + 1) {
        uVar13 = iStack_2a + (uint)(0x20 < uStack_2c);
        uVar9 = (uVar12 - 1) + (uint)(0x1f < uVar5);
        if ((uVar9 < uVar13) || ((uVar9 <= uVar13 && (uVar3 - 1 <= uStack_2c - 0x21)))) {
          iVar14 = DAT_27c4_5e94;
          iVar11 = FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,DAT_27c4_5e92 + 0x20,DAT_27c4_5e94,
                                 (uVar3 - 1) - uStack_2c,
                                 (((uVar12 - 1) + (uint)(0x1f < uVar5)) - iStack_2a) -
                                 (uint)(uVar3 - 1 < uStack_2c),iVar4,iVar11,iVar2);
          iVar4 = iVar11 + -1;
          iVar14 = iVar14 - (uint)(iVar11 == 0);
        }
        else {
          iVar14 = DAT_27c4_5e94;
          iVar4 = FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,DAT_27c4_5e92 + 0x20,DAT_27c4_5e94,
                                0xffdf,0,iVar4,iVar11,iVar2);
          bVar16 = 0x20 < uStack_2c;
          uStack_2c = uStack_2c - 0x21;
          iStack_2a = iStack_2a + (uint)bVar16;
        }
        FUN_1f04_0047(abStack_24);
        DAT_27c4_3d2a = DAT_27c4_3d2a + '\x01';
        iVar11 = DAT_27c4_4628 + 4;
        iVar6 = DAT_27c4_4628 + 7;
        iVar7 = DAT_27c4_4628 + 6;
        iVar8 = DAT_27c4_4628 + 5;
        DAT_27c4_4628 = iVar11;
        FUN_1f04_000b(iVar11,iVar8,iVar7,iVar6);
        iVar11 = iVar14;
      }
      DAT_27c4_608a = DAT_27c4_3d2a;
    }
    if (DAT_27c4_3d2a == DAT_27c4_608a) {
      FUN_1f04_000b(0,1,2,3);
    }
    FUN_1f8c_0078();
    uVar3 = FUN_1fb1_0036(DAT_27c4_5e92,DAT_27c4_5e94);
    DAT_27c4_3d2a = DAT_27c4_3d2a + -1;
    return uVar3;
  case 4:
                    /* WARNING: Bad instruction - Truncating control flow here */
    halt_baddata();
  case 5:
    uStack_6._0_1_ = 0;
    uStack_6._1_1_ = 0x10;
    uStack_8 = 0x89;
    bStack_7 = 10;
    FUN_26b1_000c();
    uStack_6._0_1_ = 0xb1;
    uStack_6._1_1_ = 0x26;
    uStack_8 = 0x96;
    bStack_7 = 10;
    FUN_26b1_000c();
    uStack_6._0_1_ = 0x11;
    uStack_6._1_1_ = 0xb;
    FUN_1062_005d();
    DAT_27c4_5e14 = 1;
    FUN_239b_0004();
    uStack_6._0_1_ = 0x9b;
    uStack_6._1_1_ = 0x23;
    uStack_8 = 0x28;
    bStack_7 = 0xb;
    iVar2 = FUN_1f9e_000b();
    if (iVar2 == 0) {
      uStack_6._0_1_ = 0x9e;
      uStack_6._1_1_ = 0x1f;
      uStack_8 = 0x39;
      bStack_7 = 0xb;
      FUN_26b1_000c();
      uStack_6._0_1_ = 0x44;
      uStack_6._1_1_ = 0xb;
      FUN_1062_005d();
    }
    FUN_15d7_000f();
    FUN_1062_012b();
    FUN_223e_0427();
    uStack_6._0_1_ = 0x3e;
    uStack_6._1_1_ = 0x22;
    uStack_8 = 0x5e;
    bStack_7 = 0xb;
    FUN_223e_02d3();
    DAT_27c4_5a20 = (uint)(DAT_27c4_0564 != 0);
    FUN_234f_00b3();
    uStack_6._0_1_ = 0x84;
    uStack_6._1_1_ = 0xb;
    uVar3 = FUN_230e_0004();
    DAT_27c4_5a0a = 0;
    if (DAT_27c4_4284 == 0) {
      uVar3 = FUN_2769_001d();
      DAT_27c4_05a0 = uVar3;
    }
    else {
      DAT_27c4_05a0 = 2;
    }
    return uVar3;
  case 6:
    uStack_6._0_1_ = 0;
    uStack_6._1_1_ = 0x10;
    uStack_8 = 0x8f;
    bStack_7 = 0x76;
    DAT_27c4_60a2 = FUN_238f_000a();
    uVar15 = 0;
    uStack_6._0_1_ = 0x8f;
    uStack_6._1_1_ = 0x23;
    uStack_8 = 0xa5;
    bStack_7 = 0x76;
    DAT_27c4_60a4 = in_DX;
    DAT_27c4_60d0 = FUN_238f_000a();
    uVar10 = 0;
    uStack_6._0_1_ = 0x8f;
    uStack_6._1_1_ = 0x23;
    uStack_8 = 0xbb;
    bStack_7 = 0x76;
    DAT_27c4_60d2 = uVar15;
    DAT_27c4_5e5e = FUN_238f_000a();
    uVar15 = 0;
    uStack_6._0_1_ = 0x8f;
    uStack_6._1_1_ = 0x23;
    uStack_8 = 0xd1;
    bStack_7 = 0x76;
    DAT_27c4_5e60 = uVar10;
    DAT_27c4_60c8 = FUN_238f_000a();
    uStack_6._0_1_ = (undefined1)DAT_27c4_5e5e;
    uStack_6._1_1_ = (undefined1)((uint)DAT_27c4_5e5e >> 8);
    uStack_8 = (undefined1)DAT_27c4_5e78;
    bStack_7 = (byte)((uint)DAT_27c4_5e78 >> 8);
    uStack_a._0_1_ = (undefined1)DAT_27c4_5e76;
    uStack_a._1_1_ = (char)((uint)DAT_27c4_5e76 >> 8);
    DAT_27c4_60ca = uVar15;
    FUN_2699_000f();
    DAT_27c4_59fa = 0x1dbc;
    DAT_27c4_59f8 = 0x490;
    FUN_112a_0329();
    FUN_168f_09a9();
    uStack_6._0_1_ = 0x15;
    uStack_6._1_1_ = 0x77;
    FUN_1b34_0324();
    FUN_18dd_1ce6();
    DAT_27c4_2df2 = 0;
    DAT_27c4_2dfa = 0;
    DAT_27c4_2df8 = 0xffff;
    FUN_168f_0f3a();
    FUN_18dd_0154();
    FUN_18dd_0125();
    uStack_6._0_1_ = 0xdd;
    uStack_6._1_1_ = 0x18;
    uStack_8 = 0x48;
    bStack_7 = 0x77;
    FUN_168f_0484();
    uStack_6._0_1_ = 0xdd;
    uStack_6._1_1_ = 0x18;
    uStack_8 = 0x55;
    bStack_7 = 0x77;
    FUN_168f_0fd9();
    uStack_6._0_1_ = 0;
    uStack_6._1_1_ = 0;
    uStack_8 = 0x8f;
    bStack_7 = 0x16;
    uStack_a._0_1_ = 0x68;
    uStack_a._1_1_ = 0x77;
    uVar3 = FUN_168f_1ef4();
    DAT_27c4_2e6e = 99;
    return uVar3;
  case 7:
    if ((char)((char)(uVar3 * 2) + *(char *)(unaff_SI + -0x7ce4)) != '\0') {
      uStack_6._0_1_ = 4;
      uStack_6._1_1_ = 0x8d;
      FUN_1c9c_01f5();
    }
    uStack_6._0_1_ = 8;
    uStack_6._1_1_ = 0x8d;
    FUN_168f_2100();
    uStack_6._0_1_ = 0xd;
    uStack_6._1_1_ = 0x8d;
    uVar3 = FUN_18dd_254d();
    if (DAT_27c4_3d4a == 0) {
      uStack_6._0_1_ = 0x1c;
      uStack_6._1_1_ = 0x8d;
      FUN_1b34_15f4();
      uStack_6._0_1_ = 0x20;
      uStack_6._1_1_ = 0x8d;
      FUN_168f_1438();
      uStack_6._0_1_ = 0x24;
      uStack_6._1_1_ = 0x8d;
      FUN_168f_1e9e();
      uStack_6._0_1_ = 0x28;
      uStack_6._1_1_ = 0x8d;
      FUN_168f_0939();
      uStack_6._0_1_ = 0x2c;
      uStack_6._1_1_ = 0x8d;
      FUN_168f_1f2e();
      uStack_6._0_1_ = 0x34;
      uStack_6._1_1_ = 0x1b;
      uStack_8 = 0x34;
      bStack_7 = 0x8d;
      FUN_1c9c_0130();
      uStack_6._0_1_ = 0x3b;
      uStack_6._1_1_ = 0x8d;
      FUN_1b34_13e5();
      if (DAT_27c4_0568 == '\0') {
        uStack_6._0_1_ = 0x47;
        uStack_6._1_1_ = 0x8d;
        FUN_1b34_0caf();
      }
      if (DAT_27c4_0568 == '\x01') {
        if ((DAT_27c4_3d50 != 0) || (DAT_27c4_3d62 != '\0')) {
          uStack_6._0_1_ = 0x61;
          uStack_6._1_1_ = 0x8d;
          FUN_1b34_0b52();
        }
        if (DAT_27c4_3d54 != 0) {
          uStack_6._0_1_ = 0x6d;
          uStack_6._1_1_ = 0x8d;
          FUN_1b34_0966();
        }
        uStack_6._0_1_ = 0x72;
        uStack_6._1_1_ = 0x8d;
        FUN_1f04_0516();
      }
      if (DAT_27c4_0568 == '\x02') {
        if (DAT_27c4_3d62 != '\0') {
          uStack_6._0_1_ = 0x85;
          uStack_6._1_1_ = 0x8d;
          FUN_1b34_0b52();
        }
        if (DAT_27c4_3d54 != 0) {
          uStack_6._0_1_ = 0x91;
          uStack_6._1_1_ = 0x8d;
          FUN_1b34_0966();
        }
        uStack_6._0_1_ = 0x96;
        uStack_6._1_1_ = 0x8d;
        FUN_1f04_0516();
      }
      if ((*(int *)(DAT_27c4_4278 * 2 + 0x3b2a) < 100) &&
         (*(int *)(DAT_27c4_4276 * 2 + 0x3b2a) == 1)) {
        uStack_6._0_1_ = 0xb5;
        uStack_6._1_1_ = 0x8d;
        FUN_112a_005a();
      }
      uStack_6._0_1_ = 0xba;
      uStack_6._1_1_ = 0x8d;
      FUN_1b34_0003();
      uStack_6._0_1_ = 0xbf;
      uStack_6._1_1_ = 0x8d;
      FUN_1d54_0614();
      if (DAT_27c4_3d4a != 0) {
        DAT_27c4_3d4a = 0;
      }
      uVar3 = 0;
      DAT_27c4_60e4 = 0;
      DAT_27c4_60da = 0;
      DAT_27c4_60e0 = 0;
      DAT_27c4_60e2 = 0;
    }
    return uVar3;
  }
switchD_1000_181e_caseD_0:
  do {
    uVar10 = uVar15;
    iVar2 = 1;
    do {
      while( true ) {
        if (iVar2 != 0) {
          return uStack_14 | 0x400;
        }
        do {
          uStack_18 = (char *)CONCAT22(uStack_18._2_2_,(char *)uStack_18 + 8);
          uStack_14 = uStack_14 + 1;
          if (DAT_27c4_2dfc <= (int)uStack_14) {
            return 0;
          }
        } while (*uStack_18 != param_3);
        uStack_6 = &uStack_6;
        uStack_8 = (undefined1)unaff_SS;
        bStack_7 = (byte)((uint)unaff_SS >> 8);
        uStack_a = &uStack_8;
        puStack_12 = &stack0xfff4;
        uVar15 = 0x168f;
        uStack_18 = (char *)CONCAT22(uVar10,(char *)0xd2a8);
        FUN_168f_16ed();
        uVar10 = uVar15;
        iVar2 = unaff_SS;
        if ((param_3 == 1) || (param_3 == 3)) break;
        if ((((param_3 == 2) && ((int)uStack_a <= unaff_SS)) && (unaff_SS <= (int)uStack_6)) &&
           (unaff_SS <= (int)&uStack_a)) {
          iVar2 = 1;
        }
        if (((param_3 == 4) && ((int)uStack_a <= unaff_SS)) &&
           ((unaff_SS <= (int)uStack_6 && ((int)puStack_12 <= CONCAT11(bStack_7,uStack_8)))))
        goto switchD_1000_181e_caseD_0;
      }
    } while (((int)puStack_12 < unaff_SS) || (CONCAT11(bStack_7,uStack_8) < (int)&uStack_a));
  } while( true );
}

