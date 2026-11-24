
void __cdecl16far FUN_18dd_0f9d(int param_1)

{
  byte bVar1;
  uint uVar2;
  uint *puVar3;
  undefined2 in_DX;
  undefined4 uStack_c;
  uint uStack_8;
  
  FUN_18dd_027f();
  if (param_1 == 0) {
    bVar1 = FUN_18dd_022a();
    uStack_8 = (uint)bVar1;
  }
  else {
    uStack_8 = FUN_18dd_025e();
  }
  uVar2 = FUN_18dd_0242();
  bVar1 = FUN_18dd_022a();
  puVar3 = (uint *)FUN_18dd_0f62();
  uStack_c = (uint *)CONCAT22(in_DX,puVar3);
  *uStack_c = uStack_8;
  *(undefined1 *)(puVar3 + 1) = 1;
  *(undefined1 *)((int)puVar3 + 3) = (undefined1)param_1;
  puVar3[2] = uVar2;
  puVar3[3] = (uint)bVar1;
  return;
}

