
int __cdecl16far FUN_15ef_0125(void)

{
  uint uVar1;
  int iVar2;
  int iVar3;
  uint uVar4;
  undefined1 local_22;
  undefined1 uStack_21;
  undefined2 uStack_20;
  
  uStack_21 = 0x48;
  uStack_20 = 0xffff;
  FUN_278e_000f(0x21,&local_22);
  iVar3 = 0;
  uVar1 = FUN_1000_0512();
  uVar4 = ((DAT_27c4_5aec >> 4) + 1) * 0x10;
  iVar2 = uVar1 + uVar4;
  iVar3 = FUN_1000_0512(iVar2,iVar3 + (uint)CARRY2(uVar1,uVar4));
  return iVar2 + iVar3;
}

