
void __cdecl16far FUN_1b34_078e(void)

{
  int iVar1;
  uint uVar2;
  undefined2 *puStack_12;
  int iStack_c;
  int iStack_a;
  uint uStack_8;
  uint uStack_4;
  
  iVar1 = DAT_27c4_5e58;
  if ((DAT_27c4_0568 == '\x01') || (DAT_27c4_0568 == '\0')) {
    iStack_c = DAT_27c4_5e5a;
    uVar2 = (uint)DAT_27c4_2e70;
    uStack_4 = uVar2;
    if (uVar2 == 0x19) {
      uStack_4 = 0x16;
    }
    puStack_12 = (undefined2 *)&DAT_27c4_5e9a;
    for (iStack_a = 0; iStack_a < DAT_27c4_5e66; iStack_a = iStack_a + 1) {
      uStack_8 = uStack_4;
      if (iStack_a == DAT_27c4_3d56) {
        if (uVar2 == 0x19) {
          uStack_8 = DAT_27c4_3d4c;
          DAT_27c4_3d4c = DAT_27c4_3d4c + DAT_27c4_3d4e;
          if (0x19 < (int)DAT_27c4_3d4c) {
            DAT_27c4_3d4c = 0x19;
            DAT_27c4_3d4e = -1;
          }
          if ((int)DAT_27c4_3d4c < 0x16) {
            DAT_27c4_3d4c = 0x16;
            DAT_27c4_3d4e = 1;
          }
        }
        else {
          uStack_8 = uVar2;
          if ((DAT_27c4_3d48 & 1) == 0) {
            uStack_8 = 0x9f;
          }
        }
      }
      FUN_1b34_0483(puStack_12[1],puStack_12[2]);
      FUN_1b34_0563(iVar1 - DAT_27c4_4600,iStack_c - DAT_27c4_4600,
                    iVar1 + DAT_27c4_5eee * 2 + DAT_27c4_4600,iStack_c + DAT_27c4_5ef0);
      iStack_c = FUN_1b34_03c2(puStack_12[1],puStack_12[2],iVar1,iStack_c,uStack_8,1);
      *(int *)(iStack_a * 10 + 0x4368) = iVar1 - DAT_27c4_4600;
      *(int *)(iStack_a * 10 + 0x436a) = (iStack_c - DAT_27c4_5ef0) - DAT_27c4_4600;
      *(int *)(iStack_a * 10 + 0x436c) = iVar1 + DAT_27c4_5eee * 2 + DAT_27c4_4600;
      *(int *)(iStack_a * 10 + 0x436e) = iStack_c + DAT_27c4_4600 + -1;
      *(int *)(iStack_a * 10 + 0x4370) = iStack_a;
      iStack_c = iStack_c + DAT_27c4_45fe;
      puStack_12 = puStack_12 + 5;
    }
  }
  if (DAT_27c4_0568 == '\x02') {
    FUN_1f04_0579();
  }
  return;
}

