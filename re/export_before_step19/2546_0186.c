
uint __cdecl16far FUN_2546_0186(undefined1 *param_1,uint param_2,int param_3)

{
  undefined1 *puVar1;
  uint uVar2;
  undefined1 *puVar3;
  undefined2 uVar4;
  
  out(0x3c8,(char)param_2);
  uVar4 = (undefined2)((ulong)param_1 >> 0x10);
  puVar3 = (undefined1 *)param_1;
  do {
    uVar2 = CONCAT11((char)(param_2 >> 8),*puVar3) & 0xff3f;
    out(0x3c9,(char)uVar2);
    puVar1 = puVar3 + 2;
    uVar2 = CONCAT11((char)(uVar2 >> 8),puVar3[1]) & 0xff3f;
    out(0x3c9,(char)uVar2);
    puVar3 = puVar3 + 3;
    param_2 = CONCAT11((char)(uVar2 >> 8),*puVar1) & 0xff3f;
    out(0x3c9,(char)param_2);
    param_3 = param_3 + -1;
  } while (param_3 != 0);
  return param_2;
}

