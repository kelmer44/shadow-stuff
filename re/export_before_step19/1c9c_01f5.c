
void __cdecl16far FUN_1c9c_01f5(void)

{
  uint uVar1;
  int iVar2;
  int *piVar3;
  undefined1 local_a [8];
  
  FUN_1c9c_004b(local_a);
  uVar1 = FUN_1cc6_0572(local_a);
  if (uVar1 != 0) {
    iVar2 = (uVar1 & 0xff) * 8;
    piVar3 = (int *)(iVar2 + 0x32fe);
    if (*(char *)(iVar2 + 0x3301) == '\0') {
      ((undefined2 *)&DAT_27c4_392a)[*piVar3] = 1;
      DAT_27c4_4210 = *piVar3;
      *(undefined1 *)(iVar2 + 0x3300) = 0;
      FUN_1c9c_000c(*piVar3,10,DAT_27c4_60c8,DAT_27c4_60ca,piVar3,0x27c4);
      DAT_27c4_2dfe = DAT_27c4_2dfe + 1;
    }
    else {
      FUN_1c9c_000c(4,10,DAT_27c4_60d0,DAT_27c4_60d2,piVar3,0x27c4);
    }
  }
  return;
}

