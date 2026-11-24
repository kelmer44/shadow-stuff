
void __cdecl16far FUN_1b34_13e5(void)

{
  char *pcVar1;
  char *pcVar2;
  char *pcVar3;
  byte bVar4;
  char cVar5;
  uint uVar6;
  int iVar7;
  undefined2 uVar8;
  undefined2 in_DX;
  undefined2 uVar9;
  undefined2 uVar10;
  undefined4 uStack_1e;
  int iStack_16;
  byte *pbStack_6;
  
  FUN_1b34_035a();
  uVar6 = (uint)DAT_27c4_34de;
  iVar7 = FUN_168f_055d(0,0,DAT_27c4_4212,DAT_27c4_4214);
  uVar9 = in_DX;
  uVar8 = FUN_168f_0528(1,DAT_27c4_4212,DAT_27c4_4214);
  uStack_1e = (char *)CONCAT22(in_DX,(char *)(iVar7 + 2));
  pbStack_6 = (byte *)0x27c434e1;
  for (iStack_16 = 0; iStack_16 < (int)uVar6; iStack_16 = iStack_16 + 1) {
    bVar4 = *pbStack_6;
    pbStack_6 = (byte *)CONCAT22(pbStack_6._2_2_,(byte *)pbStack_6 + 2);
    if ((bVar4 & 0xf0) == 0) {
      FUN_1b34_0f9c(bVar4 & 0xf);
    }
    if ((bVar4 & 0xf0) == 0x10) {
      uVar10 = (undefined2)((ulong)uStack_1e >> 0x10);
      cVar5 = *uStack_1e;
      pcVar1 = (char *)uStack_1e + 2;
      pcVar2 = (char *)uStack_1e + 4;
      pcVar3 = (char *)uStack_1e + 6;
      uStack_1e = (char *)CONCAT22(uVar10,(char *)uStack_1e + 8);
      if (cVar5 == '\x01') {
        FUN_247b_01d6(*(undefined2 *)pcVar1,*(undefined2 *)pcVar2,*(undefined2 *)pcVar3,
                      DAT_27c4_59f0,DAT_27c4_59f2,uVar8,uVar9);
      }
      else {
        FUN_207c_0483(*(undefined2 *)pcVar1,*(undefined2 *)pcVar2,*(undefined2 *)pcVar3,
                      DAT_27c4_4212,DAT_27c4_4214);
      }
    }
  }
  if ((DAT_27c4_3d40 != 0) && (DAT_27c4_2e5c != 1)) {
    FUN_1b34_0f1e();
  }
  return;
}

