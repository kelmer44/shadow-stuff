
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

uint __cdecl16far FUN_112a_0716(void)

{
  int iVar1;
  int iVar2;
  uint in_DX;
  uint uVar3;
  uint uVar4;
  uint uVar5;
  
  uVar4 = 0;
  DAT_27c4_59fa = 0;
  DAT_27c4_59f8 = 0;
  if ((DAT_27c4_05a0 == 1) && (in_DX = _DAT_0000_0410 & 0xc0, in_DX == 0)) {
    uVar4 = 0xffff;
  }
  else {
    for (uVar3 = 0; (int)uVar3 < 10; uVar3 = uVar3 + 1) {
      s_c__infogram_shadow_cd_ctu0_sav_27c4_05a2[0] = (char)DAT_27c4_05a0 + 'A';
      *(char *)(DAT_27c4_05c2 + 0x5a2) = (char)uVar3 + '0';
      iVar1 = FUN_2315_0031(0x5a2,0x27c4,0x3ed);
      if (in_DX == 0 && iVar1 == 0) {
        in_DX = 0;
      }
      else {
        iVar2 = FUN_268b_000e(DAT_27c4_0548,DAT_27c4_054a,uVar3,uVar4,iVar1,in_DX);
        FUN_2315_0191(iVar1,in_DX,uVar3 * 0x1e + 0x5c6,0x27c4,iVar2 + 1,iVar2 + 1 >> 0xf);
        uVar5 = in_DX;
        iVar2 = FUN_268d_0009(uVar3 * 0x1e + 0x5c6,0x27c4,DAT_27c4_0548,DAT_27c4_054a);
        if (iVar2 == 0) {
          in_DX = (uint)((ulong)uVar3 * 0x1e >> 0x10);
          FUN_2315_0191(iVar1,uVar5,(int)((ulong)uVar3 * 0x1e) + 0x5c6,0x27c4,0x1e,0);
          uVar4 = uVar4 | 1;
        }
        else {
          in_DX = (uint)((ulong)uVar3 * 0x1e >> 0x10);
          *(undefined1 *)((int)((ulong)uVar3 * 0x1e) + 0x5c6) = 0;
        }
        FUN_2315_022d(iVar1,uVar5);
      }
    }
  }
  DAT_27c4_59fa = 0x1dbc;
  DAT_27c4_59f8 = 0x490;
  return uVar4;
}

