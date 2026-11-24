
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_0126(void)

{
  undefined4 *puVar1;
  undefined4 *puVar2;
  int iVar3;
  undefined4 *puVar4;
  undefined4 *puVar5;
  undefined2 uVar6;
  undefined2 uVar7;
  
  puVar5 = (undefined4 *)_DAT_27c4_59f0;
  uVar6 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  puVar4 = (undefined4 *)_DAT_27c4_5e82;
  uVar7 = (undefined2)((ulong)_DAT_27c4_5e82 >> 0x10);
  if (DAT_27c4_5e4a != 1) {
    for (iVar3 = 32000; iVar3 != 0; iVar3 = iVar3 + -1) {
      puVar2 = puVar5;
      puVar5 = (undefined4 *)((int)puVar5 + 2);
      puVar1 = puVar4;
      puVar4 = (undefined4 *)((int)puVar4 + 2);
      *(undefined2 *)puVar2 = *(undefined2 *)puVar1;
    }
    return;
  }
  for (iVar3 = 16000; iVar3 != 0; iVar3 = iVar3 + -1) {
    puVar2 = puVar5;
    puVar5 = puVar5 + 1;
    puVar1 = puVar4;
    puVar4 = puVar4 + 1;
    *puVar2 = *puVar1;
  }
  return;
}

