
void __cdecl16far FUN_112a_04c7(int param_1,undefined1 param_2)

{
  undefined2 uVar1;
  undefined2 uVar2;
  
  uVar1 = 0xc4;
  uVar2 = 0xe;
  FUN_207c_0483(0,0,0,DAT_27c4_5db4,DAT_27c4_5db6,0xc4,0xe);
  FUN_207c_0483(param_1 + 1,0,0,DAT_27c4_5db4,DAT_27c4_5db6);
  if ((int)((undefined2 *)&DAT_27c4_392a)[DAT_27c4_055e] < 1) {
    DAT_27c4_055e = -1;
    while (DAT_27c4_055e == -1) {
      if (0 < DAT_27c4_392a) {
        DAT_27c4_055e = 0;
      }
    }
  }
  if (DAT_27c4_055e != -1) {
    FUN_112a_03a1(DAT_27c4_055e,uVar1,uVar2,param_2,DAT_27c4_5daa,DAT_27c4_5dac);
  }
  return;
}

