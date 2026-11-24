
void __cdecl16far FUN_168f_0fd9(int param_1,undefined1 param_2)

{
  int iVar1;
  undefined2 *puVar2;
  
  iVar1 = param_1 * 0x34;
  puVar2 = (undefined2 *)&DAT_27c4_2e54 + param_1 * 0x1a;
  FUN_2695_000a(puVar2,0x27c4,0x34,0);
  *(undefined2 *)(iVar1 + 0x2e58) = 4;
  ((undefined2 *)&DAT_27c4_2e5c)[param_1 * 0x1a] = 1;
  FUN_168f_10b7(puVar2,0x27c4,0);
  FUN_168f_0f68(puVar2,0x27c4,0);
  ((undefined1 *)&DAT_27c4_2e5f)[iVar1] = param_2;
  ((undefined1 *)&DAT_27c4_2e69)[iVar1] = 4;
  ((undefined1 *)&DAT_27c4_2e6a)[iVar1] = 2;
  *(undefined1 *)(iVar1 + 0x2e5e) = 0;
  ((undefined2 *)&DAT_27c4_2e82)[param_1 * 0x1a] = 0x13f;
  ((undefined1 *)&DAT_27c4_2e85)[iVar1] = 199;
  ((undefined1 *)&DAT_27c4_2e86)[iVar1] = 1;
  *(undefined2 *)(iVar1 + 0x2e72) = 0xffff;
  *(undefined2 *)(iVar1 + 0x2e74) = 0xffff;
  *(undefined1 *)(iVar1 + 0x2e68) = 0xff;
  if (param_1 == 0) {
    ((undefined1 *)&DAT_27c4_2e70)[iVar1] = 0x15;
  }
  else {
    ((undefined2 *)&DAT_27c4_2e6e)[param_1 * 0x1a] = 10;
  }
  return;
}

