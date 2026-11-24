
void __cdecl16far FUN_168f_08c6(byte param_1,byte param_2)

{
  undefined4 uStack_a;
  int iStack_6;
  
  iStack_6 = 0;
  uStack_a = (byte *)0x27c434e0;
  while ((iStack_6 < (int)(uint)DAT_27c4_34de && (*uStack_a <= param_1))) {
    iStack_6 = iStack_6 + 1;
    uStack_a = (byte *)CONCAT22(uStack_a._2_2_,(byte *)uStack_a + 2);
  }
  FUN_2699_000f((byte *)uStack_a,uStack_a._2_2_,(byte *)uStack_a + 2,uStack_a._2_2_,
                ((uint)DAT_27c4_34de - iStack_6) * 2);
  *uStack_a = param_1;
  ((byte *)uStack_a)[1] = param_2;
  DAT_27c4_34de = DAT_27c4_34de + 1;
  return;
}

