
void __cdecl16far
FUN_2004_03ab(undefined4 param_1,int param_2,int param_3,int param_4,int param_5,int param_6,
             int param_7)

{
  char *pcVar1;
  int iVar2;
  char *pcVar3;
  undefined2 uVar4;
  
  uVar4 = (undefined2)((ulong)param_1 >> 0x10);
  pcVar3 = (char *)((int)param_1 + 0x2a0);
  iVar2 = 0;
  do {
    *pcVar3 = (char)((uint)((param_5 - param_2) * iVar2) >> 5) + (char)param_2;
    pcVar1 = pcVar3 + 2;
    pcVar3[1] = (char)((uint)((param_6 - param_3) * iVar2) >> 5) + (char)param_3;
    pcVar3 = pcVar3 + 3;
    *pcVar1 = (char)((uint)((param_7 - param_4) * iVar2) >> 5) + (char)param_4;
    iVar2 = iVar2 + 1;
  } while (iVar2 != 0x20);
  return;
}

