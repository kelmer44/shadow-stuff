
undefined2 __cdecl16far FUN_168f_2031(uint param_1,int param_2,uint param_3,uint param_4)

{
  uint uVar1;
  uint uVar2;
  uint uVar3;
  uint uVar4;
  
  uVar4 = param_2 - 0xe;
  uVar1 = param_3 - param_1;
  uVar2 = param_4 - uVar4;
  uVar3 = FUN_27af_000a(param_1 - param_3,-(uint)(param_1 < param_3));
  uVar4 = FUN_27af_000a(uVar4 - param_4,-(uint)(uVar4 < param_4));
  if ((uVar1 != 0) || (uVar2 != 0)) {
    if ((0 < (int)uVar2) && ((uVar3 < uVar2 && (2 < uVar4)))) {
      return 3;
    }
    if ((((int)uVar2 < 0) && (-uVar3 != uVar2 && (int)uVar3 <= (int)-uVar2)) && (2 < uVar4)) {
      return 1;
    }
    if (((0 < (int)uVar1) && (uVar4 < uVar1)) && (2 < uVar3)) {
      return 2;
    }
    if ((((int)uVar1 < 0) && (-uVar4 != uVar1 && (int)uVar4 <= (int)-uVar1)) && (2 < uVar3)) {
      return 4;
    }
  }
  return 0;
}

