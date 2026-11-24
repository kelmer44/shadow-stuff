
void __cdecl16far FUN_18dd_0566(void)

{
  undefined2 uVar1;
  int iVar2;
  int *piVar3;
  undefined2 in_DX;
  undefined4 uStack_6;
  
  FUN_18dd_027f();
  uVar1 = FUN_18dd_0384();
  iVar2 = FUN_18dd_0418(uVar1);
  piVar3 = (int *)FUN_18dd_0323(uVar1);
  uStack_6 = (int *)CONCAT22(in_DX,piVar3);
  *uStack_6 = *uStack_6 - iVar2;
  return;
}

