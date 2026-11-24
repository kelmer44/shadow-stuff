
void __cdecl16far FUN_168f_1de3(undefined2 *param_1,undefined2 param_2,int param_3)

{
  uint uVar1;
  
  if (param_3 == 0) {
    FUN_168f_1d68(param_2,(undefined2 *)param_1,param_1._2_2_);
  }
  uVar1 = FUN_1cc6_0008(*param_1,((undefined2 *)param_1)[1],((undefined2 *)param_1)[0x12],
                        ((undefined2 *)param_1)[0x13]);
  if (((uVar1 == 3) || (((((undefined2 *)param_1)[0x11] & 8) != 0 && (uVar1 == 1)))) ||
     (((((undefined2 *)param_1)[0x11] & 0x10) != 0 && (uVar1 == 2)))) {
    if ((((undefined2 *)param_1)[0x11] & 4) == 0) {
      FUN_168f_11f2((undefined2 *)param_1,param_1._2_2_);
    }
    else {
      FUN_1cc6_0250(param_2,((undefined2 *)param_1)[0x14],((undefined2 *)param_1)[0x15]);
      ((undefined2 *)param_1)[0x11] = ((undefined2 *)param_1)[0x11] & 0xfffb;
    }
  }
  else if ((((undefined2 *)param_1)[0x11] & 3) == uVar1) {
    ((undefined2 *)param_1)[0x11] = ((undefined2 *)param_1)[0x11] ^ 3;
    FUN_168f_113b((undefined2 *)param_1,param_1._2_2_);
  }
  return;
}

