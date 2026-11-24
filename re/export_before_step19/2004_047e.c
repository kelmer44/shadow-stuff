
void __cdecl16far FUN_2004_047e(int *param_1,byte *param_2)

{
  uint *puVar1;
  uint *puVar2;
  byte *pbVar3;
  byte bVar4;
  uint uVar5;
  int iVar6;
  uint uVar7;
  uint uVar8;
  char cVar9;
  uint uVar10;
  uint *puVar11;
  uint uVar12;
  byte *pbVar13;
  undefined2 uVar14;
  undefined2 uVar15;
  
  uVar15 = (undefined2)((ulong)param_1 >> 0x10);
  uVar14 = (undefined2)((ulong)param_2 >> 0x10);
  pbVar13 = (byte *)param_2;
  puVar11 = (uint *)((int *)param_1 + 1);
  iVar6 = *param_1 + -1;
  do {
    puVar1 = puVar11 + 2;
    puVar2 = puVar11 + 3;
    uVar5 = *puVar11;
    uVar7 = puVar11[1];
    puVar11 = puVar11 + 2;
    uVar10 = *puVar1 - uVar5;
    if (uVar10 != 0) {
      uVar8 = *puVar2 - uVar7;
      uVar5 = uVar7 & 0xff;
      cVar9 = '\x01';
      if ((int)*puVar2 < (int)uVar7) {
        uVar8 = -uVar8;
        cVar9 = -1;
      }
      if ((int)uVar8 < (int)uVar10) {
        uVar12 = uVar10 >> 1;
        uVar7 = uVar10;
        do {
          pbVar3 = pbVar13;
          pbVar13 = pbVar13 + 1;
          *pbVar3 = (byte)uVar5;
          uVar12 = uVar12 + uVar8;
          if ((int)uVar10 <= (int)uVar12) {
            uVar12 = uVar12 - uVar10;
            uVar5 = (uint)(byte)((byte)uVar5 + cVar9);
          }
          uVar7 = uVar7 - 1;
        } while (uVar7 != 0);
      }
      else {
        uVar12 = uVar8 >> 1;
        uVar7 = uVar8;
        do {
          bVar4 = (char)uVar5 + cVar9;
          uVar5 = (uint)bVar4;
          uVar12 = uVar12 + uVar10;
          if ((int)uVar8 <= (int)uVar12) {
            uVar12 = uVar12 - uVar8;
            pbVar3 = pbVar13;
            pbVar13 = pbVar13 + 1;
            *pbVar3 = bVar4;
          }
          uVar7 = uVar7 - 1;
        } while (uVar7 != 0);
      }
    }
    iVar6 = iVar6 + -1;
  } while (iVar6 != 0);
  *pbVar13 = (byte)uVar5;
  return;
}

