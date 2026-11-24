
undefined4 __stdcall16far
FUN_276c_0006(int *param_1,int param_2,int param_3,int *param_4,uint param_5)

{
  int *piVar1;
  int iVar2;
  undefined1 *puVar3;
  uint uVar4;
  int *piVar5;
  int iVar6;
  uint uVar7;
  undefined2 uVar8;
  undefined4 uStack_a;
  undefined4 uStack_6;
  
  iVar6 = 1;
  uStack_a = (int *)CONCAT22(param_5,param_4);
  uVar4 = param_5 | (uint)param_4;
  if (uVar4 != 0) {
    iVar6 = 0;
    while( true ) {
      piVar1 = uStack_a;
      uVar8 = (undefined2)((ulong)uStack_a >> 0x10);
      piVar5 = (int *)uStack_a;
      if ((*uStack_a == 0 && piVar5[1] == 0) || (**(char **)uStack_a == '\0')) break;
      uStack_a = (int *)CONCAT22(uVar8,piVar5 + 2);
      iVar2 = FUN_268b_000e(*piVar1,piVar5[1]);
      iVar6 = iVar6 + iVar2 + 1;
    }
  }
  uVar7 = iVar6 + 1;
  if (param_2 != 0 || param_3 != 0) {
    iVar6 = FUN_268b_000e(param_2,param_3);
    uVar7 = uVar7 + iVar6 + 3;
  }
  if (uVar7 < 0x2000) {
    iVar6 = FUN_25ae_0008(uVar7 + 0xf);
    if (uVar4 == 0 && iVar6 == 0) {
      uStack_6._2_2_ = 0;
      iVar6 = 0;
    }
    else {
      ((int *)param_1)[1] = uVar4;
      *param_1 = iVar6;
      uStack_6 = (undefined2 *)(CONCAT22(uVar4,iVar6 + 0xf) & 0xfffffff0);
      uStack_a = (int *)CONCAT22(param_5,param_4);
      param_5 = param_5 | (uint)param_4;
      if (param_5 != 0) {
        while( true ) {
          piVar1 = uStack_a;
          uVar8 = (undefined2)((ulong)uStack_a >> 0x10);
          piVar5 = (int *)uStack_a;
          if ((*uStack_a == 0 && piVar5[1] == 0) || (**(char **)uStack_a == '\0')) break;
          uStack_a = (int *)CONCAT22(uVar8,piVar5 + 2);
          puVar3 = (undefined1 *)
                   FUN_27ba_0006((undefined2 *)uStack_6,uStack_6._2_2_,*piVar1,piVar5[1]);
          uStack_6 = (undefined2 *)CONCAT22(param_5,puVar3);
          *(undefined1 *)uStack_6 = 0;
          uStack_6 = (undefined2 *)CONCAT22(param_5,puVar3 + 1);
        }
      }
      *(undefined1 *)uStack_6 = 0;
      puVar3 = (undefined1 *)(undefined2 *)uStack_6;
      uStack_6 = (undefined2 *)
                 CONCAT22(uStack_6._2_2_,(undefined2 *)((int)(undefined2 *)uStack_6 + 1));
      if (param_2 != 0 || param_3 != 0) {
        *uStack_6 = 1;
        puVar3 = (undefined1 *)FUN_27ba_0006(puVar3 + 3,uStack_6._2_2_,param_2,param_3);
        uStack_6 = (undefined2 *)CONCAT22(param_5,puVar3);
        *(undefined1 *)uStack_6 = 0;
        uStack_6 = (undefined2 *)CONCAT22(param_5,puVar3 + 1);
      }
      iVar6 = (int)(undefined2 *)uStack_6 - uVar7;
    }
  }
  else {
    uStack_6._2_2_ = 0;
    iVar6 = 0;
  }
  return CONCAT22(uStack_6._2_2_,iVar6);
}

