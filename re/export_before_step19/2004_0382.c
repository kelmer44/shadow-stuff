
void __cdecl16far FUN_2004_0382(byte *param_1,undefined1 *param_2,int param_3)

{
  byte *pbVar1;
  undefined1 *puVar2;
  int iVar3;
  byte *pbVar4;
  undefined1 *puVar5;
  
  pbVar4 = (byte *)param_1;
  puVar5 = (undefined1 *)param_2;
  iVar3 = 0x2a0;
  do {
    pbVar1 = pbVar4;
    pbVar4 = pbVar4 + 1;
    puVar2 = puVar5;
    puVar5 = puVar5 + 1;
    *puVar2 = (char)((uint)*pbVar1 * param_3 >> 4);
    iVar3 = iVar3 + -1;
  } while (iVar3 != 0);
  return;
}

