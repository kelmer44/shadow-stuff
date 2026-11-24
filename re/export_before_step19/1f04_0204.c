
void __cdecl16far FUN_1f04_0204(void)

{
  int iVar1;
  uint uVar2;
  int iVar3;
  int iVar4;
  int iVar5;
  uint uVar6;
  int iVar7;
  uint uVar8;
  uint uVar9;
  int iVar10;
  bool bVar11;
  uint *puVar12;
  uint uStack_2c;
  int iStack_2a;
  int iStack_26;
  byte local_24 [27];
  uint local_9;
  uint uStack_7;
  byte bStack_3;
  
  iStack_2a = 0;
  uStack_2c = 0;
  DAT_27c4_420c = 0xffff;
  if (DAT_27c4_3d2a == '\0') {
    DAT_27c4_608a = 0;
    DAT_27c4_4628 = 0;
    FUN_1f04_000b(0,1,2,3);
    iVar7 = 0;
    iVar1 = FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,local_24);
    puVar12 = &local_9;
    uVar2 = local_9 + 0x1f;
    uVar8 = (uStack_7 & 0xff) + (uint)(0xffe0 < local_9);
    DAT_27c4_427e = (uint)(local_24[0] != 0);
    if ((uVar8 != 0) && ((1 < uVar8 || (local_9 != 0xffe1)))) {
      if ((uVar8 < 2) && ((uVar8 != 1 || (uVar2 < 0xffe0)))) {
        local_24[0] = 2;
      }
      else if ((uVar8 < 3) && ((uVar8 != 2 || (uVar2 < 0xffbf)))) {
        local_24[0] = 3;
      }
      else {
        local_24[0] = 4;
      }
    }
    bStack_3 = local_24[0];
    DAT_27c4_629c = (uint)local_24[0];
    for (iStack_26 = 0; (iStack_26 < (int)(uint)bStack_3 || (iStack_26 == 0));
        iStack_26 = iStack_26 + 1) {
      uVar9 = iStack_2a + (uint)(0x20 < uStack_2c);
      uVar6 = (uVar8 - 1) + (uint)(0x1f < uVar2);
      if ((uVar6 < uVar9) || ((uVar6 <= uVar9 && (local_9 - 1 <= uStack_2c - 0x21)))) {
        iVar10 = DAT_27c4_5e94;
        iVar7 = FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,DAT_27c4_5e92 + 0x20,DAT_27c4_5e94,
                              (local_9 - 1) - uStack_2c,
                              (((uVar8 - 1) + (uint)(0x1f < uVar2)) - iStack_2a) -
                              (uint)(local_9 - 1 < uStack_2c),iVar1,iVar7,puVar12);
        iVar1 = iVar7 + -1;
        iVar10 = iVar10 - (uint)(iVar7 == 0);
      }
      else {
        iVar10 = DAT_27c4_5e94;
        iVar1 = FUN_2315_0191(DAT_27c4_427a,DAT_27c4_427c,DAT_27c4_5e92 + 0x20,DAT_27c4_5e94,0xffdf,
                              0,iVar1,iVar7,puVar12);
        bVar11 = 0x20 < uStack_2c;
        uStack_2c = uStack_2c - 0x21;
        iStack_2a = iStack_2a + (uint)bVar11;
      }
      FUN_1f04_0047(local_24);
      DAT_27c4_3d2a = DAT_27c4_3d2a + '\x01';
      iVar7 = DAT_27c4_4628 + 4;
      iVar3 = DAT_27c4_4628 + 7;
      iVar4 = DAT_27c4_4628 + 6;
      iVar5 = DAT_27c4_4628 + 5;
      DAT_27c4_4628 = iVar7;
      FUN_1f04_000b(iVar7,iVar5,iVar4,iVar3);
      iVar7 = iVar10;
    }
    DAT_27c4_608a = DAT_27c4_3d2a;
  }
  if (DAT_27c4_3d2a == DAT_27c4_608a) {
    FUN_1f04_000b(0,1,2,3);
  }
  FUN_1f8c_0078();
  FUN_1fb1_0036(DAT_27c4_5e92,DAT_27c4_5e94);
  DAT_27c4_3d2a = DAT_27c4_3d2a + -1;
  return;
}

