
void __cdecl16far FUN_18dd_04fe(void)

{
  undefined2 uVar1;
  uint uVar2;
  uint *puVar3;
  undefined2 in_DX;
  undefined4 uStack_6;
  
  FUN_18dd_027f();
  uVar1 = FUN_18dd_0384();
  uVar2 = FUN_18dd_0418(uVar1);
  puVar3 = (uint *)FUN_18dd_0323(uVar1);
  uStack_6 = (uint *)CONCAT22(in_DX,puVar3);
  *uStack_6 = *uStack_6 | uVar2;
  return;
}

