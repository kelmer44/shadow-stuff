
ulong FUN_1000_03c2(void)

{
  uint in_AX;
  undefined2 uVar1;
  int in_CX;
  int in_DX;
  uint in_BX;
  
  if (in_CX < 0) {
    uVar1 = FUN_1000_03a6();
    return CONCAT22(in_DX,uVar1);
  }
  if (in_AX < in_BX) {
    in_DX = in_DX + -0x1000;
  }
  return CONCAT22(in_DX + (uint)(byte)((char)in_CX << 4) * -0x100 + (in_AX - in_BX >> 4),
                  in_AX - in_BX) & 0xffff000f;
}

