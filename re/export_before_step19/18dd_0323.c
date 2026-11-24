
undefined2 * __cdecl16far FUN_18dd_0323(int param_1)

{
  undefined2 *puStack_6;
  
  if (param_1 < 1000) {
    puStack_6 = (undefined2 *)(undefined2 *)*(undefined4 *)(param_1 * 4 + 0x3d64);
  }
  else if (param_1 < 2000) {
    puStack_6 = (undefined2 *)((param_1 + -1000) * 2 + 0x3b2a);
  }
  else {
    puStack_6 = (undefined2 *)&DAT_27c4_392a + param_1 + -2000;
  }
  return puStack_6;
}

