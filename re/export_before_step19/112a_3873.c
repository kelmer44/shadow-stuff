
void __cdecl16far FUN_112a_3873(void)

{
  int iStack_4;
  
  if ((int)((undefined2 *)&DAT_27c4_392a)[DAT_27c4_055e] < 1) {
    if (DAT_27c4_055e < 2) {
      DAT_27c4_055e = -1;
    }
    else {
      for (iStack_4 = DAT_27c4_055e + -1;
          ((int)((undefined2 *)&DAT_27c4_392a)[iStack_4] < 1 && (iStack_4 != -1));
          iStack_4 = iStack_4 + -1) {
      }
      DAT_27c4_055e = iStack_4;
    }
  }
  if (DAT_27c4_392a == 2) {
    FUN_112a_24bd();
    DAT_27c4_392a = 1;
  }
  return;
}

