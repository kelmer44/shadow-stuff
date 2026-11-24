
void __cdecl16far FUN_2004_0415(byte *param_1,undefined1 *param_2,int param_3)

{
  undefined1 *puVar1;
  int iVar2;
  int iVar3;
  uint uVar4;
  byte *pbVar5;
  undefined1 *puVar6;
  undefined2 uVar7;
  undefined2 uVar8;
  
  uVar8 = (undefined2)((ulong)param_1 >> 0x10);
  pbVar5 = (byte *)param_1;
  uVar7 = (undefined2)((ulong)param_2 >> 0x10);
  puVar6 = (undefined1 *)param_2;
  iVar3 = 0x100;
  do {
    uVar4 = (uint)*pbVar5;
    iVar2 = ((int)(((pbVar5[2] + uVar4 + (uint)pbVar5[1] + 100 >> 2) - uVar4) * param_3) >> 4) +
            uVar4;
    *puVar6 = (char)iVar2;
    iVar2 = CONCAT11((char)((uint)iVar2 >> 8),pbVar5[1]) * (0x10 - param_3);
    puVar1 = puVar6 + 2;
    puVar6[1] = (char)(iVar2 >> 4);
    puVar6 = puVar6 + 3;
    *puVar1 = (char)(CONCAT11((char)(iVar2 >> 0xc),pbVar5[2]) * (0x10 - param_3) >> 4);
    pbVar5 = pbVar5 + 3;
    iVar3 = iVar3 + -1;
  } while (iVar3 != 0);
  return;
}

