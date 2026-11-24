
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2546_0109(void)

{
  undefined2 *puVar1;
  undefined2 *puVar2;
  ulong uVar3;
  ulong uVar4;
  int iVar5;
  undefined2 *puVar6;
  undefined2 *puVar7;
  
  (*DAT_27c4_5a22)(0x2546);
  uVar3 = (ulong)_DAT_27c4_59f4 >> 0x10;
  puVar7 = (undefined2 *)_DAT_27c4_59f4;
  uVar4 = (ulong)_DAT_27c4_59f0 >> 0x10;
  puVar6 = (undefined2 *)_DAT_27c4_59f0;
  iVar5 = 32000;
  FUN_2546_00e0();
  for (; iVar5 != 0; iVar5 = iVar5 + -1) {
    puVar2 = puVar7;
    puVar7 = puVar7 + 1;
    puVar1 = puVar6;
    puVar6 = puVar6 + 1;
    *puVar2 = *puVar1;
  }
  (*DAT_27c4_5a26)(0x2546);
  iRam0002d65e = iRam0002d65e + 1;
  return;
}

