
void __cdecl16far FUN_112a_2788(void)

{
  int iStack_4;
  
  for (iStack_4 = 0; iStack_4 < 0x100; iStack_4 = iStack_4 + 1) {
    if (((undefined2 *)&DAT_27c4_392a)[iStack_4] == 2) {
      ((undefined2 *)&DAT_27c4_392a)[iStack_4] = 1;
    }
  }
  if ((DAT_27c4_055e != -1) && (((undefined2 *)&DAT_27c4_392a)[DAT_27c4_055e] == 1)) {
    ((undefined2 *)&DAT_27c4_392a)[DAT_27c4_055e] = 2;
  }
  return;
}

