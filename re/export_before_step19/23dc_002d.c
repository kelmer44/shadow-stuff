
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

undefined2 __cdecl16near FUN_23dc_002d(void)

{
  undefined2 uVar1;
  undefined2 uVar2;
  byte *pbVar3;
  undefined2 uVar4;
  uint uVar5;
  bool bVar6;
  undefined1 *puVar7;
  undefined2 uVar8;
  char cVar9;
  int in_AX;
  undefined2 *puVar10;
  char cVar11;
  byte bVar12;
  uint uVar13;
  byte *unaff_SI;
  byte *pbVar14;
  undefined2 *puVar15;
  int iVar16;
  uint *puVar17;
  
  uVar8 = _DAT_1fc3_03f7;
  pbVar14 = unaff_SI + 1;
  uVar13 = (uint)*unaff_SI;
  iVar16 = 0;
  cVar11 = '\0';
  _DAT_1fc3_03f4 = in_AX;
  do {
    pbVar3 = pbVar14;
    pbVar14 = pbVar14 + 1;
    bVar12 = *pbVar3;
    cVar9 = (bVar12 >> 4) + 1;
    do {
      *(char *)(iVar16 + 3) = (bVar12 & 0xf) + 1;
      *(char *)(iVar16 + 2) = cVar11;
      cVar11 = cVar11 + '\x01';
      iVar16 = iVar16 + 4;
      cVar9 = cVar9 + -1;
    } while (cVar9 != '\0');
    uVar13 = uVar13 - 1;
  } while (-1 < (int)uVar13);
  uVar13 = in_AX - 1U >> 1;
  do {
    bVar6 = true;
    _DAT_1fc3_03ea = (uint)(byte)((char)(in_AX - 1U) - (char)uVar13);
    for (bVar12 = 0; bVar12 <= DAT_1fc3_03ea; bVar12 = bVar12 + 1) {
      puVar10 = (undefined2 *)((uint)bVar12 * 4);
      puVar15 = (undefined2 *)((uVar13 + bVar12) * 4);
      if ((*(byte *)((int)puVar15 + 3) < *(byte *)((int)puVar10 + 3)) ||
         ((*(byte *)((int)puVar10 + 3) == *(byte *)((int)puVar15 + 3) &&
          (*(byte *)(puVar15 + 1) <= *(byte *)(puVar10 + 1))))) {
        uVar4 = puVar10[1];
        LOCK();
        uVar1 = *puVar15;
        *puVar15 = *puVar10;
        UNLOCK();
        LOCK();
        uVar2 = puVar15[1];
        puVar15[1] = uVar4;
        UNLOCK();
        *puVar10 = uVar1;
        puVar10[1] = uVar2;
        bVar6 = false;
      }
    }
  } while ((!bVar6) || (uVar13 = uVar13 >> 1, uVar13 != 0));
  uVar13 = 0;
  iVar16 = 0;
  cVar11 = '\0';
  puVar17 = (uint *)((in_AX + -1) * 4);
  do {
    uVar13 = uVar13 + iVar16;
    if (cVar11 != *(char *)((int)puVar17 + 3)) {
      cVar11 = *(char *)((int)puVar17 + 3);
      iVar16 = 1 << (0x10U - cVar11 & 0x1f);
    }
    *puVar17 = (((((((((((((((uint)((uVar13 & 1) != 0) << 1 | (uint)((uVar13 >> 1 & 1) != 0)) << 1 |
                           (uint)((uVar13 >> 2 & 1) != 0)) << 1 | (uint)((uVar13 >> 3 & 1) != 0)) <<
                          1 | (uint)((uVar13 >> 4 & 1) != 0)) << 1 | (uint)((uVar13 >> 5 & 1) != 0))
                        << 1 | (uint)((uVar13 >> 6 & 1) != 0)) << 1 | (uint)((uVar13 >> 7 & 1) != 0)
                      ) << 1 | (uint)((uVar13 >> 8 & 1) != 0)) << 1 | (uint)((uVar13 >> 9 & 1) != 0)
                    ) << 1 | (uint)((uVar13 >> 10 & 1) != 0)) << 1 |
                  (uint)((uVar13 >> 0xb & 1) != 0)) << 1 | (uint)((uVar13 >> 0xc & 1) != 0)) << 1 |
                (uint)((uVar13 >> 0xd & 1) != 0)) << 1 | (uint)((uVar13 >> 0xe & 1) != 0)) << 1 |
               (uint)((int)uVar13 < 0);
    uVar1 = _DAT_1fc3_03f9;
    puVar17 = puVar17 + -2;
  } while (-1 < (int)puVar17);
  *(undefined1 *)(undefined2 *)&DAT_27c4_0002 = 0;
  *(undefined1 *)0x0 = 0;
  *(undefined1 *)0x1 = 0;
  _DAT_1fc3_03fb = 1;
  puVar17 = (uint *)0x0;
  iVar16 = _DAT_1fc3_03f4;
  do {
    cVar11 = *(char *)((int)puVar17 + 3);
    _DAT_1fc3_03ea = 0;
    uVar13 = *puVar17;
    do {
      pbVar14 = (byte *)(_DAT_1fc3_03ea * 3);
      DAT_1fc3_03f6 = (byte)uVar13;
      uVar5 = uVar13 & 1;
      uVar13 = uVar13 >> 1;
      if (uVar5 == 0) {
        if (pbVar14[1] == 0) {
          pbVar14[1] = (char)_DAT_1fc3_03fb - (char)_DAT_1fc3_03ea;
          _DAT_1fc3_03ec = _DAT_1fc3_03ea;
          _DAT_1fc3_03ea = _DAT_1fc3_03fb;
          puVar7 = (undefined1 *)(_DAT_1fc3_03fb * 3);
          _DAT_1fc3_03fb = _DAT_1fc3_03fb + 1;
          puVar7[2] = 0;
          *puVar7 = 0;
          puVar7[1] = 0;
        }
        else {
          _DAT_1fc3_03ec = _DAT_1fc3_03ea;
          _DAT_1fc3_03ea = pbVar14[1] + _DAT_1fc3_03ea;
        }
      }
      else if (*pbVar14 == 0) {
        *pbVar14 = (char)_DAT_1fc3_03fb - (char)_DAT_1fc3_03ea;
        _DAT_1fc3_03ec = _DAT_1fc3_03ea;
        _DAT_1fc3_03ea = _DAT_1fc3_03fb;
        puVar7 = (undefined1 *)(_DAT_1fc3_03fb * 3);
        _DAT_1fc3_03fb = _DAT_1fc3_03fb + 1;
        puVar7[2] = 0;
        *puVar7 = 0;
        puVar7[1] = 0;
      }
      else {
        _DAT_1fc3_03ec = _DAT_1fc3_03ea;
        _DAT_1fc3_03ea = *pbVar14 + _DAT_1fc3_03ea;
      }
      cVar11 = cVar11 + -1;
    } while (cVar11 != '\0');
    puVar7 = (undefined1 *)(_DAT_1fc3_03ec * 3);
    if ((DAT_1fc3_03f6 & 1) == 0) {
      puVar7[2] = puVar7[2] | 2;
      puVar7[1] = (char)puVar17[1];
    }
    else {
      puVar7[2] = puVar7[2] | 1;
      *puVar7 = (char)puVar17[1];
    }
    puVar17 = puVar17 + 2;
    iVar16 = iVar16 + -1;
  } while (iVar16 != 0);
  return _DAT_1fc3_03f9;
}

