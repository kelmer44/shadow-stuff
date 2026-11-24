
void __cdecl16far FUN_18dd_1ac4(void)

{
  char *pcVar1;
  char cVar2;
  char cVar3;
  uint uVar4;
  int iStack_e;
  undefined4 uStack_6;
  
  FUN_18dd_027f();
  uVar4 = (uint)DAT_27c4_3542;
  uStack_6 = (char *)CONCAT22(0x27c4,(char *)(uVar4 * 4 + 0x3544));
  cVar2 = FUN_18dd_022a();
  cVar3 = FUN_18dd_022a();
  for (iStack_e = 0; iStack_e < (int)uVar4; iStack_e = iStack_e + 1) {
    pcVar1 = (char *)uStack_6;
    uStack_6 = (char *)CONCAT22(uStack_6._2_2_,(char *)uStack_6 + -4);
    if ((*uStack_6 == cVar2) && (pcVar1[-3] == cVar3)) {
      pcVar1[-2] = *uStack_6;
    }
  }
  return;
}

