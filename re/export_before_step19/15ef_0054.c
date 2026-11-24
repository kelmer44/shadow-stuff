
void __cdecl16far FUN_15ef_0054(void)

{
  DAT_27c4_5e1a = 0x4000;
  FUN_27a5_0005(0x67,(undefined2 *)&DAT_27c4_5e1a,0x27c4);
  if ((DAT_27c4_5e1a & 0xff00) == 0) {
    DAT_27c4_5e2e = 1;
    DAT_27c4_5e1a = 0x4200;
    FUN_27a5_0005(0x67,(undefined2 *)&DAT_27c4_5e1a,0x27c4);
    if (DAT_27c4_5e1a == 0) {
      DAT_27c4_5e0e = DAT_27c4_5e20 << 4;
      DAT_27c4_5e0c = DAT_27c4_5e1c << 4;
    }
  }
  return;
}

