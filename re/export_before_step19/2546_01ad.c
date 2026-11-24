
byte __cdecl16far FUN_2546_01ad(byte *param_1,undefined1 param_2,int param_3)

{
  byte *pbVar1;
  byte *pbVar2;
  undefined2 uVar3;
  
  out(0x3c8,param_2);
  uVar3 = (undefined2)((ulong)param_1 >> 0x10);
  pbVar2 = (byte *)param_1;
  do {
    out(0x3c9,*pbVar2 >> 2);
    pbVar1 = pbVar2 + 2;
    out(0x3c9,pbVar2[1] >> 2);
    pbVar2 = pbVar2 + 3;
    out(0x3c9,*pbVar1 >> 2);
    param_3 = param_3 + -1;
  } while (param_3 != 0);
  return *pbVar1 >> 2;
}

