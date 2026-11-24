
void __cdecl16far FUN_168f_120d(undefined4 param_1)

{
  uint uVar1;
  long lVar2;
  int iVar3;
  undefined2 uVar4;
  int iVar5;
  undefined2 uVar6;
  uint uStack_8;
  
  uVar6 = (undefined2)((ulong)param_1 >> 0x10);
  iVar5 = (int)param_1;
  if (*(int *)(iVar5 + 6) == 1) {
    *(undefined2 *)(iVar5 + 6) = 0;
    iVar3 = *(int *)(iVar5 + 8) + *(int *)(iVar5 + 4) + -1;
    FUN_168f_0f68(iVar5,uVar6,iVar3,iVar3);
    return;
  }
  if (*(char *)(iVar5 + 0x14) != -1) {
    *(undefined2 *)(iVar5 + 0x10) = 0;
    return;
  }
  lVar2 = (ulong)(uint)(int)*(char *)(iVar5 + 0xb) * 6;
  uVar4 = (undefined2)((ulong)lVar2 >> 0x10);
  iVar3 = (int)lVar2;
  iVar3 = FUN_1b34_0d5c(*(undefined2 *)(iVar5 + 0xc),*(undefined2 *)(iVar3 + 0x3288),
                        *(undefined2 *)(iVar3 + 0x328a));
  uVar1 = *(uint *)(iVar3 + 2 + (*(int *)(iVar5 + 0xe) * 4 + 1) * 2);
  uStack_8 = uVar1 & 0x3fff;
  if ((int)uVar1 >> 0xe == 1) {
    if (uStack_8 == 0) {
      uStack_8 = 1;
    }
    if (*(int *)(iVar5 + 0x10) < (int)(uStack_8 - 1)) goto LAB_168f_12cf;
    *(undefined2 *)(iVar5 + 0x10) = 0;
  }
  *(int *)(iVar5 + 0xe) = *(int *)(iVar5 + 0xe) + 1;
LAB_168f_12cf:
  if (*(int *)(iVar5 + 0x12) <= *(int *)(iVar5 + 0xe)) {
    *(undefined2 *)(iVar5 + 0xe) = 0;
  }
  return;
}

