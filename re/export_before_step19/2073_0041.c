
undefined2 __cdecl16far FUN_2073_0041(undefined1 *param_1,undefined2 param_2,int param_3)

{
  undefined1 *puVar1;
  undefined1 *puVar2;
  
  out(0x3c8,(char)param_2);
  puVar2 = (undefined1 *)param_1;
  param_3 = param_3 * 3;
  while (param_3 != 0) {
    param_3 = param_3 + -1;
    puVar1 = puVar2;
    puVar2 = puVar2 + 1;
    out(*puVar1,0x3c9);
  }
  return param_2;
}

