
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far
FUN_23dc_0318(uint param_1,uint *param_2,undefined2 *param_3,uint param_4,int param_5,
             undefined4 param_6)

{
  uint *puVar1;
  undefined2 *puVar2;
  undefined2 *puVar3;
  undefined1 uVar4;
  uint uVar5;
  int iVar6;
  uint uVar7;
  int in_CX;
  char cVar9;
  byte bVar10;
  int iVar8;
  byte bVar11;
  uint uVar12;
  uint extraout_DX;
  undefined2 *puVar13;
  uint *puVar14;
  undefined2 *puVar15;
  int iVar16;
  int iVar17;
  bool bVar18;
  undefined4 uVar19;
  
  _DAT_1fc3_03f9 = ((uint)param_6 >> 4) + 1 + (int)((ulong)param_6 >> 0x10);
  iVar16 = (int)((ulong)param_3 >> 0x10);
  puVar13 = (undefined2 *)param_3;
  _DAT_1fc3_03f7 = ((uint)puVar13 >> 4) + 1 + iVar16;
  _DAT_1fc3_03e4 = 2;
  DAT_1fc3_03f2 = 6;
  DAT_1fc3_03f3 = 0x3f;
  iVar17 = (int)((ulong)param_2 >> 0x10);
  _DAT_1fc3_03dc = param_1;
  if ((param_1 & 2) != 0) {
    DAT_1fc3_03f2 = 7;
    DAT_1fc3_03f3 = 0x7f;
  }
  if ((param_1 & 4) != 0) {
    _DAT_1fc3_03e4 = 3;
    _DAT_1fc3_03e2 = FUN_23dc_002d();
    _DAT_1fc3_03f9 = in_CX;
  }
  _DAT_1fc3_03e0 = FUN_23dc_002d();
  _DAT_1fc3_03de = FUN_23dc_002d();
  _DAT_1fc3_03ee = 0;
  _DAT_1fc3_03f0 = 0;
  puVar14 = (uint *)param_2 + 1;
  uVar12 = *param_2;
  iVar8 = 0x800;
  _DAT_1fc3_03f9 = in_CX;
  do {
    if (((uint)puVar13 & 0xc000) != 0) {
      uVar5 = (uint)puVar13 >> 4;
      puVar13 = (undefined2 *)((uint)puVar13 & 0xf);
      iVar16 = iVar16 + uVar5;
    }
    if (((uint)puVar14 & 0xc000) != 0) {
      uVar5 = (uint)puVar14 >> 4;
      puVar14 = (uint *)((uint)puVar14 & 0xf);
      iVar17 = iVar17 + uVar5;
    }
    cVar9 = (char)((uint)iVar8 >> 8);
    if ((uVar12 & 1) == 0) {
      bVar10 = (byte)(uVar12 >> 1);
      iVar8 = (uint)(byte)(cVar9 - 1) << 8;
      if (iVar8 < 0) {
        bVar11 = cVar9 + 7;
        iVar8 = CONCAT11(bVar11,bVar11);
        puVar1 = puVar14;
        puVar14 = (uint *)((int)puVar14 + 1);
        bVar10 = bVar10 | (byte)*puVar1 << (bVar11 & 0x1f);
      }
      bVar10 = bVar10 & DAT_1fc3_03f3;
      bVar11 = (char)((uint)iVar8 >> 8) - DAT_1fc3_03f2;
      if ((int)((uint)bVar11 << 8) < 0) {
        bVar11 = bVar11 + 8;
        puVar14 = (uint *)((int)puVar14 + 1);
      }
      iVar6 = FUN_23dc_02af();
      iVar8 = CONCAT11(bVar11,DAT_1fc3_03f2);
      _DAT_1fc3_03e6 = ((uint)bVar10 | iVar6 << (DAT_1fc3_03f2 & 0x1f)) + 1;
      uVar19 = FUN_23dc_02af();
      uVar12 = (uint)((ulong)uVar19 >> 0x10);
      _DAT_1fc3_03e8 = (int)uVar19 + _DAT_1fc3_03e4;
      if (_DAT_1fc3_03e8 == _DAT_1fc3_03e4 + 0x3fU) {
        _DAT_1fc3_03e8 = _DAT_1fc3_03e8 + (uVar12 & 0xff);
        bVar10 = (byte)((uint)iVar8 >> 8);
        uVar12 = uVar12 >> 8;
        iVar8 = CONCAT11(bVar10 - 8,8);
        if ((char)(bVar10 - 8) < '\0') {
          iVar8 = CONCAT11(bVar10,bVar10);
          puVar1 = puVar14;
          puVar14 = (uint *)((int)puVar14 + 1);
          uVar12 = uVar12 | (uint)(byte)*puVar1 << (bVar10 & 0x1f);
        }
      }
      if ((_DAT_1fc3_03f0 == 0) && (_DAT_1fc3_03ee < _DAT_1fc3_03e6)) {
        uVar7 = param_4 - _DAT_1fc3_03ee;
        uVar5 = _DAT_1fc3_03e6 - _DAT_1fc3_03ee;
        if (uVar7 <= _DAT_1fc3_03e6 - _DAT_1fc3_03ee) {
          uVar5 = uVar7;
          _DAT_1fc3_03e8 = uVar7;
        }
        _DAT_1fc3_03e8 = _DAT_1fc3_03e8 - uVar5;
        bVar18 = CARRY2(_DAT_1fc3_03ee,uVar5);
        _DAT_1fc3_03ee = _DAT_1fc3_03ee + uVar5;
        _DAT_1fc3_03f0 = (uint)bVar18;
        for (; uVar5 != 0; uVar5 = uVar5 - 1) {
          puVar2 = puVar13;
          puVar13 = (undefined2 *)((int)puVar13 + 1);
          *(undefined1 *)puVar2 = 0;
        }
      }
      puVar15 = (undefined2 *)((int)puVar13 + (0x10 - (_DAT_1fc3_03e6 & 0xf)));
      iVar6 = (iVar16 + -1) - (_DAT_1fc3_03e6 >> 4);
      if ((_DAT_1fc3_03e8 & 0xc000) != 0) {
        uVar5 = (uint)puVar13 >> 4;
        puVar13 = (undefined2 *)((uint)puVar13 & 0xf);
        iVar16 = iVar16 + uVar5;
        uVar5 = (uint)puVar15 >> 4;
        puVar15 = (undefined2 *)((uint)puVar15 & 0xf);
        iVar6 = iVar6 + uVar5;
      }
      uVar5 = _DAT_1fc3_03e8 >> 1;
      if ((_DAT_1fc3_03e8 & 1) != 0) {
        puVar3 = puVar13;
        puVar13 = (undefined2 *)((int)puVar13 + 1);
        puVar2 = puVar15;
        puVar15 = (undefined2 *)((int)puVar15 + 1);
        *(undefined1 *)puVar3 = *(undefined1 *)puVar2;
      }
      for (; uVar5 != 0; uVar5 = uVar5 - 1) {
        puVar3 = puVar13;
        puVar13 = puVar13 + 1;
        puVar2 = puVar15;
        puVar15 = puVar15 + 1;
        *puVar3 = *puVar2;
      }
      bVar18 = CARRY2(_DAT_1fc3_03ee,_DAT_1fc3_03e8);
      _DAT_1fc3_03ee = _DAT_1fc3_03ee + _DAT_1fc3_03e8;
      _DAT_1fc3_03f0 = _DAT_1fc3_03f0 + bVar18;
    }
    else {
      uVar12 = uVar12 >> 1;
      iVar8 = (uint)(byte)(cVar9 - 1) << 8;
      if (iVar8 < 0) {
        bVar10 = cVar9 + 7;
        iVar8 = CONCAT11(bVar10,bVar10);
        puVar1 = puVar14;
        puVar14 = (uint *)((int)puVar14 + 1);
        uVar12 = uVar12 | (uint)(byte)*puVar1 << (bVar10 & 0x1f);
      }
      if ((_DAT_1fc3_03dc & 4) == 0) {
        bVar18 = 0xfffe < _DAT_1fc3_03ee;
        _DAT_1fc3_03ee = _DAT_1fc3_03ee + 1;
        _DAT_1fc3_03f0 = _DAT_1fc3_03f0 + bVar18;
        puVar2 = puVar13;
        puVar13 = (undefined2 *)((int)puVar13 + 1);
        *(char *)puVar2 = (char)uVar12;
        bVar10 = (byte)((uint)iVar8 >> 8);
        uVar12 = uVar12 >> 8;
        iVar8 = (uint)(byte)(bVar10 - 8) << 8;
        if (iVar8 < 0) {
          iVar8 = CONCAT11(bVar10,bVar10);
          puVar1 = puVar14;
          puVar14 = (uint *)((int)puVar14 + 1);
          uVar12 = uVar12 | (uint)(byte)*puVar1 << (bVar10 & 0x1f);
        }
      }
      else {
        uVar4 = FUN_23dc_02af();
        puVar2 = puVar13;
        puVar13 = (undefined2 *)((int)puVar13 + 1);
        *(undefined1 *)puVar2 = uVar4;
        bVar18 = 0xfffe < _DAT_1fc3_03ee;
        _DAT_1fc3_03ee = _DAT_1fc3_03ee + 1;
        _DAT_1fc3_03f0 = _DAT_1fc3_03f0 + bVar18;
        uVar12 = extraout_DX;
      }
    }
  } while (param_4 != _DAT_1fc3_03ee || param_5 - _DAT_1fc3_03f0 != (uint)(param_4 < _DAT_1fc3_03ee)
          );
  return;
}

