
undefined2 __cdecl16far
FUN_279c_0031(undefined4 param_1,undefined2 param_2,undefined2 param_3,undefined2 *param_4)

{
  uint *puVar1;
  uint uVar2;
  undefined2 uVar3;
  undefined2 uVar4;
  code *pcVar5;
  undefined2 *puVar6;
  undefined2 uVar7;
  undefined2 uVar8;
  undefined2 uVar9;
  int iVar10;
  undefined2 *puVar11;
  int unaff_DI;
  undefined2 unaff_SS;
  undefined2 uVar12;
  undefined2 uVar13;
  byte in_CF;
  byte in_PF;
  byte in_AF;
  byte in_ZF;
  byte in_SF;
  byte in_TF;
  byte in_IF;
  byte in_OF;
  byte in_NT;
  undefined4 uVar14;
  
  uVar13 = *param_4;
  uVar3 = ((undefined2 *)param_4)[3];
  uVar12 = (undefined2)((ulong)param_1 >> 0x10);
  iVar10 = (int)param_1;
  uVar9 = *(undefined2 *)(iVar10 + 2);
  uVar8 = *(undefined2 *)(iVar10 + 4);
  uVar4 = *(undefined2 *)(iVar10 + 10);
  uVar12 = *(undefined2 *)(iVar10 + 8);
  pcVar5 = (code *)swi(0x21);
  uVar14 = (*pcVar5)(0x27c4);
  uVar7 = (undefined2)uVar14;
  puVar6 = (undefined2 *)*(undefined4 *)(unaff_DI + 0xe);
  *puVar6 = uVar13;
  ((undefined2 *)puVar6)[3] = uVar3;
  puVar6 = (undefined2 *)*(undefined4 *)(unaff_DI + 10);
  uVar13 = (undefined2)((ulong)puVar6 >> 0x10);
  puVar11 = (undefined2 *)puVar6;
  puVar11[4] = uVar12;
  puVar11[7] = (uint)(in_NT & 1) * 0x4000 | (uint)(in_OF & 1) * 0x800 | (uint)(in_IF & 1) * 0x200 |
               (uint)(in_TF & 1) * 0x100 | (uint)(in_SF & 1) * 0x80 | (uint)(in_ZF & 1) * 0x40 |
               (uint)(in_AF & 1) * 0x10 | (uint)(in_PF & 1) * 4 | (uint)(in_CF & 1);
  puVar11[6] = (uint)(in_NT & 1) * 0x4000 | (uint)(in_OF & 1) * 0x800 | (uint)(in_IF & 1) * 0x200 |
               (uint)(in_TF & 1) * 0x100 | (uint)(in_SF & 1) * 0x80 | (uint)(in_ZF & 1) * 0x40 |
               (uint)(in_AF & 1) * 0x10 | (uint)(in_PF & 1) * 4 | (uint)(in_CF & 1);
  puVar1 = puVar11 + 6;
  *puVar1 = *puVar1 & 1;
  uVar2 = *puVar1;
  puVar11[5] = uVar4;
  puVar11[3] = (int)((ulong)uVar14 >> 0x10);
  puVar11[2] = uVar8;
  puVar11[1] = uVar9;
  *puVar6 = uVar7;
  if (uVar2 != 0) {
    FUN_25a4_000a(uVar7);
  }
  return uVar7;
}

