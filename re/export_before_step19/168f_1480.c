
undefined2 __cdecl16far FUN_168f_1480(undefined2 param_1,int param_2)

{
  int iVar1;
  undefined2 uVar2;
  undefined2 local_a [2];
  int local_6;
  
  iVar1 = DAT_27c4_2e5c;
  if (param_2 == -1) {
    DAT_27c4_2df4 = 0xffff;
    uVar2 = 0;
  }
  else {
    DAT_27c4_2dfa = param_2;
    DAT_27c4_2df4 = param_1;
    if ((DAT_27c4_2e5c != 1) && (DAT_27c4_2e5c != 3)) {
      DAT_27c4_2e6d = 4;
      FUN_168f_16ed(uRam0002aaac,local_a);
      if (local_6 == 0x13e) {
        local_6 = 0x13f;
      }
      DAT_27c4_2e6b = 8;
      if (iVar1 == 2) {
        DAT_27c4_2e80 = 0;
        DAT_27c4_2e82 = local_6;
        FUN_1cc6_0250(0,0x13f,DAT_27c4_2e56);
      }
      else {
        DAT_27c4_2e80 = local_a[0];
        DAT_27c4_2e82 = 0x13f;
        FUN_1cc6_0250(0,0,DAT_27c4_2e56);
      }
      DAT_27c4_2e76 = DAT_27c4_2e76 & 0xfffb;
    }
    uVar2 = 1;
  }
  return uVar2;
}

