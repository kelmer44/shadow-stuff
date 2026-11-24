
void __cdecl16far
FUN_24d0_0008(undefined4 param_1,int param_2,int param_3,undefined4 param_4,int param_5,int param_6,
             uint param_7,int param_8)

{
  undefined2 *puVar1;
  undefined2 *puVar2;
  uint uVar3;
  undefined2 *puVar4;
  undefined2 *puVar5;
  undefined2 uVar6;
  undefined2 unaff_SS;
  undefined2 uVar7;
  
  uVar7 = (undefined2)((ulong)param_1 >> 0x10);
  uVar6 = (undefined2)((ulong)param_4 >> 0x10);
  puVar4 = (undefined2 *)((int)param_1 + *(int *)(param_3 << 1) + param_2);
  puVar5 = (undefined2 *)((int)param_4 + *(int *)(param_6 << 1) + param_5);
  do {
    for (uVar3 = param_7 >> 1 & 0xff; uVar3 != 0; uVar3 = uVar3 - 1) {
      puVar2 = puVar5;
      puVar5 = puVar5 + 1;
      puVar1 = puVar4;
      puVar4 = puVar4 + 1;
      *puVar2 = *puVar1;
    }
    for (uVar3 = param_7 & 1; uVar3 != 0; uVar3 = uVar3 - 1) {
      puVar2 = puVar5;
      puVar5 = (undefined2 *)((int)puVar5 + 1);
      puVar1 = puVar4;
      puVar4 = (undefined2 *)((int)puVar4 + 1);
      *(undefined1 *)puVar2 = *(undefined1 *)puVar1;
    }
    puVar4 = (undefined2 *)((int)puVar4 + (0x140 - param_7));
    puVar5 = (undefined2 *)((int)puVar5 + (0x140 - param_7));
    param_8 = param_8 + -1;
  } while (param_8 != 0);
  return;
}

