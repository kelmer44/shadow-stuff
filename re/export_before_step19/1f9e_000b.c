
undefined2 __cdecl16far FUN_1f9e_000b(undefined2 param_1,undefined2 param_2)

{
  int iVar1;
  int in_DX;
  undefined2 uVar2;
  
  iVar1 = FUN_25f6_003d(param_1,param_2,1);
  if (iVar1 == -1) {
    DAT_27c4_62ad = 0xff;
    DAT_27c4_62ae = 0;
    DAT_27c4_62af = 0;
    DAT_27c4_62b0 = 0;
    DAT_27c4_62b4 = 0;
    DAT_27c4_62b2 = 0;
    DAT_27c4_62b1 = '\0';
    FUN_2781_000f(0,0x62b7,0x27c4);
    DAT_27c4_62b6 = 0x5c;
    uVar2 = 0;
  }
  else {
    FUN_264b_000c(iVar1,0x62aa,0x27c4,3);
    FUN_264b_000c(iVar1,(undefined1 *)&DAT_27c4_62ad,0x27c4,1);
    FUN_264b_000c(iVar1,(undefined1 *)&DAT_27c4_62ae,0x27c4,1);
    FUN_264b_000c(iVar1,(undefined1 *)&DAT_27c4_62af,0x27c4,1);
    FUN_264b_000c(iVar1,(undefined1 *)&DAT_27c4_62b0,0x27c4,1);
    FUN_264b_000c(iVar1,(undefined1 *)&DAT_27c4_62b1,0x27c4,1);
    if ('\0' < DAT_27c4_62b1) {
      DAT_27c4_62b2 = FUN_25ae_0008((int)DAT_27c4_62b1);
      DAT_27c4_62b4 = in_DX;
      if (DAT_27c4_62b2 == 0 && in_DX == 0) {
        DAT_27c4_62b1 = '\0';
      }
      else {
        FUN_2658_0001(iVar1,DAT_27c4_62b2,in_DX,(int)DAT_27c4_62b1);
      }
    }
    FUN_264b_000c(iVar1,(undefined1 *)&DAT_27c4_62b6,0x27c4,0x50);
    FUN_2642_000b(iVar1);
    uVar2 = 1;
  }
  return uVar2;
}

