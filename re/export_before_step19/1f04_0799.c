
int __cdecl16far FUN_1f04_0799(uint param_1,undefined1 param_2)

{
  undefined2 uVar1;
  int iVar2;
  undefined2 uVar3;
  undefined2 uVar4;
  
  param_1 = param_1 & 0xff;
  uVar4 = 0;
  uVar3 = 0;
  uVar1 = FUN_1000_04f4();
  FUN_1000_0411(param_2,0,uVar1,uVar3,param_1,uVar4);
  iVar2 = FUN_1000_0411();
  return iVar2 + param_1;
}

