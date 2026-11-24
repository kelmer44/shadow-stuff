
void __cdecl16far FUN_1d54_03ee(int param_1,int param_2,int param_3,int param_4)

{
  uint uVar1;
  uint uVar2;
  int iVar3;
  int iVar4;
  undefined2 uStack_10;
  undefined2 uStack_c;
  undefined2 uStack_a;
  
  uStack_c = param_1;
  uStack_a = param_2;
  for (uStack_10 = 1; uStack_10 < 0xb; uStack_10 = uStack_10 + 1) {
    FUN_238d_0004();
    uVar1 = FUN_238d_0004();
    uVar2 = FUN_238d_0004();
    iVar3 = (uVar2 & 3) + ((param_3 - param_1) * uStack_10) / 10 + param_1 + -2;
    uVar2 = FUN_238d_0004();
    iVar4 = (uVar2 & 3) + ((param_4 - param_2) * uStack_10) / 10 + param_2 + -2;
    FUN_24d5_000a(uStack_c,uStack_a,iVar3,iVar4,uVar1 % 7 + 0x90);
    uStack_c = iVar3;
    uStack_a = iVar4;
  }
  return;
}

