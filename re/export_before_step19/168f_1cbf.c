
undefined2 __cdecl16far FUN_168f_1cbf(int *param_1,int *param_2)

{
  uint *puVar1;
  byte bVar2;
  int *piVar3;
  uint *puVar4;
  int iVar5;
  uint uVar6;
  undefined2 in_DX;
  int *piVar7;
  undefined2 uVar8;
  uint uVar9;
  int *unaff_SS;
  int iStack_14;
  uint uStack_12;
  int iStack_10;
  uint uStack_e;
  undefined4 uStack_c;
  int *piStack_8;
  int *piStack_6;
  uint *puStack_4;
  
  uVar8 = (undefined2)((ulong)param_2 >> 0x10);
  piVar7 = (int *)param_2;
  iVar5 = *param_2;
  piStack_8 = (int *)piVar7[1];
  uVar6 = piVar7[4] - 1;
  if (3 < uVar6) {
    uStack_c = (int *)CONCAT22(iVar5,param_1);
    uStack_e = 0x168f;
    iStack_10 = -0x79af;
    uVar8 = FUN_1cc6_0250();
    return uVar8;
  }
  uVar9 = 0x1000;
  switch(uVar6) {
  case 0:
    uVar8 = *(undefined2 *)((int)param_1 * 2 + 0xa40);
    *(undefined2 *)((int)param_1 * 2 + 0xa70) = uVar8;
    if (piVar7 == (int *)0x1) {
      *(undefined2 *)((int)param_1 * 2 + 0xa34) = *(undefined2 *)((int)param_1 * 2 + 0xa64);
      for (iVar5 = 0; iVar5 < 0x18; iVar5 = iVar5 + 2) {
        for (piVar7 = (int *)0x0; (int)piVar7 < 5; piVar7 = (int *)((int)piVar7 + 1)) {
          piStack_8 = (int *)0xd7;
          uStack_c = (int *)CONCAT22(0x78,uVar9);
          uVar9 = 0x247b;
          uStack_e = 0x5088;
          FUN_247b_01b0();
          piStack_8 = (int *)0x0;
          uStack_c = (int *)CONCAT22(iVar5,param_1);
          iStack_10 = 0x247b;
          uStack_12 = 0x509b;
          uStack_e = (uint)piVar7;
          FUN_14ce_0005();
        }
        piStack_8 = (int *)0x13f;
        uStack_c = (int *)(ulong)uVar9;
        uStack_e = 0x50b3;
        FUN_247b_01b0();
        piStack_8 = (int *)0x247b;
        uStack_c = (int *)CONCAT22(0x50ba,(undefined2)uStack_c);
        FUN_14ce_0055();
        piStack_8 = (int *)0x247b;
        uVar9 = 0x2546;
        uStack_c = (int *)CONCAT22(0x50bf,(undefined2)uStack_c);
        FUN_2546_0109();
      }
      for (iVar5 = 5; 0 < iVar5; iVar5 = iVar5 + -1) {
        *(undefined2 *)(iVar5 * 0xc + 0xa34 + (int)param_1 * 2) =
             *(undefined2 *)((iVar5 + -1) * 0xc + 0xa34 + (int)param_1 * 2);
      }
      uVar8 = *(undefined2 *)((int)param_1 * 2 + 0xa64);
      *(undefined2 *)((int)param_1 * 2 + 0xa34) = uVar8;
    }
    return uVar8;
  case 1:
    if ((char)(uVar6 * 2 >> 8) != '\0') {
      piStack_8 = param_1;
      uVar9 = 0x2529;
      uStack_c = (int *)0x100014a6;
      FUN_2529_018e();
    }
    piVar7 = (int *)0x55;
    uStack_c._2_2_ = 0x55;
    uStack_c._0_2_ = 0x55;
    iStack_10 = 0x14e6;
    uStack_e = uVar9;
    piStack_8 = piVar7;
    FUN_24d5_000a();
    piStack_8 = (int *)uStack_c._2_2_;
    uStack_c = (int *)CONCAT22(uStack_c._2_2_,uStack_c._2_2_);
    uStack_e = 0x24d5;
    iStack_10 = 0x14fe;
    FUN_24d5_000a();
    piVar7 = (int *)0x11;
    uStack_c = (int *)0x110011;
    uStack_e = 0x24d5;
    iStack_10 = 0x1516;
    piStack_8 = piVar7;
    FUN_24d5_000a();
    piVar7 = (int *)0x11;
    uStack_c = (int *)0x110011;
    uStack_e = 0x24d5;
    iStack_10 = 0x152e;
    piStack_8 = piVar7;
    FUN_24d5_000a();
    piStack_8 = (int *)0x11;
    uStack_c = (int *)0x120013;
    uStack_e = 0x24d5;
    iStack_10 = 0x154e;
    FUN_24ff_002a();
    piStack_8 = (int *)0x155a;
    FUN_1b34_0324();
    piStack_8 = (int *)DAT_27c4_59f2;
    uStack_c = (int *)CONCAT22(DAT_27c4_59f0,DAT_27c4_59f2 + 0xb);
    uStack_e = DAT_27c4_59f0 + 0xb;
    iStack_10 = 0x1b34;
    uStack_12 = 0x157d;
    FUN_2529_0014();
    piStack_8 = (int *)0x1589;
    FUN_1b34_0324();
    piStack_8 = (int *)DAT_27c4_59f2;
    uStack_c = (int *)CONCAT22(DAT_27c4_59f0,DAT_27c4_59f2 + 10);
    uStack_e = DAT_27c4_59f0 + 10;
    iStack_10 = 0x1b34;
    uStack_12 = 0x15ac;
    FUN_2529_0014();
    uVar8 = FUN_2546_0109();
    for (iVar5 = 0; iVar5 < 5000; iVar5 = iVar5 + 1) {
    }
    return uVar8;
  case 2:
    piStack_8 = (int *)0x0;
    uStack_c = (int *)0x37;
    uStack_e = 0x1000;
    iStack_10 = 0x2912;
    FUN_207c_0483();
    if ((0 < *(int *)(iVar5 + 8)) && (*(int *)(iVar5 + 8) < 8)) {
      if (*(int *)(iVar5 + 0x14) < 0x10) {
        piStack_8 = (int *)0x0;
        uStack_c = (int *)0x47;
        uStack_e = 0x207c;
        iStack_10 = 0x293c;
        FUN_207c_0483();
      }
      else {
        piStack_8 = (int *)0x0;
        uStack_c = (int *)0x48;
        uStack_e = 0x207c;
        iStack_10 = 0x2956;
        FUN_207c_0483();
      }
    }
    if (7 < *(int *)(iVar5 + 8)) {
      if (*(int *)(iVar5 + 0x14) < 0x10) {
        piStack_8 = (int *)0x0;
        uStack_c = (int *)0x49;
        uStack_e = 0x207c;
        iStack_10 = 0x297a;
        FUN_207c_0483();
      }
      else {
        piStack_8 = (int *)0x0;
        uStack_c = (int *)0x4a;
        uStack_e = 0x207c;
        iStack_10 = 0x2994;
        FUN_207c_0483();
      }
    }
    if (*(int *)(iVar5 + 10) == 0) {
      piStack_8 = (int *)*(undefined2 *)(iVar5 + 0x14);
      uStack_c = (int *)0x0;
      uStack_e = 1;
      iStack_10 = 0x207c;
      uStack_12 = 0x29b4;
      FUN_112a_03a1();
    }
    else if (*(int *)(iVar5 + 10) < 7) {
      piStack_8 = (int *)*(undefined2 *)(iVar5 + 0x14);
      uStack_c = (int *)0x0;
      uStack_e = 2;
      iStack_10 = 0x207c;
      uStack_12 = 0x29d6;
      FUN_112a_03a1();
    }
    else {
      piStack_8 = (int *)*(undefined2 *)(iVar5 + 0x14);
      uStack_c = (int *)0x0;
      uStack_e = 3;
      iStack_10 = 0x207c;
      uStack_12 = 0x29f2;
      FUN_112a_03a1();
    }
    piStack_8 = (int *)0x0;
    uStack_c = (int *)(ulong)(DAT_27c4_0568 + 0x4f);
    uStack_e = 0x207c;
    iStack_10 = 0x2a0f;
    uVar8 = FUN_207c_0483();
    if (*(int *)(iVar5 + 0xe) < 5) {
      piStack_8 = (int *)0x0;
      uStack_c = (int *)0x4b;
      uStack_e = 0x207c;
      iStack_10 = 0x2a2d;
      uVar8 = FUN_207c_0483();
    }
    if ((4 < *(int *)(iVar5 + 0xe)) && (*(int *)(iVar5 + 0xe) < 10)) {
      piStack_8 = (int *)0x0;
      uStack_c = (int *)0x4c;
      uStack_e = 0x207c;
      iStack_10 = 0x2a51;
      uVar8 = FUN_207c_0483();
    }
    if (9 < *(int *)(iVar5 + 0xe)) {
      piStack_8 = (int *)0x0;
      uStack_c = (int *)0x4d;
      uStack_e = 0x207c;
      iStack_10 = 0x2a6f;
      uVar8 = FUN_207c_0483();
    }
    return uVar8;
  }
  iStack_10 = *(int *)((uVar6 ^ 0x1b) + 2 + (*(int *)(iVar5 + 0xe) * 4 + 2) * 2);
  puVar1 = &uStack_e;
  piStack_8 = &iStack_10;
  uStack_c = (int *)CONCAT22(unaff_SS[4],0x1000);
  uStack_e = 0x837c;
  FUN_168f_1953();
  iStack_14 = iStack_14 + iStack_10;
  uStack_12 = uStack_12 + uStack_e;
  if ((unaff_SS[0x11] & 3U) != 0) {
    puVar1 = &uStack_12;
    piStack_8 = &iStack_14;
    uStack_c = (int *)CONCAT22(puVar1,unaff_SS);
    uStack_e = 0x1000;
    iStack_10 = -0x7c58;
    FUN_168f_186c();
  }
  piStack_6 = (int *)CONCAT22(puVar1,unaff_SS);
  if (*(char *)((int)unaff_SS + 0x17) != '\b') {
    bVar2 = *(byte *)((int)unaff_SS + 0x15);
    puStack_4 = (uint *)(uint)*(byte *)(unaff_SS + 0xb);
    puVar4 = puStack_4;
    piStack_6 = (int *)(ulong)CONCAT12(*(byte *)(unaff_SS + 0xb),(uint)bVar2);
    piStack_8 = (int *)uStack_12;
    uStack_c = (int *)CONCAT22(iStack_14,param_1);
    uStack_e = 0x1000;
    iStack_10 = -0x7c2b;
    iVar5 = FUN_1cc6_06d0();
    if (iVar5 == 0) {
      *(undefined1 *)(bVar2 + 0x17) = 0;
    }
    else {
      piStack_6 = (int *)CONCAT22(param_1,param_1);
      piVar3 = piStack_6;
      piVar7 = param_1;
      uStack_c = (int *)0x1cc683ee;
      piStack_8 = piVar7;
      iVar5 = FUN_1cc6_0766();
      piStack_6 = piVar3;
      if (iVar5 == 0) {
        return 0;
      }
    }
  }
  *piStack_6 = iStack_14;
  ((int *)piStack_6)[1] = uStack_12;
  return 1;
}

