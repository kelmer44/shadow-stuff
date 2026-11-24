
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_18dd_0c13(void)

{
  int *piVar1;
  byte *pbVar2;
  undefined2 *puVar3;
  byte bVar4;
  int iVar5;
  undefined2 uVar6;
  uint uVar7;
  undefined2 *puVar8;
  undefined2 *puVar9;
  undefined2 uVar10;
  undefined2 uVar11;
  undefined2 uVar12;
  bool bVar13;
  undefined4 uStack_10;
  int iStack_c;
  uint uStack_a;
  int iStack_8;
  
  FUN_18dd_027f();
  FUN_1b34_077c();
  iVar5 = FUN_18dd_025e();
  puVar3 = _DAT_27c4_60a2;
  uVar10 = (undefined2)((ulong)_DAT_27c4_60a2 >> 0x10);
  puVar8 = (undefined2 *)_DAT_27c4_60a2;
  DAT_27c4_60b6 = iVar5;
  puVar8[1] = 0;
  *puVar3 = 0x1c;
  iStack_8 = 0;
  uStack_a = 0;
  if (iVar5 != -1) {
    iStack_8 = DAT_27c4_60a4;
    uStack_a = FUN_168f_0a97(DAT_27c4_2e16 + 3,DAT_27c4_60b6,puVar8 + 0xe,DAT_27c4_60a4);
    iVar5 = iStack_8;
    DAT_27c4_609a = FUN_18dd_1d03(0,DAT_27c4_60a2,DAT_27c4_60a4);
    DAT_27c4_609c = iVar5;
  }
  DAT_27c4_5e58 = FUN_18dd_0242();
  bVar4 = FUN_18dd_022a();
  DAT_27c4_5e5a = (uint)bVar4;
  bVar4 = FUN_18dd_022a();
  DAT_27c4_5e66 = (uint)bVar4;
  uStack_10 = &DAT_27c4_5e9a;
  for (iStack_c = 0; iStack_c < (int)DAT_27c4_5e66; iStack_c = iStack_c + 1) {
    uVar6 = FUN_18dd_025e();
    *uStack_10 = uVar6;
    (puVar8 + (iStack_c + 1) * 2)[1] = iStack_8 + (uint)(0xffe3 < uStack_a);
    puVar8[(iStack_c + 1) * 2] = uStack_a + 0x1c;
    iVar5 = DAT_27c4_60a4;
    uVar7 = FUN_168f_0a97(DAT_27c4_2e16 + 3,*uStack_10,(int)DAT_27c4_60a2 + uStack_a + 0x1c,
                          DAT_27c4_60a4);
    bVar13 = CARRY2(uStack_a,uVar7);
    uStack_a = uStack_a + uVar7;
    iStack_8 = iStack_8 + iVar5 + (uint)bVar13;
    uVar6 = FUN_18dd_1d03(iStack_c + 1,DAT_27c4_60a2,DAT_27c4_60a4);
    uVar11 = (undefined2)((ulong)uStack_10 >> 0x10);
    puVar9 = (undefined2 *)uStack_10;
    puVar9[2] = iVar5;
    puVar9[1] = uVar6;
    uVar12 = (undefined2)((ulong)DAT_27c4_5e86 >> 0x10);
    uVar6 = *(undefined2 *)((int)DAT_27c4_5e86 + 4);
    puVar9[4] = *(undefined2 *)((int)DAT_27c4_5e86 + 6);
    puVar9[3] = uVar6;
    piVar1 = (int *)((int)DAT_27c4_5e86 + 4);
    *piVar1 = *piVar1 + 2;
    uStack_10 = (undefined2 *)CONCAT22(uVar11,puVar9 + 5);
  }
  if (DAT_27c4_60b6 == DAT_27c4_5e9a) {
    DAT_27c4_60b6 = -1;
  }
  DAT_27c4_463c = 0xffff;
  DAT_27c4_3d56 = 0;
  DAT_27c4_3d54 = 1;
  pbVar2 = (byte *)((int)DAT_27c4_5e86 + 9);
  *pbVar2 = *pbVar2 | 0x10;
  DAT_27c4_60c6 = 1;
  FUN_112a_0006();
  FUN_1b34_078e();
  return;
}

