
int __cdecl16far FUN_168f_0045(int param_1,int param_2)

{
  undefined2 uVar1;
  undefined4 uStack_8;
  int iStack_4;
  
  uStack_8 = (char *)0x27c43286;
  iStack_4 = 0;
  while( true ) {
    if (0x13 < iStack_4) {
      return -1;
    }
    uVar1 = (undefined2)((ulong)uStack_8 >> 0x10);
    if ((*uStack_8 == param_1) && (((char *)uStack_8)[1] == param_2)) break;
    uStack_8 = (char *)CONCAT22(uVar1,(char *)uStack_8 + 6);
    iStack_4 = iStack_4 + 1;
  }
  return iStack_4;
}

