
uint __cdecl16far FUN_2315_0191(void)

{
  code *pcVar1;
  uint uVar2;
  uint uVar3;
  uint uVar4;
  uint uVar5;
  bool bVar6;
  bool bVar7;
  undefined4 in_stack_0000000c;
  
  uRam00020110 = 0;
  iRam00020112 = 0;
  uVar5 = (uint)((ulong)in_stack_0000000c >> 0x10);
  uVar3 = (uint)in_stack_0000000c;
  while( true ) {
    uVar4 = uVar3 + 0x4480;
    uVar2 = (uint)(uVar3 < 48000);
    bVar7 = uVar5 < uVar2;
    uVar5 = uVar5 - uVar2;
    bVar6 = !bVar7;
    uVar2 = 48000;
    if (!bVar6) {
      uVar4 = 0;
      uVar5 = 0;
      uVar2 = uVar3;
    }
    bVar6 = bVar6 && bVar7;
    pcVar1 = (code *)swi(0x21);
    uVar3 = (*pcVar1)();
    if (bVar6) break;
    bVar7 = CARRY2(uRam00020110,uVar3);
    uRam00020110 = uRam00020110 + uVar3;
    iRam00020112 = iRam00020112 + (uint)bVar7;
    if ((uVar3 != uVar2) || (uVar3 = uVar4, uVar4 == 0 && uVar5 == 0)) {
      return uRam00020110;
    }
  }
  return 0;
}

