
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_2546_00f9(void)

{
  undefined2 *puVar1;
  ulong uVar2;
  int iVar3;
  undefined2 *puVar4;
  
  uVar2 = (ulong)_DAT_27c4_59f0 >> 0x10;
  puVar4 = (undefined2 *)_DAT_27c4_59f0;
  for (iVar3 = 32000; iVar3 != 0; iVar3 = iVar3 + -1) {
    puVar1 = puVar4;
    puVar4 = puVar4 + 1;
    *puVar1 = 0;
  }
  return;
}

