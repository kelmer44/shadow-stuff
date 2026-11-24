
void __cdecl16far FUN_1b34_0f9c(int param_1)

{
  undefined2 uVar1;
  undefined4 uVar2;
  long lVar3;
  int iVar4;
  undefined2 uVar5;
  undefined2 uVar6;
  undefined2 uVar7;
  undefined2 uVar8;
  undefined2 *puVar9;
  undefined2 uVar10;
  
  puVar9 = (undefined2 *)&DAT_27c4_2e54 + param_1 * 0x1a;
  uVar10 = 0x27c4;
  uVar5 = *puVar9;
  uVar1 = ((undefined2 *)&DAT_27c4_2e56)[param_1 * 0x1a];
  lVar3 = (ulong)(uint)(int)(char)((undefined1 *)&DAT_27c4_2e5f)[param_1 * 0x34] * 6;
  uVar6 = (undefined2)((ulong)lVar3 >> 0x10);
  uVar2 = *(undefined4 *)((int)lVar3 + 0x3288);
  uVar8 = (undefined2)((ulong)uVar2 >> 0x10);
  uVar7 = (undefined2)uVar2;
  iVar4 = FUN_1b34_0d5c(*(undefined2 *)(param_1 * 0x34 + 0x2e60),uVar7,uVar8,puVar9,0x27c4,uVar7);
  FUN_1b34_033b(puVar9[0x16],*(undefined1 *)(puVar9 + 0x18),puVar9[0x17],
                *(undefined1 *)((int)puVar9 + 0x31));
  if (puVar9[3] == 2) {
    uVar5 = FUN_1b34_0d75(uVar7,uVar8,iVar4 + 2,uVar6,puVar9[7],puVar9[8],uVar5,uVar1,puVar9[9]);
    puVar9[8] = uVar5;
  }
  else {
    if (((param_1 == 0) && (DAT_27c4_3d40 != 0)) && (puVar9[4] == 1)) {
      FUN_1b34_0f1e();
    }
    FUN_207c_0483(*(undefined2 *)(iVar4 + 2 + puVar9[7] * 8),uVar5,uVar1,uVar7,uVar8);
  }
  FUN_1b34_035a();
  return;
}

