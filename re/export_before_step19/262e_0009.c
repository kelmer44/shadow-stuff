
undefined2 __cdecl16far FUN_262e_0009(int *param_1,int param_2,int param_3,int param_4,uint param_5)

{
  undefined2 uVar1;
  int *piVar2;
  int iVar3;
  
  iVar3 = (int)((ulong)param_1 >> 0x10);
  piVar2 = (int *)param_1;
  if ((((int *)piVar2[9] == piVar2) && (param_4 < 3)) && (param_5 < 0x8000)) {
    if ((DAT_27c4_5cbc == 0) && (piVar2 == (int *)0x5b12)) {
      DAT_27c4_5cbc = 1;
    }
    else if ((DAT_27c4_5cba == 0) && (piVar2 == (int *)0x5afe)) {
      DAT_27c4_5cba = 1;
    }
    if (*param_1 != 0) {
      FUN_2615_0055(piVar2,iVar3,0,0,1);
    }
    if ((piVar2[1] & 4U) != 0) {
      FUN_2735_000d(piVar2[4],piVar2[5]);
    }
    piVar2[1] = piVar2[1] & 0xfff3;
    piVar2[3] = 0;
    piVar2[5] = iVar3;
    piVar2[4] = (int)piVar2 + 5;
    piVar2[7] = iVar3;
    piVar2[6] = (int)piVar2 + 5;
    if ((param_4 != 2) && (param_5 != 0)) {
      DAT_27c4_5ae2 = 0x2648;
      DAT_27c4_5ae0 = 2;
      if (param_2 == 0 && param_3 == 0) {
        param_3 = iVar3;
        param_2 = FUN_25ae_0008(param_5);
        if (param_3 == 0 && param_2 == 0) {
          return 0xffff;
        }
        piVar2[1] = piVar2[1] | 4;
      }
      piVar2[7] = param_3;
      piVar2[6] = param_2;
      piVar2[5] = param_3;
      piVar2[4] = param_2;
      piVar2[3] = param_5;
      if (param_4 == 1) {
        piVar2[1] = piVar2[1] | 8;
      }
    }
    uVar1 = 0;
  }
  else {
    uVar1 = 0xffff;
  }
  return uVar1;
}

