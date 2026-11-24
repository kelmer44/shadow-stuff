
void __cdecl16far FUN_2004_0190(void)

{
  undefined2 uVar1;
  int iVar2;
  undefined2 in_DX;
  int iVar3;
  undefined1 *puVar4;
  undefined2 uVar5;
  undefined1 *puVar6;
  
  uVar1 = DAT_27c4_59f6;
  DAT_27c4_3d5c = 0;
  iVar2 = 7;
  puVar6 = (undefined1 *)0x0;
  uVar5 = DAT_27c4_59f2;
  do {
    FUN_2546_00e0(uVar5,in_DX);
    FUN_2546_00e0();
    puVar4 = puVar6 + 1;
    iVar3 = 0x23b6;
    do {
      *puVar6 = *puVar6;
      puVar6 = puVar6 + 7;
      iVar3 = iVar3 + -1;
    } while (iVar3 != 0);
    iVar2 = iVar2 + -1;
    in_DX = 0;
    puVar6 = puVar4;
  } while (iVar2 != 0);
  return;
}

