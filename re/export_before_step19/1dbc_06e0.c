
/* WARNING: Removing unreachable block (ram,0x0001e3df) */
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1dbc_06e0(int param_1,int param_2)

{
  undefined4 uVar1;
  int iVar2;
  uint uVar3;
  uint uVar4;
  int iVar5;
  int iVar6;
  long lVar7;
  long lVar8;
  long lVar9;
  undefined2 uVar10;
  undefined2 uVar11;
  int iStack_24;
  int iStack_22;
  uint uStack_a;
  int iStack_8;
  uint uStack_6;
  int iStack_4;
  
  uVar1 = _DAT_27c4_59f0;
  _DAT_27c4_59f0 = _DAT_27c4_59f4;
  iVar2 = FUN_168f_0762(0xb4);
  FUN_168f_0762(0xb4);
  for (iStack_24 = 0; iStack_24 < 0x1e; iStack_24 = iStack_24 + 1) {
    for (iStack_22 = 0; iStack_22 < 200; iStack_22 = iStack_22 + 1) {
      iVar6 = iStack_22 >> 0xf;
      uVar11 = 0;
      uVar10 = 200;
      iVar5 = iVar2 + 0x46 >> 0xf;
      uVar3 = FUN_1000_0411(200,0);
      uVar4 = FUN_1000_0411(uVar3,iVar5);
      lVar7 = FUN_1000_0451(uVar3 + uVar4,iVar5 + iVar6 + (uint)CARRY2(uVar3,uVar4),uVar10,uVar11);
      iVar5 = FUN_2768_0001(iStack_22 + -100);
      iVar6 = (iVar5 / 10) * (iVar5 / 10) + iStack_24 * iStack_24;
      iVar5 = FUN_168f_0762(0x14,iVar6);
      iVar6 = iVar6 + iVar5;
      lVar9 = lVar7;
      lVar8 = FUN_1000_0451(iVar6,iVar6 >> 0xf,2,0);
      lVar9 = lVar9 - lVar8;
      if ((lVar9 < 0x10000) && (lVar9 < 0)) {
        lVar9 = 0;
      }
      iStack_8 = (int)((ulong)lVar9 >> 0x10);
      uStack_a = (uint)lVar9;
      lVar9 = FUN_1000_0451(iVar6,iVar6 >> 0xf,2,0);
      lVar9 = lVar9 + lVar7;
      if (0x140 < lVar9) {
        lVar9 = 0x140;
      }
      iStack_4 = (int)((ulong)lVar9 >> 0x10);
      uStack_6 = (uint)lVar9;
      iVar5 = (iStack_4 - iStack_8) - (uint)(uStack_6 < uStack_a);
      if ((-1 < iVar5) && ((0 < iVar5 || (uStack_6 != uStack_a)))) {
        if (param_2 == 0) {
          FUN_24d5_000a(uStack_a,iStack_22,uStack_6,iStack_22,param_1);
        }
        else {
          FUN_24d5_000a(uStack_a,iStack_22,uStack_6,iStack_22,
                        (param_1 + iStack_22) - (iStack_22 / param_2) * param_2);
        }
        FUN_24d5_000a(uStack_a - 2,iStack_22,uStack_a - 1,iStack_22,0x87);
        FUN_24d5_000a(uStack_6 + 1,iStack_22,uStack_6,iStack_22,0x87);
      }
    }
  }
  _DAT_27c4_59f0 = uVar1;
  return;
}

