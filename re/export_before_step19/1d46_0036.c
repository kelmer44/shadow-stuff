
void __cdecl16far FUN_1d46_0036(void)

{
  int iStack_4;
  
  DAT_27c4_2dfe = 0;
  for (iStack_4 = 0; iStack_4 < 0x100; iStack_4 = iStack_4 + 1) {
    if (0 < (int)((undefined2 *)&DAT_27c4_392a)[iStack_4]) {
      DAT_27c4_2dfe = DAT_27c4_2dfe + 1;
    }
    if (((undefined2 *)&DAT_27c4_392a)[iStack_4] == 2) {
      ((undefined2 *)&DAT_27c4_392a)[iStack_4] = 1;
    }
  }
  return;
}

