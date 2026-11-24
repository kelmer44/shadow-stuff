
/* WARNING: Globals starting with '_' overlap smaller symbols at the same address */

void __cdecl16far FUN_1d54_02f1(void)

{
  undefined4 uVar1;
  int iVar2;
  int *piVar3;
  undefined2 uVar4;
  undefined4 uStack_10;
  int iStack_c;
  int iStack_a;
  int iStack_8;
  
  uStack_10 = (int *)0x27c45ef2;
  FUN_250a_00c2(0x37);
  for (iStack_c = 0; iStack_c < DAT_27c4_5e68; iStack_c = iStack_c + 1) {
    uVar4 = (undefined2)((ulong)uStack_10 >> 0x10);
    piVar3 = (int *)uStack_10;
    iStack_a = *uStack_10;
    iStack_8 = piVar3[1];
    *uStack_10 = *uStack_10 + piVar3[3];
    piVar3[1] = piVar3[1] + piVar3[2];
    piVar3[2] = piVar3[2] + 1;
    iVar2 = FUN_168f_0762(10);
    uVar1 = _DAT_27c4_59f0;
    if (iVar2 + 0x8c < piVar3[1]) {
      _DAT_27c4_59f0 = _DAT_27c4_5e82;
      FUN_250a_000d(*uStack_10,piVar3[1]);
      _DAT_27c4_59f0 = uVar1;
      FUN_1d54_0243(piVar3,uVar4);
      iStack_a = DAT_27c4_5e62;
      iStack_8 = DAT_27c4_5e64;
    }
    iVar2 = FUN_168f_0762(2);
    if (iVar2 == 0) {
      FUN_24d5_000a(*uStack_10,piVar3[1],iStack_a,iStack_8,0x37);
    }
    else {
      FUN_250a_000d(*uStack_10,piVar3[1]);
    }
    uStack_10 = (int *)CONCAT22(uVar4,piVar3 + 4);
  }
  return;
}

