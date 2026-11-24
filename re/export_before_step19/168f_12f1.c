
void __cdecl16far FUN_168f_12f1(undefined4 param_1)

{
  long lVar1;
  int iVar2;
  undefined2 uVar3;
  int iVar4;
  undefined2 uVar5;
  undefined2 uStack_8;
  
  uVar5 = (undefined2)((ulong)param_1 >> 0x10);
  iVar4 = (int)param_1;
  if (*(char *)(iVar4 + 0x14) != -1) {
    *(undefined2 *)(iVar4 + 0x10) = 0;
    goto LAB_168f_1430;
  }
  lVar1 = (ulong)(uint)(int)*(char *)(iVar4 + 0xb) * 6;
  uVar3 = (undefined2)((ulong)lVar1 >> 0x10);
  iVar2 = (int)lVar1;
  iVar2 = FUN_1b34_0d5c(*(undefined2 *)(iVar4 + 0xc),*(undefined2 *)(iVar2 + 0x3288),
                        *(undefined2 *)(iVar2 + 0x328a));
  uStack_8 = *(uint *)(iVar2 + 2 + (*(int *)(iVar4 + 0xe) * 4 + 1) * 2);
  iVar2 = (int)uStack_8 >> 0xe;
  uStack_8 = uStack_8 & 0x3fff;
  if (iVar2 == 1) {
    if (uStack_8 == 0) {
      uStack_8 = 1;
    }
    if ((int)(uStack_8 - 1) <= *(int *)(iVar4 + 0x10)) {
      *(undefined2 *)(iVar4 + 0x10) = 0;
      goto LAB_168f_1381;
    }
  }
  else {
LAB_168f_1381:
    *(int *)(iVar4 + 0xe) = *(int *)(iVar4 + 0xe) + 1;
  }
  if ((*(int *)(iVar4 + 0xe) < *(int *)(iVar4 + 0x12)) ||
     (*(undefined2 *)(iVar4 + 0xe) = 0, 3 < *(int *)(iVar4 + 0xc))) goto LAB_168f_1430;
  if (DAT_27c4_431e == 0) {
    if (DAT_27c4_0568 == '\0') {
      DAT_27c4_431c = FUN_168f_0762(4,iVar2);
      if (DAT_27c4_431c == 0) {
        DAT_27c4_431e = 1;
      }
    }
    else {
      iVar2 = FUN_168f_0762(3,iVar2);
      DAT_27c4_431c = iVar2 + 1;
      if (DAT_27c4_4626 == '\0') {
        DAT_27c4_431c = 0;
      }
    }
  }
  else {
    DAT_27c4_431e = DAT_27c4_431e + 1;
    if ((DAT_27c4_0568 == '\x01') || (DAT_27c4_0568 == '\x02')) {
      if (DAT_27c4_431e == 1) goto LAB_168f_140e;
    }
    else if (DAT_27c4_431e == 10) {
LAB_168f_140e:
      DAT_27c4_431e = 0;
    }
  }
  FUN_168f_0f68(iVar4,uVar5,DAT_27c4_431c);
LAB_168f_1430:
  FUN_168f_0000();
  return;
}

