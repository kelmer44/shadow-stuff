
void __cdecl16far FUN_168f_0939(void)

{
  int iVar1;
  undefined2 in_DX;
  undefined2 uVar2;
  undefined4 uStack_e;
  undefined4 uStack_a;
  int iStack_6;
  
  iVar1 = FUN_168f_055d(0,0,DAT_27c4_4212,DAT_27c4_4214);
  DAT_27c4_34de = *(byte *)(iVar1 + 1);
  uStack_a = (undefined1 *)0x27c434e0;
  uStack_e = (undefined1 *)CONCAT22(in_DX,(undefined1 *)(iVar1 + 8));
  for (iStack_6 = 0; iStack_6 < (int)(uint)DAT_27c4_34de; iStack_6 = iStack_6 + 1) {
    uVar2 = (undefined2)((ulong)uStack_a >> 0x10);
    *uStack_a = *uStack_e;
    ((undefined1 *)uStack_a)[1] = 0x10;
    uStack_a = (undefined1 *)CONCAT22(uVar2,(undefined1 *)uStack_a + 2);
    uStack_e = (undefined1 *)CONCAT22(uStack_e._2_2_,(undefined1 *)uStack_e + 8);
  }
  return;
}

