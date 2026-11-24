
void __cdecl16far
FUN_112a_03a1(undefined2 param_1,int param_2,int param_3,byte param_4,undefined2 param_5,
             undefined2 param_6)

{
  byte bVar1;
  int iVar2;
  undefined2 in_DX;
  undefined2 uVar3;
  undefined4 uStack_16;
  undefined2 uStack_10;
  byte bStack_d;
  undefined4 uStack_c;
  int iStack_8;
  int iStack_6;
  int iStack_4;
  
  iVar2 = FUN_168f_055d(2,param_1,param_5,param_6);
  bVar1 = *(byte *)(iVar2 + 1);
  uStack_16 = (undefined2 *)CONCAT22(in_DX,(undefined2 *)(iVar2 + 2));
  iStack_8 = param_2;
  iStack_6 = param_3;
  if (bVar1 < 2) {
    uStack_10 = *uStack_16;
  }
  else {
    for (bStack_d = param_4; (int)(bVar1 - 1) < (int)(uint)bStack_d; bStack_d = bStack_d - bVar1) {
    }
    uStack_10 = ((undefined2 *)(iVar2 + 2))[(uint)bStack_d * 4];
    uStack_c = (int *)CONCAT22(in_DX,(int *)(iVar2 + 6));
    for (iStack_4 = 0; iStack_4 <= (int)(uint)bStack_d; iStack_4 = iStack_4 + 1) {
      uVar3 = (undefined2)((ulong)uStack_c >> 0x10);
      iStack_8 = iStack_8 + *uStack_c;
      iStack_6 = iStack_6 + ((int *)uStack_c)[1];
      uStack_c = (int *)CONCAT22(uVar3,(int *)uStack_c + 4);
    }
  }
  FUN_207c_0483(uStack_10,iStack_8,iStack_6,param_5,param_6);
  return;
}

