
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2529_0014(int param_1,undefined2 param_2,undefined4 param_3,byte *param_4)

{
  int *piVar1;
  byte *pbVar2;
  undefined2 uVar3;
  byte bVar4;
  byte bVar5;
  char cVar6;
  byte bVar7;
  byte bVar8;
  int iVar9;
  int *piVar10;
  byte *pbVar11;
  byte *pbVar12;
  undefined1 *puVar13;
  undefined2 unaff_SS;
  undefined2 uVar14;
  bool bVar15;
  
  _DAT_1fc3_03e2 = param_1;
  uRam0002007f = param_2;
  pbVar11 = (byte *)param_4;
  while( true ) {
    pbVar2 = pbVar11;
    pbVar11 = pbVar11 + 1;
    if (*pbVar2 == 0) break;
    uVar14 = (undefined2)((ulong)_DAT_1fc3_03de >> 0x10);
    uVar3 = *(undefined2 *)((uint)*pbVar2 * 2 + (int)_DAT_1fc3_03de);
    bVar5 = (byte)((uint)uVar3 >> 8);
    bVar4 = (byte)uVar3;
    bVar7 = bVar4 >> 4;
    if (bVar7 == 0) {
      _DAT_1fc3_03e2 = _DAT_1fc3_03e2 + 2;
    }
    else {
      pbVar12 = (byte *)(_DAT_1fc3_03dc + ((CONCAT11(bVar4,bVar5) & 0xfff) >> 3));
      FUN_2004_0059 = *(code *)((bVar5 & 7) + 4);
      piVar10 = (int *)0x2468;
      iRam00020096 = _DAT_1fc3_03e2;
      cVar6 = '\0';
      do {
        piVar1 = piVar10;
        piVar10 = piVar10 + 1;
        puVar13 = (undefined1 *)(*piVar1 + 0x1234);
        bVar8 = 0x80;
        bVar4 = *pbVar12;
        iVar9 = 0;
        bVar5 = bVar7;
        do {
          if ((bVar8 & bVar4) != 0) {
            *puVar13 = 0x12;
          }
          puVar13 = puVar13 + 1;
          bVar15 = (bool)(bVar8 & 1);
          bVar8 = bVar8 >> 1 | bVar15 << 7;
          if (bVar15) {
            iVar9 = iVar9 + 1;
            bVar4 = pbVar12[iVar9];
          }
          bVar5 = bVar5 - 1;
        } while (bVar5 != 0);
        pbVar12 = pbVar12 + 0x1234;
        cVar6 = cVar6 + -1;
      } while (cVar6 != '\0');
      _DAT_1fc3_03e2 = _DAT_1fc3_03e2 + (uint)bVar7;
    }
    _DAT_1fc3_03e2 = _DAT_1fc3_03e2 + 1;
  }
  return;
}

