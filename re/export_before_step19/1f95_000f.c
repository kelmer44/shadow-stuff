
undefined2 __cdecl16far
FUN_1f95_000f(int param_1,int param_2,undefined4 param_3,int param_4,undefined2 param_5)

{
  int iVar1;
  undefined2 uVar2;
  int iStack_4;
  
  iStack_4 = 0;
  while( true ) {
    if (param_4 <= iStack_4) {
      return param_5;
    }
    uVar2 = (undefined2)((ulong)param_3 >> 0x10);
    iVar1 = (int)param_3;
    if ((((*(int *)(iVar1 + iStack_4 * 10) <= param_1) &&
         (param_1 <= *(int *)(iVar1 + iStack_4 * 10 + 4))) &&
        (*(int *)(iVar1 + iStack_4 * 10 + 2) <= param_2)) &&
       (param_2 <= *(int *)(iVar1 + iStack_4 * 10 + 6))) break;
    iStack_4 = iStack_4 + 1;
  }
  return *(undefined2 *)(iVar1 + iStack_4 * 10 + 8);
}

