
void __cdecl16far FUN_18dd_1c9f(void)

{
  byte bVar1;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  if (bVar1 == 0) {
    DAT_27c4_6098 = 0;
    DAT_27c4_2e28 = 0xf;
    FUN_168f_11f2((undefined2 *)&DAT_27c4_2e54,0x27c4);
  }
  else {
    DAT_27c4_2e28 = DAT_27c4_2e28 | *(uint *)((uint)bVar1 * 2 + 0x4570);
  }
  return;
}

