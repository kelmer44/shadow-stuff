
undefined2 __cdecl16far FUN_2315_0031(uint param_1,undefined2 param_2,uint param_3)

{
  code *pcVar1;
  undefined1 uVar2;
  undefined2 uVar3;
  uint uVar4;
  int iVar5;
  undefined2 unaff_SI;
  uint uVar6;
  bool bVar7;
  undefined1 uVar8;
  
  bVar7 = param_3 < 0x3ee;
  if (param_3 == 0x3ee) {
    pcVar1 = (code *)swi(0x21);
    uVar3 = (*pcVar1)();
    if (bVar7) {
      *(undefined2 *)0x59fe = uVar3;
      return 0;
    }
    return uVar3;
  }
  bVar7 = param_3 < 0x4d2;
  if (param_3 == 0x4d2) {
    pcVar1 = (code *)swi(0x21);
    uVar3 = (*pcVar1)();
    if (bVar7) {
      *(undefined2 *)0x59fe = uVar3;
      if (*(int *)&DAT_27c4_59f8 != 0 || *(int *)&DAT_27c4_59fa != 0) goto LAB_2315_00b7;
      return 0;
    }
  }
  else {
    while( true ) {
      pcVar1 = (code *)swi(0x21);
      uVar3 = (*pcVar1)();
      if (!bVar7) break;
      *(undefined2 *)0x59fe = uVar3;
      if (*(int *)&DAT_27c4_59f8 == 0 && *(int *)&DAT_27c4_59fa == 0) {
        return 0;
      }
LAB_2315_00b7:
      uVar8 = 0;
      pcVar1 = (code *)swi(0x21);
      uVar2 = (*pcVar1)();
      *(undefined1 *)0x59fc = uVar2;
      pcVar1 = (code *)swi(0x21);
      (*pcVar1)();
      pcVar1 = (code *)swi(0x21);
      uVar3 = (*pcVar1)();
      if (!(bool)uVar8) {
        return uVar3;
      }
      pcVar1 = (code *)swi(0x11);
      uVar4 = (*pcVar1)();
      uVar2 = 0;
      uVar6 = param_1;
      if ((uVar4 & 0xc0) != 0) {
        pcVar1 = (code *)swi(0x21);
        (*pcVar1)();
        pcVar1 = (code *)swi(0x21);
        uVar3 = (*pcVar1)();
        uVar6 = param_3;
        if (!(bool)uVar2) {
          return uVar3;
        }
      }
      pcVar1 = (code *)swi(0x21);
      (*pcVar1)();
      param_3 = 0x2315;
      iVar5 = (*(code *)*(undefined2 *)&DAT_27c4_59f8)();
      bVar7 = false;
      if (iVar5 == 0) {
        return 0;
      }
    }
  }
  return uVar3;
}

