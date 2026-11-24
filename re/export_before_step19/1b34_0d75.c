
int __cdecl16far
FUN_1b34_0d75(undefined2 param_1,undefined2 param_2,undefined4 param_3,int param_4,int param_5,
             int param_6,int param_7,int param_8)

{
  undefined2 uVar1;
  uint uVar2;
  uint uVar3;
  undefined2 uVar4;
  int iVar5;
  undefined2 uVar6;
  undefined2 uVar7;
  undefined2 uVar8;
  undefined4 uStack_1a;
  int iStack_16;
  int iStack_14;
  undefined2 uStack_10;
  int iStack_e;
  uint uStack_a;
  
  uVar6 = (undefined2)((ulong)DAT_27c4_60cc >> 0x10);
  uVar4 = (undefined2)DAT_27c4_60cc;
  uVar7 = (undefined2)((ulong)param_3 >> 0x10);
  iVar5 = (int)param_3;
  uVar1 = *(undefined2 *)(iVar5 + param_4 * 8);
  uVar2 = *(uint *)(iVar5 + (param_4 * 4 + 1) * 2);
  uVar3 = uVar2 >> 0xe;
  uStack_a = uVar2 & 0x3fff;
  uStack_1a = (int *)CONCAT22(uVar7,(int *)(iVar5 + 4));
  iStack_16 = param_6;
  iStack_14 = param_7;
  for (iStack_e = 0; iStack_e <= param_4; iStack_e = iStack_e + 1) {
    uVar8 = (undefined2)((ulong)uStack_1a >> 0x10);
    iStack_16 = iStack_16 + *uStack_1a;
    iStack_14 = iStack_14 + ((int *)uStack_1a)[1];
    uStack_1a = (int *)CONCAT22(uVar8,(int *)uStack_1a + 4);
  }
  if (uVar3 == 1) {
    uStack_10 = uVar1;
    if (param_8 + -1 != param_4) {
      uStack_10 = *(undefined2 *)(iVar5 + (param_4 * 4 + 4) * 2);
    }
    if (uStack_a == 0) {
      uStack_a = 1;
    }
    FUN_1e68_000d(uVar1,0,0,param_1,param_2,uStack_10,0,0,param_1,param_2,uVar4,uVar6);
    FUN_207c_06ad(0,iStack_16,iStack_14,uVar4,uVar6,(uint)(param_5 << 8) / uStack_a);
    param_5 = param_5 + 1;
    if ((int)(*(uint *)(iVar5 + (param_4 * 4 + 1) * 2) & 0x3fff) <= param_5) {
      param_5 = 0;
    }
  }
  else {
    if (uVar3 == 0) {
      FUN_207c_0483(uVar1,iStack_16,iStack_14,param_1,param_2);
    }
    if (uVar3 == 2) {
      FUN_207c_050b(uVar1,iStack_16,iStack_14,param_1,param_2,uStack_a);
    }
    if (uVar3 == 3) {
      FUN_207c_059f(uVar1,iStack_16,iStack_14,param_1,param_2,uVar2 & 0xff);
    }
    param_5 = 0;
  }
  return param_5;
}

