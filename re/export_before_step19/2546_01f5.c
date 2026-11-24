
uint __cdecl16far FUN_2546_01f5(uint *param_1,undefined1 param_2,int param_3)

{
  uint *puVar1;
  byte bVar2;
  char cVar3;
  uint uVar4;
  uint *puVar5;
  
  puVar5 = (uint *)param_1;
  out(0x3c8,param_2);
  do {
    puVar1 = puVar5;
    puVar5 = puVar5 + 1;
    uVar4 = *puVar1 & 0xfff;
    out(0x3c9,(char)(uVar4 >> 8) << 2);
    bVar2 = (byte)*puVar1;
    out(0x3c9,((byte)uVar4 & 0xf0) >> 2);
    cVar3 = (bVar2 & 0xf) << 2;
    out(0x3c9,cVar3);
    param_3 = param_3 + -1;
  } while (param_3 != 0);
  return CONCAT11(bVar2,cVar3) & 0xfff;
}

