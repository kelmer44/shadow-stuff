
void __cdecl16near FUN_23dc_02af(void)

{
  byte *pbVar1;
  byte bVar2;
  byte bVar3;
  byte in_CH;
  byte bVar4;
  uint in_DX;
  undefined2 in_BX;
  byte *unaff_SI;
  byte *pbVar5;
  
  pbVar5 = (byte *)0x0;
  while( true ) {
    if ((in_DX & 1) == 0) {
      in_DX = in_DX >> 1;
      bVar4 = in_CH - 1;
      if ((char)bVar4 < '\0') {
        bVar4 = in_CH + 7;
        pbVar1 = unaff_SI;
        unaff_SI = unaff_SI + 1;
        in_DX = in_DX | (uint)*pbVar1 << (bVar4 & 0x1f);
      }
      bVar2 = pbVar5[1];
      bVar3 = pbVar5[2] & 2;
      in_CH = bVar4;
    }
    else {
      in_DX = in_DX >> 1;
      bVar4 = in_CH - 1;
      if ((char)bVar4 < '\0') {
        bVar4 = in_CH + 7;
        pbVar1 = unaff_SI;
        unaff_SI = unaff_SI + 1;
        in_DX = in_DX | (uint)*pbVar1 << (bVar4 & 0x1f);
      }
      bVar2 = *pbVar5;
      bVar3 = pbVar5[2] & 1;
      in_CH = bVar4;
    }
    if (bVar3 != 0) break;
    pbVar5 = pbVar5 + (uint)bVar2 * 3;
  }
  return;
}

