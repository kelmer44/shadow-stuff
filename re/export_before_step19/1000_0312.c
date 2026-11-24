
void __cdecl16far FUN_1000_0312(void)

{
  uint uVar1;
  uint *in_AX;
  uint uVar2;
  int in_CX;
  undefined2 in_DX;
  uint uVar3;
  uint in_BX;
  uint uVar4;
  
  uVar3 = in_AX[1];
  uVar1 = *in_AX;
  if (in_CX < 0) {
    uVar2 = ~in_BX + 1;
    uVar4 = uVar1 - uVar2;
    if (uVar1 < uVar2) {
      uVar3 = uVar3 - 0x1000;
    }
    *in_AX = uVar4 & 0xf;
    in_AX[1] = uVar3 + (uint)(byte)((~(byte)in_CX + (0xfffe < ~in_BX)) * '\x10') * -0x100 +
               (uVar4 >> 4);
    return;
  }
  if (CARRY2(uVar1,in_BX)) {
    uVar3 = uVar3 + 0x1000;
  }
  *in_AX = uVar1 + in_BX & 0xf;
  in_AX[1] = uVar3 + (uint)(byte)((byte)in_CX << 4) * 0x100 + (uVar1 + in_BX >> 4);
  return;
}

