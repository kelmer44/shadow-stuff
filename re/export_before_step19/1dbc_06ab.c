
void __cdecl16far FUN_1dbc_06ab(byte *param_1,int param_2)

{
  byte bVar1;
  int iStack_6;
  
  bVar1 = 5;
  for (iStack_6 = 0; iStack_6 < param_2; iStack_6 = iStack_6 + 1) {
    *param_1 = *param_1 ^ bVar1;
    bVar1 = bVar1 + 5;
    param_1 = (byte *)CONCAT22(param_1._2_2_,(byte *)param_1 + 1);
  }
  return;
}

