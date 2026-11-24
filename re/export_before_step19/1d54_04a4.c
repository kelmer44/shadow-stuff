
void __cdecl16far FUN_1d54_04a4(void)

{
  undefined2 *puVar1;
  undefined2 uVar2;
  undefined4 uStack_8;
  int iStack_4;
  
  uStack_8 = (undefined2 *)0x27c45ef2;
  for (iStack_4 = 0; iStack_4 < DAT_27c4_3d42; iStack_4 = iStack_4 + 1) {
    uVar2 = (undefined2)((ulong)uStack_8 >> 0x10);
    puVar1 = (undefined2 *)uStack_8;
    FUN_1d54_03ee(*uStack_8,puVar1[1],puVar1[3],puVar1[2]);
    uStack_8 = (undefined2 *)CONCAT22(uVar2,puVar1 + 4);
  }
  DAT_27c4_3d42 = 0;
  DAT_27c4_3d3a = DAT_27c4_3d3a + DAT_27c4_3d3c;
  if (0x77 < DAT_27c4_3d3a) {
    DAT_27c4_3d3c = -1;
  }
  if (DAT_27c4_3d3a < 0x70) {
    DAT_27c4_3d3c = 1;
  }
  return;
}

