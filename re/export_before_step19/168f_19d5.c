
undefined2 __cdecl16far FUN_168f_19d5(int param_1)

{
  long lVar1;
  undefined2 uVar2;
  int iVar3;
  int iVar4;
  int *piVar5;
  undefined2 uVar6;
  int local_14;
  int local_12;
  int local_10;
  int local_e;
  int iStack_c;
  undefined2 uStack_a;
  int iStack_8;
  undefined4 uStack_6;
  
  iVar4 = param_1 * 0x34;
  uStack_6 = (int *)CONCAT22(0x27c4,(undefined2 *)&DAT_27c4_2e54 + param_1 * 0x1a);
  if (*(int *)(iVar4 + 0x2e58) == 4) {
    local_14 = *uStack_6;
    local_12 = ((undefined2 *)&DAT_27c4_2e56)[param_1 * 0x1a];
    lVar1 = (ulong)(uint)(int)(char)((undefined1 *)&DAT_27c4_2e5f)[iVar4] * 6;
    uVar2 = (undefined2)((ulong)lVar1 >> 0x10);
    iVar3 = (int)lVar1;
    iVar4 = FUN_1b34_0d5c(*(undefined2 *)(iVar4 + 0x2e60),*(undefined2 *)(iVar3 + 0x3288),
                          *(undefined2 *)(iVar3 + 0x328a));
    iVar4 = iVar4 + 2;
    _iStack_c = CONCAT22(uVar2,iVar4);
    uVar6 = (undefined2)((ulong)uStack_6 >> 0x10);
    piVar5 = (int *)uStack_6;
    local_10 = *(int *)(iVar4 + (piVar5[7] * 4 + 2) * 2);
    local_e = *(int *)(iVar4 + (piVar5[7] * 4 + 3) * 2);
    FUN_168f_1953(piVar5[4],&local_10);
    local_14 = local_14 + local_10;
    local_12 = local_12 + local_e;
    uVar2 = (undefined2)((ulong)uStack_6 >> 0x10);
    if ((((int *)uStack_6)[0x11] & 3U) != 0) {
      FUN_168f_186c((int *)uStack_6,uVar2,&local_14);
    }
    uVar2 = (undefined2)((ulong)uStack_6 >> 0x10);
    piVar5 = (int *)uStack_6;
    if (*(char *)((int)piVar5 + 0x17) != '\b') {
      iStack_8 = FUN_1cc6_06d0(param_1,local_14,local_12,*(undefined1 *)((int)piVar5 + 0x15),
                               (char)piVar5[0xb],piVar5[4]);
      if (iStack_8 == 0) {
        *(undefined1 *)((int)(int *)uStack_6 + 0x17) = 0;
      }
      else {
        iVar4 = FUN_1cc6_0766((int *)uStack_6,uStack_6._2_2_,param_1,iStack_8);
        if (iVar4 == 0) {
          return 0;
        }
      }
    }
    *uStack_6 = local_14;
    ((int *)uStack_6)[1] = local_12;
    uVar2 = 1;
  }
  else {
    uVar2 = 0;
  }
  return uVar2;
}

