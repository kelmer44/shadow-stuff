
void __cdecl16far FUN_2216_0165(undefined1 param_1,undefined2 param_2,undefined2 param_3)

{
  uint uVar1;
  
  DAT_27c4_512a = 0xd;
  DAT_27c4_512c = 3;
  DAT_27c4_513c = 7;
  DAT_27c4_5138 = (undefined1 *)&DAT_27c4_4d40;
  DAT_27c4_513a = 0x27c4;
  DAT_27c4_4d40 = 0xb;
  DAT_27c4_4d41 = param_1;
  do {
    uVar1 = FUN_2216_0008();
  } while ((uVar1 & 0x8000) != 0);
  FUN_2216_0116(DAT_27c4_4d42,DAT_27c4_4d44,param_2,param_3);
  return;
}

