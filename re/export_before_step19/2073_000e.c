
void __cdecl16far FUN_2073_000e(byte *param_1,undefined1 *param_2,int param_3,int param_4)

{
  byte *pbVar1;
  undefined1 *puVar2;
  byte *pbVar3;
  undefined1 *puVar4;
  undefined2 uVar5;
  undefined2 uVar6;
  
  uVar6 = (undefined2)((ulong)param_1 >> 0x10);
  pbVar3 = (byte *)param_1;
  uVar5 = (undefined2)((ulong)param_2 >> 0x10);
  puVar4 = (undefined1 *)param_2;
  do {
    *puVar4 = (char)((uint)*pbVar3 * param_3 >> 8);
    pbVar1 = pbVar3 + 2;
    puVar2 = puVar4 + 2;
    puVar4[1] = (char)((uint)pbVar3[1] * param_3 >> 8);
    pbVar3 = pbVar3 + 3;
    puVar4 = puVar4 + 3;
    *puVar2 = (char)((uint)*pbVar1 * param_3 >> 8);
    param_4 = param_4 + -1;
  } while (param_4 != 0);
  return;
}

