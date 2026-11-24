
void __cdecl16far FUN_168f_077e(void)

{
  byte bVar1;
  char cVar2;
  byte bVar3;
  undefined2 uVar4;
  byte bVar5;
  char *pcVar6;
  int iVar7;
  undefined2 in_DX;
  undefined2 uVar8;
  undefined2 uVar9;
  undefined4 uStack_1c;
  undefined4 uStack_18;
  byte bStack_13;
  byte *local_12;
  char cStack_c;
  char cStack_a;
  char cStack_6;
  
  uVar9 = 0x168f;
  iVar7 = FUN_168f_055d(0,0,DAT_27c4_4212,DAT_27c4_4214);
  bVar1 = *(byte *)(iVar7 + 1);
  uStack_18 = (char *)0x27c43544;
  uStack_1c = (char *)CONCAT22(in_DX,(char *)(iVar7 + 2));
  bVar5 = bVar1;
  for (bStack_13 = 0; bStack_13 < bVar1; bStack_13 = bStack_13 + 1) {
    uVar8 = (undefined2)((ulong)uStack_1c >> 0x10);
    cVar2 = *uStack_1c;
    iVar7 = *(int *)((char *)uStack_1c + 4);
    uVar4 = *(undefined2 *)((char *)uStack_1c + 6);
    FUN_168f_055d(cVar2,*(uint *)((char *)uStack_1c + 2) & 0x7fff,DAT_27c4_4212,DAT_27c4_4214);
    local_12 = (byte *)FUN_1000_0395(uVar9);
    bVar3 = *local_12;
    uVar9 = 0x1000;
    FUN_1000_0312();
    if (bVar3 / 2 == 0) {
      bVar5 = bVar5 - 1;
    }
    else {
      cStack_c = (char)(iVar7 / 2);
      cStack_6 = (char)(bVar3 / 2);
      pcVar6 = (char *)uStack_18;
      if (cVar2 == '\0') {
        *uStack_18 = cStack_c - cStack_6;
      }
      else {
        *uStack_18 = cStack_c;
      }
      uStack_18 = (char *)CONCAT22(uStack_18._2_2_,(char *)uStack_18 + 1);
      cStack_a = (char)uVar4;
      *uStack_18 = cStack_a + ((*local_12 >> 4 & 3) + 1) * -4;
      pcVar6[2] = cStack_c + cStack_6;
      pcVar6[3] = cStack_a;
      uStack_18 = (char *)CONCAT22(uStack_18._2_2_,pcVar6 + 4);
    }
    uStack_1c = (char *)CONCAT22(uVar8,(char *)uStack_1c + 8);
  }
  DAT_27c4_3542 = bVar5;
  return;
}

