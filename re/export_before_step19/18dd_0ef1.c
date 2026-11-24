
void __cdecl16far FUN_18dd_0ef1(void)

{
  byte bVar1;
  undefined1 uVar2;
  undefined2 uVar3;
  undefined1 *puVar4;
  undefined2 uVar5;
  undefined4 uStack_a;
  int iStack_6;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  uStack_a = (undefined1 *)0x27c43090;
  for (iStack_6 = 0; iStack_6 < (int)(uint)bVar1; iStack_6 = iStack_6 + 1) {
    uVar2 = FUN_18dd_022a();
    *uStack_a = uVar2;
    uVar2 = FUN_18dd_022a();
    uVar5 = (undefined2)((ulong)uStack_a >> 0x10);
    puVar4 = (undefined1 *)uStack_a;
    puVar4[1] = uVar2;
    uVar2 = FUN_18dd_022a();
    puVar4[2] = uVar2;
    uVar3 = FUN_18dd_0242();
    *(undefined2 *)(puVar4 + 4) = uVar3;
    uVar3 = FUN_18dd_0242();
    *(undefined2 *)(puVar4 + 6) = uVar3;
    uStack_a = (undefined1 *)CONCAT22(uVar5,puVar4 + 8);
  }
  DAT_27c4_2dfc = (uint)bVar1;
  return;
}

