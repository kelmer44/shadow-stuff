
int __cdecl16far FUN_25f6_003d(undefined2 param_1,undefined2 param_2,uint param_3,uint param_4)

{
  byte bVar1;
  int iVar2;
  uint uVar3;
  bool bVar4;
  
  if ((param_3 & 0xc000) == 0) {
    param_3 = param_3 | DAT_27c4_5cb6 & 0xc000;
  }
  if ((param_3 & 0x100) == 0) {
LAB_25f6_00fe:
    bVar4 = false;
  }
  else {
    param_4 = param_4 & DAT_27c4_5cb8;
    if ((param_4 & 0x180) == 0) {
      FUN_25a4_000a(1);
    }
    iVar2 = FUN_26a1_0003(param_1,param_2,0);
    if (iVar2 != -1) {
      if ((param_3 & 0x400) != 0) {
        iVar2 = FUN_25a4_000a(0x50);
        return iVar2;
      }
      goto LAB_25f6_00fe;
    }
    bVar4 = (param_4 & 0x80) == 0;
    if ((param_3 & 0xf0) == 0) {
      iVar2 = FUN_25f6_000a(bVar4,param_1,param_2);
      if (iVar2 < 0) {
        return iVar2;
      }
      goto LAB_25f6_017f;
    }
    iVar2 = FUN_25f6_000a(0,param_1,param_2);
    if (iVar2 < 0) {
      return iVar2;
    }
    FUN_2645_000c(iVar2);
  }
  iVar2 = FUN_2610_000a(param_1,param_2,param_3);
  if (-1 < iVar2) {
    bVar1 = FUN_262a_0004(iVar2,0);
    if ((bVar1 & 0x80) == 0) {
      uVar3 = param_3;
      if ((param_3 & 0x200) != 0) {
        FUN_25f6_0029(iVar2);
      }
    }
    else {
      uVar3 = param_3 | 0x2000;
      if ((param_3 & 0x8000) != 0) {
        FUN_262a_0004(iVar2,1,bVar1 | 0x20,0);
      }
    }
    param_3 = uVar3;
    if ((bVar4) && ((uVar3 & 0xf0) != 0)) {
      FUN_26a1_0003(param_1,param_2,1,1);
    }
  }
LAB_25f6_017f:
  if (-1 < iVar2) {
    if ((param_3 & 0x300) == 0) {
      uVar3 = 0;
    }
    else {
      uVar3 = 0x1000;
    }
    *(uint *)(iVar2 * 2 + 0x5c8e) = uVar3 | param_3 & 0xf8ff;
  }
  return iVar2;
}

