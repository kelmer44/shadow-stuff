
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16near FUN_256f_00f4(void)

{
  byte *pbVar1;
  undefined1 uVar2;
  ulong uVar3;
  uint in_AX;
  int iVar4;
  int iVar5;
  int in_DX;
  int iVar6;
  byte *pbVar7;
  int unaff_DI;
  undefined1 *puVar8;
  undefined1 *puVar9;
  undefined2 unaff_ES;
  undefined2 unaff_SS;
  
  puVar8 = (undefined1 *)(unaff_DI + *(int *)(in_DX * 2));
  uVar3 = (ulong)uRam0000010c >> 0x10;
  pbVar7 = (byte *)((int)uRam0000010c + (in_AX & 0xff) * 8 + _DAT_1fc3_03db);
  iVar6 = _DAT_1fc3_03dd;
  do {
    pbVar1 = pbVar7;
    pbVar7 = pbVar7 + 1;
    iVar4 = (uint)*pbVar1 << 8;
    iVar5 = 8;
    do {
      puVar9 = puVar8;
      uVar2 = 0;
      if (iVar4 < 0) {
        uVar2 = 0xf;
      }
      iVar4 = CONCAT11((char)((uint)iVar4 >> 8) << 1,uVar2);
      *puVar9 = uVar2;
      iVar5 = iVar5 + -1;
      puVar8 = puVar9 + 1;
    } while (iVar5 != 0);
    puVar8 = puVar9 + 0x139;
    iVar6 = iVar6 + -1;
  } while (iVar6 != 0);
  return;
}

