
void __cdecl16far FUN_18dd_1000(void)

{
  byte bVar1;
  uint *puVar2;
  undefined2 uVar3;
  int iStack_8;
  undefined4 uStack_6;
  
  FUN_18dd_027f();
  bVar1 = FUN_18dd_022a();
  uStack_6 = (uint *)0x27c432fe;
  for (iStack_8 = 0; iStack_8 < 0x14; iStack_8 = iStack_8 + 1) {
    uVar3 = (undefined2)((ulong)uStack_6 >> 0x10);
    puVar2 = (uint *)uStack_6;
    if ((*uStack_6 == (uint)bVar1) && ((char)puVar2[1] == '\x01')) {
      *(undefined1 *)(puVar2 + 1) = 0;
    }
    uStack_6 = (uint *)CONCAT22(uVar3,puVar2 + 4);
  }
  return;
}

