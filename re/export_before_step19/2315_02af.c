
uint __cdecl16far FUN_2315_02af(void)

{
  code *pcVar1;
  uint uVar2;
  bool bVar3;
  int in_stack_0000000c;
  undefined2 uVar4;
  
  uVar4 = 0x27c4;
  FUN_2315_020e();
  bVar3 = in_stack_0000000c < 0;
  pcVar1 = (code *)swi(0x21);
  uVar2 = (*pcVar1)();
  if (bVar3) {
    FUN_2315_020e();
    return 0;
  }
  FUN_2315_020e(uVar2,uVar4);
  return uVar2 >> 1;
}

