
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

int __cdecl16far FUN_2529_018e(byte *param_1)

{
  byte *pbVar1;
  undefined2 uVar2;
  uint uVar3;
  char cVar4;
  uint uVar5;
  uint uVar6;
  uint uVar7;
  int iVar8;
  byte *pbVar9;
  
  pbVar9 = (byte *)param_1;
  iVar8 = 0;
  while( true ) {
    pbVar1 = pbVar9;
    pbVar9 = pbVar9 + 1;
    if (*pbVar1 == 0) break;
    uVar2 = *(undefined2 *)((int)_DAT_1fc3_03de + (uint)*pbVar1 * 2);
    cVar4 = (char)uVar2;
    uVar7 = (uint)(cVar4 < '\0');
    uVar5 = CONCAT11(cVar4,(char)((uint)uVar2 >> 8)) << 1 | uVar7;
    uVar3 = (uint)((int)uVar5 < 0);
    uVar6 = uVar5 << 1 | uVar3;
    uVar5 = (uint)((int)uVar6 < 0);
    uVar7 = ((uVar7 << 1 | uVar3) << 1 | uVar5) << 1 | (uint)((int)(uVar6 << 1 | uVar5) < 0);
    if (uVar7 == 0) {
      uVar7 = uRam000200d5;
    }
    iVar8 = iVar8 + uVar7 + iRam000200c5;
  }
  return iVar8;
}

