
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2004_02a9(int param_1,int param_2)

{
  undefined1 uVar1;
  undefined2 *puVar2;
  int iVar3;
  int iVar4;
  undefined1 *puVar5;
  undefined1 *puVar6;
  undefined2 *puVar7;
  undefined2 *puVar8;
  undefined2 uVar9;
  undefined2 unaff_SS;
  undefined2 uVar10;
  
  uVar9 = (undefined2)((ulong)_DAT_27c4_59f4 >> 0x10);
  puVar7 = (undefined2 *)_DAT_27c4_59f4;
  uVar10 = (undefined2)((ulong)_DAT_27c4_59f0 >> 0x10);
  iVar3 = param_1 + -0x35;
  if (param_1 < 0x35) {
    iVar3 = 0;
  }
  if (0xd5 < iVar3) {
    iVar3 = 0xd5;
  }
  iVar4 = param_2 + -0x32;
  if (param_2 < 0x32) {
    iVar4 = 0;
  }
  if (0x85 < iVar4) {
    iVar4 = 0x85;
  }
  puVar5 = (undefined1 *)((int)_DAT_27c4_59f0 + *(int *)(iVar4 * 2) + iVar3);
  iVar3 = 0x42;
  do {
    iVar4 = 0x6a;
    do {
      puVar8 = puVar7;
      puVar6 = puVar5;
      uVar1 = *puVar6;
      *(undefined1 *)puVar8 = uVar1;
      *(undefined2 *)((int)puVar8 + 1) = CONCAT11(uVar1,uVar1);
      iVar4 = iVar4 + -1;
      puVar5 = puVar6 + 1;
      puVar7 = (undefined2 *)((int)puVar8 + 3);
    } while (iVar4 != 0);
    *(undefined2 *)((int)puVar8 + 3) = CONCAT11(uVar1,uVar1);
    iVar4 = 0x6a;
    puVar5 = puVar6 + -0x69;
    puVar7 = (undefined2 *)((int)puVar8 + 5);
    do {
      puVar8 = puVar7;
      puVar6 = puVar5;
      uVar1 = *puVar6;
      *(undefined1 *)puVar8 = uVar1;
      *(undefined2 *)((int)puVar8 + 1) = CONCAT11(uVar1,uVar1);
      iVar4 = iVar4 + -1;
      puVar5 = puVar6 + 1;
      puVar7 = (undefined2 *)((int)puVar8 + 3);
    } while (iVar4 != 0);
    *(undefined2 *)((int)puVar8 + 3) = CONCAT11(uVar1,uVar1);
    iVar4 = 0x6a;
    puVar6 = puVar6 + -0x69;
    puVar7 = (undefined2 *)((int)puVar8 + 5);
    do {
      puVar8 = puVar7;
      puVar5 = puVar6;
      uVar1 = *puVar5;
      *(undefined1 *)puVar8 = uVar1;
      *(undefined2 *)((int)puVar8 + 1) = CONCAT11(uVar1,uVar1);
      iVar4 = iVar4 + -1;
      puVar6 = puVar5 + 1;
      puVar7 = (undefined2 *)((int)puVar8 + 3);
    } while (iVar4 != 0);
    puVar7 = (undefined2 *)((int)puVar8 + 5);
    *(undefined2 *)((int)puVar8 + 3) = CONCAT11(uVar1,uVar1);
    puVar5 = puVar5 + 0xd7;
    iVar3 = iVar3 + -1;
  } while (iVar3 != 0);
  for (iVar3 = 0x140; iVar3 != 0; iVar3 = iVar3 + -1) {
    puVar2 = puVar7;
    puVar7 = puVar7 + 1;
    *puVar2 = 0;
  }
  return;
}

