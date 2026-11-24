
undefined2 __cdecl16far FUN_1cc6_0250(int param_1,undefined2 param_2,undefined2 param_3)

{
  uint uVar1;
  undefined2 uVar2;
  int iVar3;
  undefined2 *puVar4;
  undefined4 uStack_8;
  
  puVar4 = (undefined2 *)&DAT_27c4_2e54 + param_1 * 0x1a;
  uStack_8 = (undefined2 *)CONCAT22(0x27c4,puVar4);
  if (((undefined1 *)&DAT_27c4_2e6b)[param_1 * 0x34] != '\b') {
    FUN_1cc6_0034(&param_2);
  }
  uVar1 = FUN_1cc6_0008(*uStack_8,((undefined2 *)&DAT_27c4_2e56)[param_1 * 0x1a],param_2,param_3);
  if (uVar1 == 3) {
    uVar2 = 0;
  }
  else {
    FUN_1cc6_0222(puVar4,0x27c4);
    *(undefined2 *)(param_1 * 0x34 + 0x2e78) = param_2;
    ((undefined2 *)&DAT_27c4_2e7a)[param_1 * 0x1a] = param_3;
    if (uVar1 == 0) {
      if ((((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] & 3) == 0) {
        iVar3 = FUN_168f_0762(2);
        ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] =
             ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] | iVar3 + 1U;
      }
      else {
        ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] =
             ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] ^ 3;
      }
    }
    else {
      ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] =
           ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] & 0xfffc;
      ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] =
           ((undefined2 *)&DAT_27c4_2e76)[param_1 * 0x1a] | uVar1 ^ 3;
    }
    FUN_168f_10b7(puVar4,0x27c4,4);
    FUN_168f_113b(puVar4,0x27c4);
    uVar2 = 1;
  }
  return uVar2;
}

