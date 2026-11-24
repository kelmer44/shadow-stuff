
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_236a_004b(void)

{
  code *pcVar1;
  byte bVar2;
  uint uVar3;
  uint uVar4;
  uint in_CX;
  undefined2 in_BX;
  undefined2 unaff_ES;
  undefined2 unaff_SS;
  
  if ((_DAT_0000_0463 & 0xff0) != 0x3b0) {
    in_CX = 0;
    do {
      bVar2 = in(0x3da);
    } while ((bVar2 & 8) == 0);
    do {
      bVar2 = in(0x3da);
      if ((bVar2 & 8) == 0) goto LAB_236a_0082;
    } while ((bVar2 & 1) != 0);
  }
  in_CX = ~in_CX;
LAB_236a_0082:
  _DAT_1fc3_03e4 = 0xffff;
  uVar3 = 0xffff / DAT_27c4_59aa;
  if (DAT_27c4_59aa <= 0xffffU % DAT_27c4_59aa << 1) {
    uVar3 = uVar3 + 1;
  }
  uVar4 = uVar3 - 1;
  if ((int)(uVar3 - 1) < 0) {
    uVar4 = uVar3;
  }
  if (10 < uVar4) {
    uVar4 = 0xb;
  }
  uRam00020150 = (undefined1)uVar4;
  pcVar1 = (code *)swi(0x21);
  _DAT_1fc3_03de = unaff_SS;
  DAT_27c4_5a1a = in_CX;
  (*pcVar1)();
  pcVar1 = (code *)swi(0x21);
  _DAT_1fc3_03e0 = in_BX;
  _DAT_1fc3_03e2 = unaff_ES;
  (*pcVar1)();
  FUN_236a_0031();
  return;
}

