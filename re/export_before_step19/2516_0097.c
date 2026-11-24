
void __cdecl16far FUN_2516_0097(uint param_1,undefined4 param_2,int *param_3,uint *param_4)

{
  byte bVar1;
  uint uVar2;
  int iVar3;
  uint uVar4;
  uint uVar5;
  byte *pbVar6;
  int iVar7;
  
  iVar7 = (int)((ulong)param_2 >> 0x10);
  uVar5 = (uint)param_2;
  iVar3 = (param_1 & 0xfff) * 4;
  uVar4 = *(uint *)(iVar3 + uVar5);
  uVar2 = uVar4 + uVar5;
  uVar4 = *(int *)(iVar3 + uVar5 + 2) + (uint)CARRY2(uVar4,uVar5);
  iVar7 = iVar7 + ((((uVar2 >> 1 | (uint)((uVar4 & 1) != 0) << 0xf) >> 1 |
                    (uint)((uVar4 >> 1 & 1) != 0) << 0xf) >> 1 |
                   (uint)((uVar4 >> 2 & 1) != 0) << 0xf) >> 1 | (uint)((uVar4 >> 3 & 1) != 0) << 0xf
                  );
  pbVar6 = (byte *)(uVar2 & 0xf);
  bVar1 = pbVar6[1];
  *param_3 = (uint)*pbVar6 << 4;
  *param_4 = (uint)bVar1;
  return;
}

