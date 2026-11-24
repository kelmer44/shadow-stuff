
void __cdecl16far FUN_2073_0061(byte *param_1)

{
  byte *pbVar1;
  byte *pbVar2;
  int iVar3;
  byte *pbVar4;
  byte *pbVar5;
  undefined2 uVar6;
  
  uVar6 = (undefined2)((ulong)param_1 >> 0x10);
  pbVar4 = (byte *)param_1;
  iVar3 = 0x100;
  pbVar5 = pbVar4;
  do {
    *pbVar5 = *pbVar4 >> 2;
    pbVar1 = pbVar4 + 2;
    pbVar2 = pbVar5 + 2;
    pbVar5[1] = pbVar4[1] >> 2;
    pbVar4 = pbVar4 + 3;
    pbVar5 = pbVar5 + 3;
    *pbVar2 = *pbVar1 >> 2;
    iVar3 = iVar3 + -1;
  } while (iVar3 != 0);
  return;
}

