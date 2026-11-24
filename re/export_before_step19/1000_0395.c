
ulong FUN_1000_0395(void)

{
  uint in_AX;
  undefined2 uVar1;
  int in_CX;
  int in_DX;
  uint in_BX;
  
  if (in_CX < 0) {
    uVar1 = FUN_1000_03d2();
    return CONCAT22(in_DX,uVar1);
  }
  if (CARRY2(in_AX,in_BX)) {
    in_DX = in_DX + 0x1000;
  }
  return CONCAT22(CONCAT11((char)((uint)in_DX >> 8) + (char)in_CX * '\x10',(char)in_DX) +
                  (in_AX + in_BX >> 4),in_AX + in_BX) & 0xffff000f;
}

