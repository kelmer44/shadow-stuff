
void __cdecl16far FUN_27a5_0005(byte param_1,undefined4 param_2)

{
  undefined2 uVar1;
  undefined2 uVar2;
  char cVar3;
  undefined4 uVar4;
  undefined2 uVar5;
  undefined2 uVar6;
  int iVar7;
  undefined2 *puVar8;
  undefined2 uVar9;
  undefined2 uVar10;
  byte bVar11;
  byte bVar12;
  byte in_AF;
  byte bVar13;
  byte bVar14;
  byte in_TF;
  byte in_IF;
  byte bVar15;
  byte in_NT;
  undefined4 uVar16;
  undefined2 *puVar17;
  code *pcStack_14;
  undefined2 local_10;
  undefined1 uStack_e;
  undefined1 uStack_d;
  byte bStack_c;
  undefined1 uStack_b;
  undefined2 uStack_a;
  code *pcStack_8;
  undefined1 uStack_6;
  undefined2 uStack_5;
  
  pcStack_14 = (code *)&local_10;
  local_10 = 0x6e8b;
  uStack_e = 0xe2;
  uStack_d = 0xcd;
  bStack_c = param_1;
  bVar11 = param_1 < 0x25;
  bVar15 = SBORROW1(param_1,'%');
  cVar3 = param_1 - 0x25;
  bVar14 = cVar3 < '\0';
  bVar13 = cVar3 == '\0';
  bVar12 = (POPCOUNT(cVar3) & 1U) == 0;
  if (!(bool)bVar11) {
    bVar11 = param_1 < 0x26;
    bVar15 = SBORROW1(param_1,'&');
    cVar3 = param_1 - 0x26;
    bVar14 = cVar3 < '\0';
    bVar13 = cVar3 == '\0';
    bVar12 = (POPCOUNT(cVar3) & 1U) == 0;
    if ((bool)bVar11 || (bool)bVar13) {
      uStack_b = 0x36;
      uStack_a = 0x68f;
      uStack_6 = 0xca;
      uStack_5 = 2;
      pcStack_8 = pcStack_14;
      goto LAB_27a5_0056;
    }
  }
  uStack_b = 0xca;
  uStack_a = 2;
LAB_27a5_0056:
  uVar9 = (undefined2)((ulong)param_2 >> 0x10);
  iVar7 = (int)param_2;
  uVar6 = *(undefined2 *)(iVar7 + 2);
  uVar5 = *(undefined2 *)(iVar7 + 4);
  puVar17 = (undefined2 *)CONCAT22(iVar7,(undefined2 *)*(undefined2 *)(iVar7 + 8));
  uVar1 = *(undefined2 *)(iVar7 + 10);
  uVar2 = *(undefined2 *)(iVar7 + 0x10);
  uVar4 = *(undefined4 *)(iVar7 + 0xc);
  uVar10 = (undefined2)((ulong)uVar4 >> 0x10);
  uVar16 = (*pcStack_14)(0x27a5,(undefined2 *)*(undefined2 *)(iVar7 + 8),iVar7,uVar9,
                         (uint)(in_NT & 1) * 0x4000 | (uint)SBORROW2((int)&stack0xfffe,0x12) * 0x800
                         | (uint)(in_IF & 1) * 0x200 | (uint)(in_TF & 1) * 0x100 |
                         (uint)((int)&pcStack_14 < 0) * 0x80 |
                         (uint)(&stack0x0000 ==
                               (char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0x10) * 0x40 |
                         (uint)(in_AF & 1) * 0x10 |
                         (uint)((POPCOUNT((uint)&pcStack_14 & 0xff) & 1U) == 0) * 4 |
                         (uint)(&stack0xfffe <
                               (char *)s_Turbo_C___Copyright__c__1988_Bor_27c4_0004 + 0xe),0x27c4,
                         &stack0xfffe);
  uVar9 = (undefined2)((ulong)puVar17 >> 0x10);
  puVar8 = (undefined2 *)puVar17;
  *puVar17 = (int)uVar16;
  puVar8[1] = uVar6;
  puVar8[2] = uVar5;
  puVar8[3] = (int)((ulong)uVar16 >> 0x10);
  puVar8[5] = uVar1;
  puVar8[8] = uVar2;
  puVar8[9] = (uint)(in_NT & 1) * 0x4000 | (uint)(bVar15 & 1) * 0x800 | (uint)(in_IF & 1) * 0x200 |
              (uint)(in_TF & 1) * 0x100 | (uint)(bVar14 & 1) * 0x80 | (uint)(bVar13 & 1) * 0x40 |
              (uint)(in_AF & 1) * 0x10 | (uint)(bVar12 & 1) * 4 | (uint)(bVar11 & 1);
  puVar8[4] = &stack0xfffe;
  puVar8[6] = (int)uVar4;
  puVar8[7] = uVar10;
  FUN_27a5_004c();
  return;
}

