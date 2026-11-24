
void __cdecl16far FUN_18dd_1f34(void)

{
  byte bVar1;
  undefined1 uVar2;
  char cVar3;
  uint uVar4;
  undefined2 uVar5;
  uint uVar6;
  
  FUN_18dd_00ac((int)*(char *)((int)DAT_27c4_5e86 + 8));
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  uVar4 = (uint)bVar1;
  uVar5 = FUN_18dd_025e();
  bVar1 = FUN_18dd_022a(uVar4,uVar5);
  uVar6 = (uint)bVar1;
  uVar2 = FUN_18dd_022a(uVar4,uVar5,uVar6);
  cVar3 = FUN_168f_0484(DAT_27c4_3d5e,uVar2);
  FUN_168f_0fd9(10,(int)cVar3);
  if (uVar4 != 0xffff) {
    DAT_27c4_307a = 0;
    DAT_27c4_307c = 0xa0;
    DAT_27c4_3078 = ((undefined1 *)&DAT_27c4_2e70)[uVar4 * 0x34];
  }
  DAT_27c4_3d5e = 0;
  FUN_168f_1ef4(10,0,199);
  FUN_18dd_1e18(10,uVar5,uVar6);
  DAT_27c4_3d34 = uVar4;
  DAT_27c4_3d5c = 1;
  return;
}

