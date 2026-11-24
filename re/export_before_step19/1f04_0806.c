
void __cdecl16far FUN_1f04_0806(int param_1)

{
  undefined2 uVar1;
  uint uVar2;
  uint uVar3;
  int in_DX;
  int iVar4;
  int iVar5;
  undefined2 uStack_a;
  
  uVar1 = FUN_2216_01cb(param_1);
  if (param_1 < (int)(uint)DAT_27c4_4d39) {
    iVar5 = in_DX;
    uStack_a = FUN_2216_01cb(param_1 + 1,uVar1,in_DX);
    iVar4 = in_DX;
    in_DX = iVar5;
  }
  else {
    uStack_a = DAT_27c4_4d3a;
    iVar4 = DAT_27c4_4d3c;
  }
  uVar2 = FUN_1f04_0799(uStack_a,iVar4);
  iVar5 = iVar4;
  uVar3 = FUN_1f04_0799(uVar1,in_DX,uVar2,iVar4);
  FUN_2216_0165(param_1,uVar2 - uVar3,(iVar5 - iVar4) - (uint)(uVar2 < uVar3));
  return;
}

